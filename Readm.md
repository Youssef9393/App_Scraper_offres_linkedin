☁️ 6. Déploiement (exemple avec Render)

Crée un dépôt GitHub contenant ton projet.

Va sur https://render.com
.

Crée un nouveau Web Service → connecte ton repo GitHub.

Commande de démarrage :

uvicorn main:app --host 0.0.0.0 --port 10000


Ton API sera accessible sur une URL comme :
👉 https://offres-api.onrender.com/offres

⚡ 7. Bonus : scraping automatique toutes les X heures

Sur Render ou Railway, tu peux ajouter un cron job :

curl -X POST https://offres-api.onrender.com/offres/scraper