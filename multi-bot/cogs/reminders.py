import asyncio
import re

from discord.ext import commands

DURATION_PATTERN = re.compile(r"(\d+)([smhd])")
UNIT_SECONDS = {"s": 1, "m": 60, "h": 3600, "d": 86400}
MAX_DURATION_SECONDS = 30 * 86400


def parse_duration(text: str) -> int | None:
    matches = DURATION_PATTERN.findall(text)
    if not matches:
        return None
    return sum(int(value) * UNIT_SECONDS[unit] for value, unit in matches)


class Reminders(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.command(name="remind")
    async def remind(self, ctx: commands.Context, duration: str, *, message: str):
        seconds = parse_duration(duration)
        if seconds is None or seconds <= 0:
            await ctx.send("Format de duree invalide. Exemples : 10s, 5m, 2h, 1d")
            return
        if seconds > MAX_DURATION_SECONDS:
            await ctx.send("Duree maximale : 30 jours.")
            return

        await ctx.send(f"D'accord {ctx.author.mention}, je te rappellerai dans {duration} : {message}")
        await asyncio.sleep(seconds)
        await ctx.send(f"{ctx.author.mention} Rappel : {message}")


async def setup(bot: commands.Bot):
    await bot.add_cog(Reminders(bot))
