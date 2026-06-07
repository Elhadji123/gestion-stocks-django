from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('inscription/', views.inscription, name='inscription'),
    path('connexion/', views.connexion, name='login'),
    path('deconnexion/', views.deconnexion, name='logout'),
    path('profil/', views.profil, name='profil'),
    path('changer-mot-de-passe/', views.changer_mot_de_passe, name='changer_mot_de_passe'),
    path('creer-utilisateur/', views.creer_utilisateur, name='creer_utilisateur'),
    path('utilisateurs/', views.ListeUtilisateursView.as_view(), name='liste_utilisateurs'),
]
