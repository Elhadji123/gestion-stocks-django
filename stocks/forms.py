from django import forms
from .models import Product, Supplier, Category, StockMovement


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['nom', 'description']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


class SupplierForm(forms.ModelForm):
    class Meta:
        model = Supplier
        fields = ['nom', 'email', 'telephone', 'adresse']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'telephone': forms.TextInput(attrs={'class': 'form-control'}),
            'adresse': forms.TextInput(attrs={'class': 'form-control'}),
        }


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['nom', 'reference', 'prix', 'quantite_stock', 'seuil_alerte', 'categorie', 'fournisseur', 'description']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control'}),
            'reference': forms.TextInput(attrs={'class': 'form-control'}),
            'prix': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'quantite_stock': forms.NumberInput(attrs={'class': 'form-control'}),
            'seuil_alerte': forms.NumberInput(attrs={'class': 'form-control'}),
            'categorie': forms.Select(attrs={'class': 'form-control'}),
            'fournisseur': forms.Select(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


from django import forms
from .models import StockMovement, Product

class StockMovementForm(forms.ModelForm):
    class Meta:
        model = StockMovement
        # On exclut 'utilisateur' et 'date_mouvement' car ils sont gérés automatiquement
        fields = ['produit', 'type_mouvement', 'quantite', 'motif']
        widgets = {
            'produit': forms.Select(attrs={'class': 'form-select'}),
            'type_mouvement': forms.Select(attrs={'class': 'form-select'}),
            'quantite': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'motif': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Vente, Réassort...'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Personnalise le choix par défaut
        self.fields['produit'].empty_label = "--- Sélectionnez un produit ---"
        # On ne récupère que les produits qui existent
        self.fields['produit'].queryset = Product.objects.all()

    def clean(self):
        cleaned_data = super().clean()
        type_mouv = cleaned_data.get('type_mouvement')
        quantite = cleaned_data.get('quantite')
        produit = cleaned_data.get('produit')

        # Validation de sécurité pour les sorties
        if type_mouv == 'SORTIE' and produit and quantite:
            if produit.quantite_stock < quantite:
                raise forms.ValidationError(
                    f"Stock insuffisant ! (Disponible : {produit.quantite_stock})"
                )
        return cleaned_data