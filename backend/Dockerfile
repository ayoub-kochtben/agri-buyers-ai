# Image Python 3.11 slim pour le backend FastAPI
FROM python:3.11-slim

# Répertoire de travail dans le conteneur
WORKDIR /app

# Installer d'abord les dépendances (meilleur cache Docker)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copier le reste du code backend
COPY . .

# Lancer l'API (le --reload est géré par docker-compose en dev)
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
