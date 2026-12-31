# USD-Convert — Convertisseur de devises en temps réel

Mini-logiciel en ligne de commande développé dans le cadre de l'Atelier de Programmation Python (ECUEF132).

## Fonctionnalités
- Conversion en temps réel d'un montant en USD vers n'importe quelle devise mondiale via l'**API Frankfurter**.
- Sauvegarde automatique de l'historique des conversions dans `data.json`.
- Recherche des conversions passées par devise.
- Protection contre les erreurs de saisie (`try / except`).

## Architecture
- `donnes.py` : chargement et sauvegarde des données JSON.
- `api.py` : requêtes HTTP vers `api.frankfurter.app` et calcul du taux.
- `produit.py` : menu interactif et validation des entrées utilisateur.

## Lancement
```bash
python produit.py
```
