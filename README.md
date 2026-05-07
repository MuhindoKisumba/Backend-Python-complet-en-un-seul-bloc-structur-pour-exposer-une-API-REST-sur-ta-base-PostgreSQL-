# API LOGISTIQUE – BACKEND PYTHON

Backend professionnel de gestion logistique développé avec FastAPI et PostgreSQL.

Ce système permet de gérer :

- Produits
- Stocks
- Commandes import/export
- Partenaires
- Tracking
- Dashboard KPI
- Alertes de stock

---

# STACK TECHNIQUE

Backend :
- Python 3
- FastAPI
- Uvicorn

Base de données :
- PostgreSQL

Librairies :
- psycopg2
- pydantic

Outils recommandés :
- VS Code
- Grafana
- pgAdmin

---

# STRUCTURE PROJET

api-logistique/
│
├── app.py
├── requirements.txt
├── README.md

---

# INSTALLATION

## 1. Cloner ou créer le projet

Créer un dossier :

mkdir api-logistique
cd api-logistique

---

## 2. Créer environnement virtuel

Linux / Ubuntu :

python3 -m venv venv
source venv/bin/activate

Windows :

python -m venv venv
venv\Scripts\activate

---

## 3. Installer dépendances

pip install fastapi uvicorn psycopg2-binary

---

# CONFIGURATION POSTGRESQL

Modifier dans app.py :

DB_CONFIG = {
    "host": "127.0.0.1",
    "port": 5432,
    "database": "logistique",
    "user": "Safina",
    "password": "1234"
}

---

# LANCER LE SERVEUR

python app.py

ou

uvicorn app:app --reload

---

# ACCES API

Documentation interactive :

http://127.0.0.1:8000/docs

Documentation ReDoc :

http://127.0.0.1:8000/redoc

---

# ENDPOINTS DISPONIBLES

## Accueil

GET /

Retour :

{
  "message": "API Logistique opérationnelle"
}

---

## Produits

GET /produits

Retourne tous les produits.

POST /produits

Créer un produit.

Exemple :

{
  "nom": "Ordinateur Dell Latitude",
  "description": "Portable professionnel",
  "categorie_id": 1,
  "poids": 2.5,
  "volume": 0.02,
  "valeur": 1200,
  "code_hs": "847130"
}

---

## Commandes

GET /commandes

Retourne toutes les commandes.

POST /commandes

Créer une commande.

Exemple :

{
  "type": "import",
  "partenaire_id": 1,
  "statut": "en cours",
  "montant_total": 5000
}

---

## Stocks

GET /stocks

Retourne l’état complet du stock.

---

## Tracking

GET /tracking

Retourne les mouvements logistiques.

---

## Dashboard KPI

GET /dashboard

Retour :

{
  "total_commandes": 100,
  "revenus": 150000,
  "stock_total": 2500
}

---

## Alertes

GET /alertes

Retourne les produits sous seuil critique.

---

# TEST RAPIDE

Tester API avec navigateur :

http://127.0.0.1:8000/dashboard

---

# TEST AVEC CURL

Produits :

curl http://127.0.0.1:8000/produits

Dashboard :

curl http://127.0.0.1:8000/dashboard

---

# INTEGRATION GRAFANA

Configurer source PostgreSQL :

Host: localhost:5432
Database: logistique
User: Safina
Password: 1234

Panels recommandés :

- Total commandes
- Chiffre d'affaires
- Stock global
- Alertes stock
- Expéditions en transit

---

# SECURITE (A AJOUTER EN PROD)

A implémenter :

- Authentification JWT
- Gestion rôles
- Chiffrement mots de passe
- Logs d’audit
- Limitation requêtes
- Variables d’environnement

---

# AMELIORATIONS FUTURES

Possibles extensions :

- Dashboard React
- Notifications Telegram
- IA prédictive
- Détection anomalies
- Cartographie temps réel
- API mobile

---

# COMMANDES UTILES

Installer dépendances :

pip install -r requirements.txt

Démarrer serveur :

python app.py

Mode développement :

uvicorn app:app --reload

---

# DEPANNAGE

Erreur connexion PostgreSQL :

Vérifier :

sudo systemctl status postgresql

---

Port occupé :

Changer :

uvicorn app:app --reload --port 9000

---

# AUTEUR

MUHINDO KISUMBA Abdiel

Projet logistique import/export PostgreSQL + FastAPI

Architecture orientée entreprise.
