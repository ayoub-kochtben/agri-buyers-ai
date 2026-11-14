"""Configuration du backend, lue depuis les variables d'environnement (.env).

Aucune valeur en dur : chaque variable vient du fichier .env
(voir .env.example pour la liste des variables attendues).
"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Toutes les variables de configuration du projet."""

    model_config = SettingsConfigDict(
        env_file=".env",       # lire le fichier .env s'il existe
        env_file_encoding="utf-8",
        extra="ignore",        # ignorer les variables non déclarées ici
    )

    # --- Base de données PostgreSQL ---
    postgres_user: str | None = None
    postgres_password: str | None = None
    postgres_db: str | None = None
    # URL complète de connexion, ex : postgresql://user:pass@db:5432/base
    database_url: str | None = None

    # --- Fournisseur LLM principal (format compatible OpenAI) ---
    llm_base_url: str | None = None
    llm_api_key: str | None = None
    llm_model: str | None = None

    # --- Fournisseur LLM de secours (fallback) ---
    llm_fallback_base_url: str | None = None
    llm_fallback_api_key: str | None = None
    llm_fallback_model: str | None = None


# Instance unique partagée par toute l'application
settings = Settings()
