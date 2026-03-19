import os
import sys

# Ajout du path src pour que les imports fonctionnent
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))

from create_ingestion import clean_events

# -----------------------------
# Test nettoyage des événements
# -----------------------------
def test_clean_events_removes_invalid():
    """Vérifie que les événements invalides sont supprimés."""

    raw_events = [
        {
            "uid": "1",
            "title_fr": "Concert test",
            "description_fr": "Un super concert",
            "location_name": "Toulouse",
            "location_address": "Centre-ville",
            "firstdate_begin": "2026-03-01T18:00:00Z",
            "lastdate_end": "2026-03-01T20:00:00Z"
        },
        {
            "uid": None,
            "title_fr": "Bad",
            "description_fr": "Desc"
        },
        {
            "uid": "2",
            "title_fr": "",
            "description_fr": "Sans titre"
        }
    ]

    cleaned = clean_events(raw_events)

    assert len(cleaned) == 1
    assert cleaned[0]["uid"] == "1"