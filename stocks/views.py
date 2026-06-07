from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.contrib import messages
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.db.models import Q, Sum, Count
from .models import Product, Supplier, Category, StockMovement
from .forms import ProductForm, SupplierForm, CategoryForm, StockMovementForm


# ─── DASHBOARD ────────────────────────────────────────────────────────────────

@login_required
def dashboard(request):
    total_produits = Product.objects.count()
    produits_en_alerte = [p for p in Product.objects.select_related('categorie', 'fournisseur') if p.est_en_alerte]
    nb_fournisseurs = Supplier.objects.count()
    nb_categories = Category.objects.count()
    derniers_mouvements = StockMovement.objects.select_related('produit', 'utilisateur')[:5]

    context = {
        'total_produits': total_produits,
        'nb_alertes': len(produits_en_alerte),
        'produits_en_alerte': produits_en_alerte[:5],
        'nb_fournisseurs': nb_fournisseurs,
        'nb_categories': nb_categories,
        'derniers_mouvements': derniers_mouvements,
    }
    return render(request, 'stocks/dashboard.html', context)


# ─── PRODUCTS ─────────────────────────────────────────────────────────────────

class ProduitListView(LoginRequiredMixin, ListView):
    model = Product
    template_name = 'stocks/produit_list.html'
    context_object_name = 'produits'
    paginate_by = 10

    def get_queryset(self):
        qs = Product.objects.select_related('categorie', 'fournisseur')
        q = self.request.GET.get('q', '')
        categorie = self.request.GET.get('categorie', '')
        fournisseur = self.request.GET.get('fournisseur', '')
        if q:
            qs = qs.filter(Q(nom__icontains=q) | Q(reference__icontains=q))
        if categorie:
            qs = qs.filter(categorie__id=categorie)
        if fournisseur:
            qs = qs.filter(fournisseur__id=fournisseur)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['categories'] = Category.objects.all()
        ctx['fournisseurs'] = Supplier.objects.all()
        ctx['q'] = self.request.GET.get('q', '')
        ctx['cat_sel'] = self.request.GET.get('categorie', '')
        ctx['four_sel'] = self.request.GET.get('fournisseur', '')
        return ctx


class ProduitDetailView(LoginRequiredMixin, DetailView):
    model = Product
    template_name = 'stocks/produit_detail.html'
    context_object_name = 'produit'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['mouvements'] = self.object.mouvements.select_related('utilisateur')[:10]
        return ctx


class ProduitCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'stocks/produit_form.html'
    success_url = reverse_lazy('stocks:produit_list')
    permission_required = 'stocks.add_product'

    def form_valid(self, form):
        messages.success(self.request, "Produit ajouté avec succès.")
        return super().form_valid(form)


class ProduitUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Product
    form_class = ProductForm
    template_name = 'stocks/produit_form.html'
    success_url = reverse_lazy('stocks:produit_list')
    permission_required = 'stocks.change_product'

    def form_valid(self, form):
        messages.success(self.request, "Produit modifié avec succès.")
        return super().form_valid(form)


class ProduitDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Product
    template_name = 'stocks/produit_confirm_delete.html'
    success_url = reverse_lazy('stocks:produit_list')
    permission_required = 'stocks.delete_product'

    def form_valid(self, form):
        messages.success(self.request, "Produit supprimé.")
        return super().form_valid(form)


# ─── SUPPLIERS ────────────────────────────────────────────────────────────────

class FournisseurListView(LoginRequiredMixin, ListView):
    model = Supplier
    template_name = 'stocks/fournisseur_list.html'
    context_object_name = 'fournisseurs'
    paginate_by = 10

    def get_queryset(self):
        qs = Supplier.objects.annotate(nb_produits=Count('produits'))
        q = self.request.GET.get('q', '')
        if q:
            qs = qs.filter(nom__icontains=q)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['q'] = self.request.GET.get('q', '')
        return ctx


class FournisseurDetailView(LoginRequiredMixin, DetailView):
    model = Supplier
    template_name = 'stocks/fournisseur_detail.html'
    context_object_name = 'fournisseur'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['produits'] = self.object.produits.all()
        return ctx


class FournisseurCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Supplier
    form_class = SupplierForm
    template_name = 'stocks/fournisseur_form.html'
    success_url = reverse_lazy('stocks:fournisseur_list')
    permission_required = 'stocks.add_supplier'

    def form_valid(self, form):
        messages.success(self.request, "Fournisseur ajouté.")
        return super().form_valid(form)


class FournisseurUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Supplier
    form_class = SupplierForm
    template_name = 'stocks/fournisseur_form.html'
    success_url = reverse_lazy('stocks:fournisseur_list')
    permission_required = 'stocks.change_supplier'

    def form_valid(self, form):
        messages.success(self.request, "Fournisseur modifié.")
        return super().form_valid(form)


class FournisseurDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Supplier
    template_name = 'stocks/fournisseur_confirm_delete.html'
    success_url = reverse_lazy('stocks:fournisseur_list')
    permission_required = 'stocks.delete_supplier'


# ─── CATEGORIES ───────────────────────────────────────────────────────────────

class CategorieListView(LoginRequiredMixin, ListView):
    model = Category
    template_name = 'stocks/categorie_list.html'
    context_object_name = 'categories'
    paginate_by = 10

    def get_queryset(self):
        return Category.objects.annotate(nb_produits=Count('produits'))


class CategorieDetailView(LoginRequiredMixin, DetailView):
    model = Category
    template_name = 'stocks/categorie_detail.html'
    context_object_name = 'categorie'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['produits'] = self.object.produits.all()
        return ctx


class CategorieCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Category
    form_class = CategoryForm
    template_name = 'stocks/categorie_form.html'
    success_url = reverse_lazy('stocks:categorie_list')
    permission_required = 'stocks.add_category'

    def form_valid(self, form):
        messages.success(self.request, "Catégorie ajoutée.")
        return super().form_valid(form)


class CategorieUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Category
    form_class = CategoryForm
    template_name = 'stocks/categorie_form.html'
    success_url = reverse_lazy('stocks:categorie_list')
    permission_required = 'stocks.change_category'


class CategorieDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Category
    template_name = 'stocks/categorie_confirm_delete.html'
    success_url = reverse_lazy('stocks:categorie_list')
    permission_required = 'stocks.delete_category'


# ─── MOUVEMENTS ───────────────────────────────────────────────────────────────

class MouvementListView(LoginRequiredMixin, ListView):
    model = StockMovement
    template_name = 'stocks/mouvement_list.html'
    context_object_name = 'mouvements'
    paginate_by = 15

    def get_queryset(self):
        qs = StockMovement.objects.select_related('produit', 'utilisateur')
        produit = self.request.GET.get('produit', '')
        type_mv = self.request.GET.get('type', '')
        if produit:
            qs = qs.filter(produit__id=produit)
        if type_mv:
            qs = qs.filter(type_mouvement=type_mv)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['produits'] = Product.objects.all()
        ctx['type_choices'] = StockMovement.TYPE_CHOICES
        return ctx


@login_required
def ajouter_mouvement(request):
    if not request.user.has_perm('stocks.add_stockmovement'):
        messages.error(request, "Vous n'avez pas la permission d'effectuer cette action.")
        return redirect('stocks:mouvement_list')

    if request.method == 'POST':
        form = StockMovementForm(request.POST)
        if form.is_valid():
            try:
                mouvement = form.save(commit=False)
                mouvement.utilisateur = request.user
                mouvement.save()
                messages.success(request, "Mouvement de stock enregistré avec succès.")
                return redirect('stocks:mouvement_list')
            except ValueError as e:
                messages.error(request, str(e))
    else:
        form = StockMovementForm()
    return render(request, 'stocks/mouvement_form.html', {'form': form})


# ─── ALERTES ──────────────────────────────────────────────────────────────────

@login_required
def alertes_stock(request):
    produits_en_alerte = [p for p in Product.objects.select_related('categorie', 'fournisseur') if p.est_en_alerte]
    return render(request, 'stocks/alertes.html', {'produits': produits_en_alerte})
def mouvement_stock_add(request):
    if request.method == 'POST':
        form = StockMovementForm(request.POST)
        if form.is_valid():
            # commit=False permet d'ajouter l'utilisateur avant de sauvegarder
            mouvement = form.save(commit=False)
            if request.user.is_authenticated:
                mouvement.utilisateur = request.user
            
            try:
                mouvement.save() # Le calcul du stock se fait ici (via votre modèle)
                messages.success(request, "Le mouvement a été enregistré avec succès.")
                return redirect('stocks:mouvement_list') 
            except ValueError as e:
                # Capture l'erreur de stock insuffisant si elle passe la validation
                form.add_error('quantite', str(e))
    else:
        form = StockMovementForm()
    
    return render(request, 'stocks/mouvement_form.html', {'form': form})
