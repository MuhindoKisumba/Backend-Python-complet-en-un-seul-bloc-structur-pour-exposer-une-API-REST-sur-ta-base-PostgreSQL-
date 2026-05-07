from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import psycopg2
from psycopg2.extras import RealDictCursor
from typing import Optional, List

# ==============================
# CONFIG DATABASE
# ==============================

DB_CONFIG = {
    "host": "127.0.0.1",
    "port": 5432,
    "database": "logistique",
    "user": "Safina",
    "password": "1234"
}

# ==============================
# FASTAPI INIT
# ==============================

app = FastAPI(
    title="API Logistique",
    version="1.0",
    description="Backend logistique import/export"
)

# ==============================
# DATABASE CONNECTION
# ==============================

def get_connection():
    return psycopg2.connect(
        host=DB_CONFIG["host"],
        port=DB_CONFIG["port"],
        database=DB_CONFIG["database"],
        user=DB_CONFIG["user"],
        password=DB_CONFIG["password"],
        cursor_factory=RealDictCursor
    )

# ==============================
# MODELS
# ==============================

class Produit(BaseModel):
    nom: str
    description: str
    categorie_id: int
    poids: float
    volume: float
    valeur: float
    code_hs: str

class Commande(BaseModel):
    type: str
    partenaire_id: int
    statut: str
    montant_total: float

# ==============================
# ROOT
# ==============================

@app.get("/")
def home():
    return {"message": "API Logistique opérationnelle"}

# ==============================
# PRODUITS
# ==============================

@app.get("/produits")
def get_produits():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM logistique.produits")
    data = cur.fetchall()
    conn.close()
    return data

@app.post("/produits")
def create_produit(produit: Produit):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO logistique.produits
        (nom, description, categorie_id, poids, volume, valeur, code_hs)
        VALUES (%s,%s,%s,%s,%s,%s,%s)
        RETURNING id
    """, (
        produit.nom,
        produit.description,
        produit.categorie_id,
        produit.poids,
        produit.volume,
        produit.valeur,
        produit.code_hs
    ))

    new_id = cur.fetchone()
    conn.commit()
    conn.close()

    return {"message": "Produit créé", "id": new_id}

# ==============================
# COMMANDES
# ==============================

@app.get("/commandes")
def get_commandes():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT c.*, p.nom AS partenaire
        FROM logistique.commandes c
        JOIN logistique.partenaires p
        ON c.partenaire_id = p.id
    """)

    data = cur.fetchall()
    conn.close()
    return data

@app.post("/commandes")
def create_commande(cmd: Commande):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO logistique.commandes
        (type, partenaire_id, statut, montant_total)
        VALUES (%s,%s,%s,%s)
        RETURNING id
    """, (
        cmd.type,
        cmd.partenaire_id,
        cmd.statut,
        cmd.montant_total
    ))

    new_id = cur.fetchone()
    conn.commit()
    conn.close()

    return {"message": "Commande créée", "id": new_id}

# ==============================
# STOCK
# ==============================

@app.get("/stocks")
def get_stocks():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            p.nom,
            s.quantite,
            e.nom AS entrepot
        FROM logistique.stocks s
        JOIN logistique.produits p ON p.id = s.produit_id
        JOIN logistique.entrepots e ON e.id = s.entrepot_id
    """)

    data = cur.fetchall()
    conn.close()
    return data

# ==============================
# TRACKING
# ==============================

@app.get("/tracking")
def get_tracking():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT *
        FROM logistique.tracking
        ORDER BY date_update DESC
    """)

    data = cur.fetchall()
    conn.close()
    return data

# ==============================
# KPI DASHBOARD
# ==============================

@app.get("/dashboard")
def dashboard():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) FROM logistique.commandes")
    commandes = cur.fetchone()["count"]

    cur.execute("SELECT SUM(montant_total) FROM logistique.commandes")
    revenus = cur.fetchone()["sum"]

    cur.execute("SELECT SUM(quantite) FROM logistique.stocks")
    stock = cur.fetchone()["sum"]

    conn.close()

    return {
        "total_commandes": commandes,
        "revenus": revenus,
        "stock_total": stock
    }

# ==============================
# ALERTES STOCK
# ==============================

@app.get("/alertes")
def alertes_stock():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            p.nom,
            s.quantite,
            s.seuil_alerte
        FROM logistique.stocks s
        JOIN logistique.produits p
        ON p.id = s.produit_id
        WHERE s.quantite < s.seuil_alerte
    """)

    data = cur.fetchall()
    conn.close()

    return data

# ==============================
# RUN
# ==============================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)