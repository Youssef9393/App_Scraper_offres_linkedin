from selenium import webdriver
from selenium.webdriver.common.by import By
from bd import collection
import time

# Configuration
EMAIL = "yeljaouhari01@gmail.com"
PASSWORD = "Youssef@165050"
RECHERCHE = "Data"

def scrapy_linkedin(RECHERCHE):
    collection.delete_many({})
    driver = webdriver.Chrome()
    
    # 1️⃣ Connexion
    driver.get("https://www.linkedin.com/login")
    time.sleep(2)
    driver.find_element(By.ID, "username").send_keys(EMAIL)
    driver.find_element(By.ID, "password").send_keys(PASSWORD)
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    time.sleep(3)

    # 2️⃣ Rechercher des offres
    url = f"https://www.linkedin.com/jobs/search/?keywords={RECHERCHE}"
    driver.get(url)
    time.sleep(3)

    seen_jobs = set()  # pour éviter les doublons

    try:
        while True:  # scroll infini
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(5)

            job_cards = driver.find_elements(By.CSS_SELECTOR, "div.job-card-container")

            nouvelles_offres = []

            for card in job_cards:
                try:
                    lien = card.find_element(By.CSS_SELECTOR, "a").get_attribute("href")
                    if lien in seen_jobs:
                        continue
                    seen_jobs.add(lien)
                except:
                    continue

                try:
                    titre = card.find_element(By.CSS_SELECTOR, ".job-card-list__title--link").text.strip()
                except:
                    titre = None

                try:
                    entreprise = card.find_element(By.CSS_SELECTOR, ".artdeco-entity-lockup__subtitle").text.strip()
                except:
                    entreprise = None

                try:
                    localisation = card.find_element(By.CSS_SELECTOR, ".job-card-container__metadata-wrapper").text.strip()
                except:
                    localisation = None

                try:
                    description = driver.find_element(By.CSS_SELECTOR, ".jobs-description__content").text.strip()
                except:
                    description = None

                nouvelles_offres.append({
                    "titre": titre,
                    "entreprise": entreprise,
                    "localisation": localisation,
                    "Description": description,
                    "lien": lien
                })

            if nouvelles_offres:
                collection.insert_many(nouvelles_offres)  # enregistre directement dans Oracle
                print(f"{len(nouvelles_offres)} nouvelles offres enregistrées.")

            time.sleep(2)  # attendre avant le prochain scroll
    except KeyboardInterrupt:
        print("Scraping arrêté par l'utilisateur.")
    finally:
        driver.quit()

scrapy_linkedin(RECHERCHE)