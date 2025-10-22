#!/usr/bin/env bash
# Ce script démarre l'application FastAPI sur Render

# Lancer uvicorn pour FastAPI
uvicorn backend:app --host 0.0.0.0 --port 8000
