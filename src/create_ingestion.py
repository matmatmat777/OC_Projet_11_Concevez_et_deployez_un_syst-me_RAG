import requests
import os
import json
import re
from dotenv import load_dotenv

# ----------------------------
# Configuration
# ----------------------------
load_dotenv()

EXPORT_URL = (
    "https://public.opendatasoft.com/api/explore/v2.1/catalog/datasets/"
    "evenements-publics-openagenda/exports/json"
    "?select=*"
    "&where=%28firstdate_begin%3E%272025-03-05T00%3A00%3A00Z%27%29+AND+%28"
    "location_department%3D%22Ari%C3%A8ge%22+OR+"
    "location_department%3D%22Aude%22+OR+"
    "location_department%3D%22Aveyron%22+OR+"
    "location_department%3D%22Gard%22+OR+"
    "location_department%3D%22Haute-Garonne%22+OR+"
    "location_department%3D%22Gers%22+OR+"
    "location_department%3D%22H%C3%A9rault%22+OR+"
    "location_department%3D%22Lot%22+OR+"
    "location_department%3D%22Loz%C3%A8re%22+OR+"
    "location_department%3D%22Hautes-Pyr%C3%A9n%C3%A9es%22+OR+"
    "location_department%3D%22Pyr%C3%A9n%C3%A9es-Orientales%22+OR+"
    "location_department%3D%22Tarn%22+OR+"
    "location_department%3D%22Tarn-et-Garonne%22%29"
    "&limit=-1&timezone=UTC&use_labels=false&compressed=false&epsg=4326"
)

# ----------------------------
# Nettoyage du texte
# ----------------------------
def clean_text(text):
    if not text:
        return ""
    text = re.sub(r"<[^>]+>", " ", text)  # enlever HTML
    text = re.sub(r"\s+", " ", text)      # espaces multiples
    return text.strip()

# ----------------------------
# Récupération de tous les événements
# ----------------------------
def fetch_all_events():
    print("📡 Récupération de tous les événements Occitanie via /exports/json ...")
    response = requests.get(EXPORT_URL)
    if response.status_code != 200:
        print("Erreur API:", response.text)
        return []
    data = response.json()
    print(f"➡️ {len(data)} événements bruts récupérés.")
    return data

# ----------------------------
# Nettoyage, dates et déduplication
# ----------------------------
def clean_events(events):
    cleaned = {}
    for record in events:
        uid = record.get("uid")
        if not uid:
            continue

        title = clean_text(record.get("title_fr"))
        description = clean_text(record.get("description_fr"))
        location = clean_text(record.get("location_name"))
        location_address = clean_text(record.get("location_address"))

        # Récupération des dates
        firstdate_begin = record.get("firstdate_begin")
        lastdate_end = record.get("lastdate_end")
        if not firstdate_begin and record.get("timings"):
            firstdate_begin = record["timings"][0].get("begin")
            lastdate_end = record["timings"][0].get("end")

        if not title or not description:
            continue

        text_content = (
            f"Titre: {title}\n"
            f"Description: {description}\n"
            f"Lieu: {location}\n"
            f"Addresse: {location_address}\n"
            f"Date de début: {firstdate_begin}\n"
            f"Date de fin: {lastdate_end}"
        )

        cleaned[uid] = {
            "uid": uid,
            "title": title,
            "description": description,
            "location": location,
            "location_address": location_address,
            "start_date": firstdate_begin,
            "end_date": lastdate_end,
            "text": text_content
        }

    print(f"➡️ {len(cleaned)} événements nettoyés et uniques.")
    return list(cleaned.values())

# ----------------------------
# Sauvegarde JSON
# ----------------------------
def save_events(events, filename):
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(events, f, ensure_ascii=False, indent=2)

# ----------------------------
# Pipeline principal
# ----------------------------
if __name__ == "__main__":
    # Récupération brute
    raw_events = fetch_all_events()
    save_events(raw_events, "data/raw/events_raw.json")

    # Nettoyage et enrichissement
    cleaned = clean_events(raw_events)
    save_events(cleaned, "data/clean/events_clean.json")

    # Comptage final
    print("\n🎉 Données enregistrées dans :")
    print("   - data/raw/events_raw.json")
    print("   - data/clean/events_clean.json")
    print(f"📊 Total raw: {len(raw_events)}, total clean: {len(cleaned)}")