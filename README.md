# Uptime Notifier

Surveille une liste de services (sites web, API...) et envoie une notification dès qu'un service tombe en panne (ou revient en ligne).

## Fonctionnement

Le script vérifie périodiquement chaque service configuré via une requête HTTP. Si le statut change (up → down ou down → up), une notification est envoyée via un webhook (Slack, Discord, ntfy.sh, ou tout service compatible).

## Installation

```bash
pip install -r requirements.txt
```

## Configuration

1. Copiez le fichier d'exemple :
   ```bash
   cp config.example.ini config.ini
   ```
2. Éditez `config.ini` :
   - `check_interval` : intervalle entre deux vérifications (en secondes)
   - `webhook_url` : URL du webhook pour recevoir les notifications
   - Section `[services]` : liste des services à surveiller au format `nom = url`

## Utilisation

```bash
python monitor.py
```

Le script tourne en continu et affiche les notifications dans la console si aucun `webhook_url` n'est configuré.

## Licence

Ce projet est libre d'utilisation.
