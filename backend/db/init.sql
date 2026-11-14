-- Script d'initialisation de PostgreSQL (premier démarrage du conteneur).
-- Active l'extension pgvector pour les recherches vectorielles.
CREATE EXTENSION IF NOT EXISTS vector;