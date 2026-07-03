import datetime
import time
from collections import defaultdict, deque

import discord
from discord.ext import commands

SPAM_MESSAGE_LIMIT = 5
SPAM_INTERVAL_SECONDS = 5
SPAM_TIMEOUT_MINUTES = 5


class Moderation(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot
        self._message_times: dict[int, deque] = defaultdict(deque)

    @commands.Cog.listener()
    async def on_message(self, message: discord.Message):
        if message.author.bot or message.guild is None:
            return

        times = self._message_times[message.author.id]
        now = time.monotonic()
        times.append(now)
        while times and now - times[0] > SPAM_INTERVAL_SECONDS:
            times.popleft()

        if len(times) > SPAM_MESSAGE_LIMIT:
            times.clear()
            member = message.author
            if isinstance(member, discord.Member) and member.guild.me.guild_permissions.moderate_members:
                until = discord.utils.utcnow() + datetime.timedelta(minutes=SPAM_TIMEOUT_MINUTES)
                try:
                    await member.timeout(until, reason="Anti-spam automatique")
                    await message.channel.send(
                        f"{member.mention} a ete mis en sourdine {SPAM_TIMEOUT_MINUTES} min pour spam."
                    )
                except discord.Forbidden:
                    pass

    @commands.command(name="kick")
    @commands.has_permissions(kick_members=True)
    @commands.bot_has_permissions(kick_members=True)
    async def kick(self, ctx: commands.Context, member: discord.Member, *, reason: str = "Non precise"):
        await member.kick(reason=reason)
        await ctx.send(f"{member} a ete expulse. Raison : {reason}")

    @commands.command(name="ban")
    @commands.has_permissions(ban_members=True)
    @commands.bot_has_permissions(ban_members=True)
    async def ban(self, ctx: commands.Context, member: discord.Member, *, reason: str = "Non precise"):
        await member.ban(reason=reason)
        await ctx.send(f"{member} a ete banni. Raison : {reason}")

    @commands.command(name="unban")
    @commands.has_permissions(ban_members=True)
    @commands.bot_has_permissions(ban_members=True)
    async def unban(self, ctx: commands.Context, user_id: int):
        await ctx.guild.unban(discord.Object(id=user_id))
        await ctx.send(f"Utilisateur {user_id} debanni.")

    @commands.command(name="mute")
    @commands.has_permissions(moderate_members=True)
    @commands.bot_has_permissions(moderate_members=True)
    async def mute(
        self,
        ctx: commands.Context,
        member: discord.Member,
        minutes: int = 10,
        *,
        reason: str = "Non precise",
    ):
        until = discord.utils.utcnow() + datetime.timedelta(minutes=minutes)
        await member.timeout(until, reason=reason)
        await ctx.send(f"{member} mis en sourdine pour {minutes} min. Raison : {reason}")

    @commands.command(name="unmute")
    @commands.has_permissions(moderate_members=True)
    @commands.bot_has_permissions(moderate_members=True)
    async def unmute(self, ctx: commands.Context, member: discord.Member):
        await member.timeout(None)
        await ctx.send(f"{member} n'est plus en sourdine.")

    @commands.command(name="clear")
    @commands.has_permissions(manage_messages=True)
    @commands.bot_has_permissions(manage_messages=True)
    async def clear(self, ctx: commands.Context, amount: int = 10):
        deleted = await ctx.channel.purge(limit=amount + 1)
        await ctx.send(f"{len(deleted) - 1} messages supprimes.", delete_after=5)


async def setup(bot: commands.Bot):
    await bot.add_cog(Moderation(bot))
