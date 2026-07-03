# multi-bot

Bot Discord multi-fonctions : moderation, musique, commandes utilitaires et rappels.

## Fonctions

- **Moderation** : `!kick`, `!ban`, `!unban`, `!mute`, `!unmute`, `!clear`, anti-spam automatique (timeout si trop de messages en peu de temps).
- **Musique** : `!join`, `!leave`, `!play <recherche ou url>`, `!pause`, `!resume`, `!skip`, `!stop`, `!queue`.
- **Utilitaires** : `!ping`, `!info`, `!serverinfo`, `!userinfo`, `!poll "question" "option1" "option2" ...`.
- **Rappels** : `!remind <duree> <message>` (duree au format `10s`, `5m`, `2h`, `1d`, combinable ex: `1h30m`).

## Prerequis

- Python 3.11+
- [ffmpeg](https://ffmpeg.org/) installe sur le systeme et accessible dans le `PATH` (necessaire pour la musique)

## Installation

```bash
cd multi-bot
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Remplis `.env` :

- `DISCORD_TOKEN` : token du bot (portail developpeur Discord)
- `BOT_PREFIX` : prefixe des commandes (`!` par defaut)

## Permissions Discord requises

Active les intents `Server Members` et `Message Content` dans le portail developpeur, et invite le bot avec les permissions : gerer les messages, expulser/bannir des membres, moderer les membres (timeout), se connecter/parler en vocal.

## Lancer le bot

```bash
python bot.py
```

## Deploiement sur Render (mise en ligne 24/7)

Le depot contient un `render.yaml` (a la racine) et un `Dockerfile` (avec ffmpeg
inclus) prets a l'emploi. Le bot lance aussi un petit serveur HTTP interne pour
respecter le plan gratuit de Render qui exige un port ouvert.

1. Va sur https://render.com et connecte-toi avec ton compte GitHub.
2. Clique **New → Blueprint** et selectionne ce depot (`dossoupythagore06/result`).
   Render detecte automatiquement le `render.yaml`.
3. Dans les variables d'environnement, renseigne **`DISCORD_TOKEN`** avec le token
   de ton bot (onglet Bot du portail developpeur). Ne le mets jamais dans le code.
4. Clique **Apply / Deploy**. Render build l'image Docker et lance le bot.
5. Le bot passe **en ligne** sur ton serveur Discord une fois le deploiement termine.

Note : sur le plan gratuit, le service peut se mettre en veille apres une periode
d'inactivite HTTP. Pour un bot toujours actif, utilise un plan payant ou un service
de "ping" externe qui appelle l'URL du service regulierement.
