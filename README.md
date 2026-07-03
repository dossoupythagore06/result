# result

Bot Discord qui envoie un message de rappel automatique tous les jours a une heure fixe.

## Installation

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Remplis `.env` :

- `DISCORD_TOKEN` : token du bot (portail developpeur Discord)
- `REMINDER_CHANNEL_ID` : ID du salon ou envoyer le rappel
- `REMINDER_TIME` : heure au format `HH:MM` (24h)
- `REMINDER_TIMEZONE` : fuseau horaire (ex: `Europe/Paris`)
- `REMINDER_MESSAGE` : texte du rappel

## Lancer le bot

```bash
python bot.py
```
