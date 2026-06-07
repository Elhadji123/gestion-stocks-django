from django.contrib import admin
from .models import Category, Supplier, Product, StockMovement


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('nom', 'description')
    search_fields = ('nom',)


@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = ('nom', 'email', 'telephone', 'adresse')
    search_fields = ('nom', 'email')


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('nom', 'reference', 'prix', 'quantite_stock', 'seuil_alerte', 'categorie', 'fournisseur')
    list_filter = ('categorie', 'fournisseur')
    search_fields = ('nom', 'reference')


@admin.register(StockMovement)
class StockMovementAdmin(admin.ModelAdmin):
    list_display = ('produit', 'type_mouvement', 'quantite', 'utilisateur', 'date_mouvement')
    list_filter = ('type_mouvement',)
    readonly_fields = ('date_mouvement',)
