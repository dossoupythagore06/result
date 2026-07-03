import os
import datetime

import discord
from discord.ext import tasks
from dotenv import load_dotenv
from zoneinfo import ZoneInfo

load_dotenv()

TOKEN = os.environ["DISCORD_TOKEN"]
CHANNEL_ID = int(os.environ["REMINDER_CHANNEL_ID"])
REMINDER_MESSAGE = os.environ.get("REMINDER_MESSAGE", "N'oublie pas ton rappel !")
TIMEZONE = ZoneInfo(os.environ.get("REMINDER_TIMEZONE", "Europe/Paris"))

hour, minute = (int(part) for part in os.environ.get("REMINDER_TIME", "09:00").split(":"))
REMINDER_TIME = datetime.time(hour=hour, minute=minute, tzinfo=TIMEZONE)

intents = discord.Intents.default()
client = discord.Client(intents=intents)


@tasks.loop(time=REMINDER_TIME)
async def send_reminder():
    channel = client.get_channel(CHANNEL_ID)
    if channel is None:
        channel = await client.fetch_channel(CHANNEL_ID)
    await channel.send(REMINDER_MESSAGE)


@client.event
async def on_ready():
    print(f"Connecte en tant que {client.user}")
    if not send_reminder.is_running():
        send_reminder.start()


client.run(TOKEN)
