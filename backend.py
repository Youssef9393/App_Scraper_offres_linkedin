from fastapi import FastAPI, Query
from bd import collection

app = FastAPI()

@app.get("/home")
def home():
    return {"message": "Bienvenue dans l’API des offres de stage"}

@app.get("/offres")
def get_offres():
    offres = list(collection.find({}, {"_id": 0}))
    return {"nombre": len(offres), "offres": offres}

@app.get("/offres/recherche")
def search_offre(titre: str = Query(...)):
    resultats = list(collection.find({"titre": {"$regex": titre, "$options": "i"}}, {"_id": 0}))
    return {"offres_trouvees": resultats}

# @app.post("/offres/scraper")
# def update_offres():
#     offres = scrapy_linkedin()
#     return {"message": f"{len(offres)} nouvelles offres ajoutées."}
