# GestStock PME — Gestion des Stocks Django

## Prérequis
- Python 3.10+
- PostgreSQL (ou MySQL)

## Installation

### 1. Cloner / extraire le projet
```bash
cd gestion_stocks
```

### 2. Créer un environnement virtuel
```bash
python -m venv venv
source venv/bin/activate          # Linux/Mac
venv\Scripts\activate             # Windows
```

### 3. Installer les dépendances
```bash
pip install -r requirements.txt
```

### 4. Configurer la base de données
Copier `.env.example` en `.env` et renseigner les valeurs :
```bash
cp .env.example .env
```
Éditer `.env` :
```
SECRET_KEY=une-cle-secrete-longue-et-aleatoire
DEBUG=True
DB_NAME=gestion_stocks_db
DB_USER=postgres
DB_PASSWORD=votre_mot_de_passe
DB_HOST=localhost
DB_PORT=5432
```

Créer la base de données PostgreSQL :
```sql
CREATE DATABASE gestion_stocks_db;
```

### 5. Appliquer les migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Créer les rôles système
```bash
python manage.py createsystemroles
```

### 7. Créer un superutilisateur
```bash
python manage.py createsuperuser
```

### 8. Lancer le serveur
```bash
python manage.py runserver
```

Ouvrir : http://127.0.0.1:8000

---

## Structure des rôles

| Rôle              | Permissions                                         |
|-------------------|-----------------------------------------------------|
| Admin             | Accès complet (superuser Django)                    |
| Responsable Stock | CRUD produits, fournisseurs, catégories + mouvements |
| Magasinier        | Lecture + enregistrement de mouvements              |

L'inscription libre affecte automatiquement le rôle **Magasinier**.  
L'admin peut créer des comptes avec n'importe quel rôle via `/accounts/creer-utilisateur/`.

---

## Fonctionnalités
- Authentification complète (email comme identifiant)
- CRUD Produits avec référence, prix, stock, seuil d'alerte
- Mouvements de stock (entrée/sortie) avec mise à jour automatique du stock
- Alertes visuelles si stock ≤ seuil
- Listing fournisseurs avec nombre de produits
- Visualisation par catégorie et par fournisseur
- Pagination sur toutes les listes
- Vues génériques CBV (ListView, DetailView, CreateView, UpdateView, DeleteView)
