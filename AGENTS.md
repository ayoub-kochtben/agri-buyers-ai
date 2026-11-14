# AGENTS.md — Règles permanentes du projet

## PROJET

Plateforme IA qui trouve des acheteurs (importateurs, grossistes, distributeurs)
de produits agroalimentaires (dattes, pommes, tomates...) dans le monde entier.

## STACK FIXE (ne change jamais sans demande explicite de l'utilisateur)

- **Backend** : Python 3.11 + FastAPI
- **Base de données** : PostgreSQL + pgvector
- **Déploiement** : Docker Compose
- **Frontend (plus tard)** : Next.js + Tailwind
- **IA** : fournisseur LLM configurable via `.env` (`LLM_BASE_URL`, `LLM_API_KEY`,
  `LLM_MODEL`), format compatible OpenAI. Par défaut Gemini, avec un fournisseur
  de secours. Aucun nom de modèle ni clé en dur dans le code.

## RÈGLES DE TRAVAIL

1. **Une tâche à la fois.** Ne faire que ce qui est demandé, rien d'autre.
2. **Plan avant code** : écrire un plan court (5 lignes max) et attendre l'accord
   de l'utilisateur si la tâche touche plus de 3 fichiers.
3. **Aucun secret dans le code ni dans git** : tout passe par `.env`
   (fournir un `.env.example` sans valeurs réelles).
4. **Provenance des données** : chaque donnée d'entreprise garde sa source,
   sa date et un score de confiance.
5. **Ne jamais inventer de données** : si une info manque, mettre `null`.
6. **Code simple**, commenté en français, avec des tests pour la logique importante.
7. **À la fin de chaque tâche**, donner : la liste des fichiers créés ou modifiés,
   la commande pour lancer/tester, et ce qui reste à faire.
8. **Respecter les quotas gratuits des API** : cache des résultats, pauses entre
   appels, nouvelle tentative avec attente si limite atteinte.

## STRUCTURE CIBLE

```
backend/
frontend/
data/reference/
scripts/
docs/
docker-compose.yml
```
