from django.db import models
from django.conf import settings


class Category(models.Model):
    nom = models.CharField(max_length=100, unique=True, verbose_name="Catégorie")
    description = models.TextField(blank=True, verbose_name="Description")

    class Meta:
        verbose_name = "Catégorie"
        verbose_name_plural = "Catégories"
        ordering = ['nom']

    def __str__(self):
        return self.nom


class Supplier(models.Model):
    nom = models.CharField(max_length=150, verbose_name="Nom du fournisseur")
    email = models.EmailField(blank=True, verbose_name="Email")
    telephone = models.CharField(max_length=20, blank=True, verbose_name="Téléphone")
    adresse = models.CharField(max_length=255, blank=True, verbose_name="Adresse")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Fournisseur"
        verbose_name_plural = "Fournisseurs"
        ordering = ['nom']

    def __str__(self):
        return self.nom


class Product(models.Model):
    nom = models.CharField(max_length=200, verbose_name="Nom du produit")
    reference = models.CharField(max_length=50, unique=True, verbose_name="Référence")
    prix = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Prix unitaire (FCFA)")
    quantite_stock = models.PositiveIntegerField(default=0, verbose_name="Quantité en stock")
    seuil_alerte = models.PositiveIntegerField(default=10, verbose_name="Seuil d'alerte")
    categorie = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True,
                                  related_name='produits', verbose_name="Catégorie")
    fournisseur = models.ForeignKey(Supplier, on_delete=models.SET_NULL, null=True, blank=True,
                                    related_name='produits', verbose_name="Fournisseur")
    description = models.TextField(blank=True, verbose_name="Description")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Produit"
        verbose_name_plural = "Produits"
        ordering = ['nom']

    def __str__(self):
        return f"{self.nom} ({self.reference})"

    @property
    def est_en_alerte(self):
        return self.quantite_stock <= self.seuil_alerte


class StockMovement(models.Model):
    TYPE_CHOICES = [
        ('ENTREE', 'Entrée'),
        ('SORTIE', 'Sortie'),
    ]

    produit = models.ForeignKey(Product, on_delete=models.CASCADE,
                                related_name='mouvements', verbose_name="Produit")
    type_mouvement = models.CharField(max_length=10, choices=TYPE_CHOICES, verbose_name="Type")
    quantite = models.PositiveIntegerField(verbose_name="Quantité")
    motif = models.CharField(max_length=255, blank=True, verbose_name="Motif")
    date_mouvement = models.DateTimeField(auto_now_add=True, verbose_name="Date")
    utilisateur = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,
                                    null=True, blank=True, verbose_name="Utilisateur")

    class Meta:
        verbose_name = "Mouvement de stock"
        verbose_name_plural = "Mouvements de stock"
        ordering = ['-date_mouvement']

    def __str__(self):
        return f"{self.get_type_mouvement_display()} - {self.produit.nom} ({self.quantite})"

    def save(self, *args, **kwargs):
        if self.pk is None:  # Nouveau mouvement
            produit = self.produit
            if self.type_mouvement == 'ENTREE':
                produit.quantite_stock += self.quantite
            elif self.type_mouvement == 'SORTIE':
                if produit.quantite_stock < self.quantite:
                    raise ValueError("Stock insuffisant pour effectuer cette sortie.")
                produit.quantite_stock -= self.quantite
            produit.save()
        super().save(*args, **kwargs)
