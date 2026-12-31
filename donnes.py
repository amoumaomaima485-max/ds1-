import json

FICHIER = "data.json"

def charger():
    """Loads history from data.json; returns empty list on first run."""
    try:
        with open(FICHIER, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def sauvegarder(historique):
    """Saves history list to data.json."""
    with open(FICHIER, "w", encoding="utf-8") as f:
        json.dump(historique, f, ensure_ascii=False, indent=2)
