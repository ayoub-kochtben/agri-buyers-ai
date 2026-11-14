"""Point d'entrée de l'API FastAPI.

Routes de santé uniquement : /health (API) et /health/db (base + pgvector).
Pas de logique métier ici : c'est juste l'ossature technique.
"""

import psycopg
from fastapi import FastAPI
from fastapi.responses import JSONResponse

from app.config import settings

app = FastAPI(title="API acheteurs agroalimentaires")


@app.get("/health")
def health():
    """Vérifie que l'API répond."""
    return {"status": "ok"}


@app.get("/health/db")
def health_db():
    """Se connecte à PostgreSQL et vérifie que l'extension pgvector est installée.

    Renvoie {"db": "ok", "pgvector": true/false} si la connexion réussit,
    sinon une erreur 503 avec {"db": "erreur", "pgvector": false}.
    """
    # URL de connexion : DATABASE_URL en priorité, sinon construite depuis les variables
    url = settings.database_url
    if not url and settings.postgres_user and settings.postgres_password and settings.postgres_db:
        # Construction de l'URL à partir des variables séparées (hôte "db" = service compose)
        url = (
            f"postgresql://{settings.postgres_user}:{settings.postgres_password}"
            f"@db:5432/{settings.postgres_db}"
        )
    if not url:
        return JSONResponse(
            status_code=503,
            content={"db": "erreur", "pgvector": False, "detail": "DATABASE_URL manquante"},
        )

    try:
        # Connexion à PostgreSQL
        with psycopg.connect(url, connect_timeout=5) as conn:
            # Vérifie que l'extension vector est présente dans la base
            with conn.cursor() as cur:
                cur.execute("SELECT extname FROM pg_extension WHERE extname = 'vector'")
                ligne = cur.fetchone()
        pgvector = ligne is not None
        return {"db": "ok", "pgvector": pgvector}
    except psycopg.Error as e:
        # Base injoignable ou erreur SQL
        return JSONResponse(
            status_code=503,
            content={"db": "erreur", "pgvector": False, "detail": str(e)},
        )
