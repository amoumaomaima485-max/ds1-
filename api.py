import urllib.request
import json

def convertir_usd(montant, devise):
    """Fetches USD -> devise rate and returns (resultat, taux) or (None, None)."""
    devise = devise.upper().strip()
     url = f"https://api.frankfurter.dev/v1/latest?base=USD&symbols={devise}"

    try:
        with urllib.request.urlopen(url, timeout=5) as response:
            data = json.loads(response.read().decode("utf-8"))
            taux = data["rates"][devise]
            resultat = round(montant * taux, 2)
            return resultat, taux
    except Exception:
        return None, None
