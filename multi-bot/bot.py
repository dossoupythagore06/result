import asyncio
import logging
import os

import discord
from discord.ext import commands
from dotenv import load_dotenv

from keep_alive import start_keep_alive

load_dotenv()

TOKEN = os.environ["DISCORD_TOKEN"]
PREFIX = os.environ.get("BOT_PREFIX", "!")

logging.basicConfig(level=logging.INFO)

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix=PREFIX, intents=intents)

INITIAL_EXTENSIONS = [
    "cogs.moderation",
    "cogs.music",
    "cogs.utility",
    "cogs.reminders",
]


@bot.event
async def on_ready():
    print(f"Connecte en tant que {bot.user} (prefixe: {PREFIX})")


async def main():
    await start_keep_alive()
    async with bot:
        for extension in INITIAL_EXTENSIONS:
            await bot.load_extension(extension)
        await bot.start(TOKEN)


if __name__ == "__main__":
    asyncio.run(main())
