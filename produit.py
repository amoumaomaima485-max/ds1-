from api import convertir_usd
from donnees import charger, sauvegarder

def lire_montant(message):
    """Protects numeric input with try/except."""
    while True:
        try:
            val = float(input(message))
            if val <= 0:
                print("  Entrez un montant positif.")
                continue
            return val
        except ValueError:
            print("  Erreur : entrez un nombre valide (ex: 50 ou 12.5).")

def afficher(historique):
    if not historique:
        print("  (Aucune conversion enregistrée)")
        return
    for item in historique:
        print(f"  {item['usd']} USD -> {item['resultat']} {item['devise']} (taux: {item['taux']})")

def chercher(historique):
    cible = input("Devise à chercher (ex: EUR, GBP, JPY) : ").upper().strip()
    trouves = [x for x in historique if x["devise"] == cible]
    if not trouves:
        print(f"  Aucune conversion trouvée pour {cible}.")
    else:
        afficher(trouves)

def menu():
    historique = charger()
    while True:
        print("\n=== Convertisseur USD ===")
        print("1) Convertir   2) Historique   3) Chercher par devise   4) Quitter")
        choix = input("> ").strip()

        if choix == "1":
            montant = lire_montant("Montant en USD ($) : ")
            devise = input("Devise cible (EUR, GBP, JPY, CAD, CHF...) : ").upper().strip()
            resultat, taux = convertir_usd(montant, devise)
            if resultat is None:
                print("  Erreur : devise inconnue ou pas de connexion Internet.")
            else:
                print(f"  Résultat : {montant} USD = {resultat} {devise} (taux : {taux})")
                historique.append({
                    "usd": montant,
                    "devise": devise,
                    "resultat": resultat,
                    "taux": taux
                })
                sauvegarder(historique)
        elif choix == "2":
            afficher(historique)
        elif choix == "3":
            chercher(historique)
        elif choix == "4":
            print("Au revoir !")
            break
        else:
            print("  Choix invalide.")

if __name__ == "__main__":
    menu()
