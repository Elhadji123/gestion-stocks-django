from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate, update_session_auth_hash
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth.models import Group
from django.contrib import messages
from django.views.generic import ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth import get_user_model
from .forms import InscriptionForm, ConnexionForm, ProfilForm, CreateUserAdminForm

User = get_user_model()


def inscription(request):
    if request.user.is_authenticated:
        return redirect('stocks:dashboard')
    if request.method == 'POST':
        form = InscriptionForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Rôle par défaut : Magasinier
            try:
                default_group = Group.objects.get(name='Magasinier')
                user.groups.add(default_group)
            except Group.DoesNotExist:
                pass
            login(request, user)
            messages.success(request, "Inscription réussie ! Bienvenue.")
            return redirect('stocks:dashboard')
    else:
        form = InscriptionForm()
    return render(request, 'accounts/inscription.html', {'form': form})


def connexion(request):
    if request.user.is_authenticated:
        return redirect('stocks:dashboard')
    if request.method == 'POST':
        form = ConnexionForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Bienvenue, {user.first_name} !")
            return redirect(request.GET.get('next', 'stocks:dashboard'))
        else:
            messages.error(request, "Email ou mot de passe incorrect.")
    else:
        form = ConnexionForm()
    return render(request, 'accounts/connexion.html', {'form': form})


@login_required
def deconnexion(request):
    logout(request)
    messages.info(request, "Vous avez été déconnecté.")
    return redirect('accounts:login')


@login_required
def profil(request):
    if request.method == 'POST':
        form = ProfilForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Profil mis à jour avec succès.")
            return redirect('accounts:profil')
    else:
        form = ProfilForm(instance=request.user)
    return render(request, 'accounts/profil.html', {'form': form})


@login_required
def changer_mot_de_passe(request):
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, "Mot de passe modifié avec succès.")
            return redirect('accounts:profil')
        else:
            messages.error(request, "Veuillez corriger les erreurs ci-dessous.")
    else:
        form = PasswordChangeForm(request.user)
    return render(request, 'accounts/changer_mot_de_passe.html', {'form': form})


def is_admin(user):
    return user.is_superuser or user.groups.filter(name='Admin').exists()


@login_required
@user_passes_test(is_admin)
def creer_utilisateur(request):
    if request.method == 'POST':
        form = CreateUserAdminForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Compte utilisateur créé avec succès.")
            return redirect('accounts:liste_utilisateurs')
    else:
        form = CreateUserAdminForm()
    return render(request, 'accounts/creer_utilisateur.html', {'form': form})


class ListeUtilisateursView(LoginRequiredMixin, ListView):
    model = User
    template_name = 'accounts/liste_utilisateurs.html'
    context_object_name = 'utilisateurs'
    paginate_by = 10

    def get_queryset(self):
        if is_admin(self.request.user):
            return User.objects.all().order_by('last_name')
        return User.objects.none()
