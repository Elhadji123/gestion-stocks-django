from django.urls import path
from . import views

app_name = 'stocks'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('alertes/', views.alertes_stock, name='alertes'),

    # Produits
    path('produits/', views.ProduitListView.as_view(), name='produit_list'),
    path('produits/<int:pk>/', views.ProduitDetailView.as_view(), name='produit_detail'),
    path('produits/ajouter/', views.ProduitCreateView.as_view(), name='produit_create'),
    path('produits/<int:pk>/modifier/', views.ProduitUpdateView.as_view(), name='produit_update'),
    path('produits/<int:pk>/supprimer/', views.ProduitDeleteView.as_view(), name='produit_delete'),

    # Fournisseurs
    path('fournisseurs/', views.FournisseurListView.as_view(), name='fournisseur_list'),
    path('fournisseurs/<int:pk>/', views.FournisseurDetailView.as_view(), name='fournisseur_detail'),
    path('fournisseurs/ajouter/', views.FournisseurCreateView.as_view(), name='fournisseur_create'),
    path('fournisseurs/<int:pk>/modifier/', views.FournisseurUpdateView.as_view(), name='fournisseur_update'),
    path('fournisseurs/<int:pk>/supprimer/', views.FournisseurDeleteView.as_view(), name='fournisseur_delete'),

    # Catégories
    path('categories/', views.CategorieListView.as_view(), name='categorie_list'),
    path('categories/<int:pk>/', views.CategorieDetailView.as_view(), name='categorie_detail'),
    path('categories/ajouter/', views.CategorieCreateView.as_view(), name='categorie_create'),
    path('categories/<int:pk>/modifier/', views.CategorieUpdateView.as_view(), name='categorie_update'),
    path('categories/<int:pk>/supprimer/', views.CategorieDeleteView.as_view(), name='categorie_delete'),

    # Mouvements
    path('mouvements/', views.MouvementListView.as_view(), name='mouvement_list'),
    path('mouvements/ajouter/', views.ajouter_mouvement, name='mouvement_create'),
    path('mouvement/nouveau/', views.ajouter_mouvement, name='mouvement_nouveau'),
]
