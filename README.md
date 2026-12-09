# Agri-Buyers AI

Plateforme IA pour trouver des **acheteurs de produits agroalimentaires** (importateurs, grossistes, distributeurs) dans le monde entier : dattes, pommes, tomates…

> **État du projet : ossature technique.** La base PostgreSQL + pgvector et le backend FastAPI démarrent avec Docker Compose et exposent des routes de santé. La recherche d'acheteurs et le frontend restent à construire.

## Objectif

- Rechercher des entreprises acheteuses par produit et par pays
- Conserver pour chaque donnée d'entreprise **sa source, sa date et un score de confiance**
- Ne jamais inventer de données : une information manquante reste `null`
- Utiliser un LLM configurable (format compatible OpenAI) avec un fournisseur de secours

## Stack

| Couche | Technologie |
| --- | --- |
| Backend | Python 3.11 + FastAPI |
| Base de données | PostgreSQL 16 + pgvector |
| Déploiement | Docker Compose |
| IA | LLM compatible OpenAI, configuré par `.env` (Gemini par défaut + secours) |
| Frontend (à venir) | Next.js + Tailwind |

## Structure

```
backend/
├── app/
│   ├── main.py        Application FastAPI (routes)
│   └── config.py      Lecture de la configuration (.env)
├── db/init.sql        Active l'extension pgvector au premier démarrage
├── Dockerfile
└── requirements.txt
docker-compose.yml     Services db (pgvector) + backend
.env.example           Modèle de configuration, sans valeurs réelles
AGENTS.md              Règles du projet pour les agents IA
```

Structure cible : `backend/`, `frontend/`, `data/reference/`, `scripts/`, `docs/`.

## Démarrage rapide

Prérequis : [Docker](https://www.docker.com/) avec Docker Compose.

1. Copier le fichier d'exemple et remplir les valeurs :

   ```bash
   cp .env.example .env
   ```

2. Lancer la base et le backend :

   ```bash
   docker compose up --build
   ```

   Le backend attend que la base soit prête (healthcheck), puis démarre sur <http://localhost:8000> avec rechargement automatique.

3. Vérifier que tout fonctionne :

   ```bash
   curl http://localhost:8000/health      # {"status":"ok"}
   curl http://localhost:8000/health/db   # {"db":"ok","pgvector":true}
   ```

La documentation interactive de l'API est disponible sur <http://localhost:8000/docs>.

## Configuration (`.env`)

| Variable | Rôle |
| --- | --- |
| `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB` | Identifiants de la base PostgreSQL |
| `DATABASE_URL` | URL de connexion, ex. `postgresql://user:password@db:5432/mabase` |
| `LLM_BASE_URL`, `LLM_API_KEY`, `LLM_MODEL` | Fournisseur LLM principal |
| `LLM_FALLBACK_BASE_URL`, `LLM_FALLBACK_API_KEY`, `LLM_FALLBACK_MODEL` | Fournisseur LLM de secours |

Aucun secret n'est versionné : le fichier `.env` est ignoré par Git.

## Feuille de route

- [x] Ossature : Docker Compose, FastAPI, PostgreSQL + pgvector
- [ ] Modèle de données des entreprises (source, date, score de confiance)
- [ ] Collecte et recherche d'acheteurs par produit et par pays
- [ ] Intégration du LLM (principal + secours, cache et gestion des quotas)
- [ ] Frontend Next.js + Tailwind

## Règles du projet

Les règles de travail (une tâche à la fois, aucun secret dans Git, provenance des données, code commenté en français, tests pour la logique importante) sont décrites dans [AGENTS.md](AGENTS.md).
