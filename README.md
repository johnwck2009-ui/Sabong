# SABONG Football History

SABONG is a self-contained Telegram football history archive. It shares short entries about legendary players, major tournaments and important milestones in the game.

## Commands

- `/start` — Start the bot
- `/legend` — Discover a famous footballer
- `/tournament` — Read about a historic tournament
- `/milestone` — Explore an important moment in football history
- `/history` — Get a random history entry
- `/help` — Show the command guide

## Requirements

- Python 3.10 or newer
- A Telegram bot token from [@BotFather](https://t.me/BotFather)

All entries are stored in `bot.py`. The bot does not use API-Football, any external API key, a database, or any external football-data service.

## Run locally

```bash
pip install -r requirements.txt
export TELEGRAM_BOT_TOKEN="YOUR_BOT_TOKEN"
python bot.py
```

On Windows PowerShell:

```powershell
$env:TELEGRAM_BOT_TOKEN="YOUR_BOT_TOKEN"
python bot.py
```

## Deployment

Set `TELEGRAM_BOT_TOKEN` in your hosting provider's environment variables and use:

- Build command: `pip install -r requirements.txt`
- Start command: `python bot.py`

The history archive is built into the source code, so no database or external data service is needed.
