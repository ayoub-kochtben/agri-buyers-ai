# Agri-Buyers AI

Plateforme IA pour trouver des acheteurs (importateurs, grossistes, distributeurs)
de produits agroalimentaires dans le monde entier.

## Démarrage rapide

1. Copier le fichier d'exemple et remplir les valeurs :

   ```bash
   cp .env.example .env
   ```

2. Lancer la base et le backend :

   ```bash
   docker compose up --build
   ```

3. Tester les deux routes de santé :

   ```bash
   curl http://localhost:8000/health
   curl http://localhost:8000/health/db
   ```

   - `/health` doit renvoyer `{"status":"ok"}`
   - `/health/db` doit renvoyer `{"db":"ok","pgvector":true}`

## Stack

- Backend : Python 3.11 + FastAPI
- Base : PostgreSQL + pgvector (Docker Compose)
- Frontend (plus tard) : Next.js + Tailwind
