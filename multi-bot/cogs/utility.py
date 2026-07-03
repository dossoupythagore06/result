import discord
from discord.ext import commands

NUMBER_EMOJIS = [f"{digit}️⃣" for digit in "123456789"]


class Utility(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.command(name="ping")
    async def ping(self, ctx: commands.Context):
        await ctx.send(f"Pong ! {round(self.bot.latency * 1000)} ms")

    @commands.command(name="info")
    async def info(self, ctx: commands.Context):
        embed = discord.Embed(title="A propos du bot", color=discord.Color.blurple())
        embed.add_field(name="Serveurs", value=str(len(self.bot.guilds)))
        embed.add_field(name="Latence", value=f"{round(self.bot.latency * 1000)} ms")
        await ctx.send(embed=embed)

    @commands.command(name="serverinfo")
    @commands.guild_only()
    async def serverinfo(self, ctx: commands.Context):
        guild = ctx.guild
        embed = discord.Embed(title=guild.name, color=discord.Color.green())
        embed.add_field(name="Membres", value=str(guild.member_count))
        embed.add_field(name="Cree le", value=guild.created_at.strftime("%d/%m/%Y"))
        await ctx.send(embed=embed)

    @commands.command(name="userinfo")
    @commands.guild_only()
    async def userinfo(self, ctx: commands.Context, member: discord.Member = None):
        member = member or ctx.author
        embed = discord.Embed(title=str(member), color=discord.Color.orange())
        joined = member.joined_at.strftime("%d/%m/%Y") if member.joined_at else "?"
        embed.add_field(name="A rejoint le", value=joined)
        embed.add_field(name="Compte cree le", value=member.created_at.strftime("%d/%m/%Y"))
        await ctx.send(embed=embed)

    @commands.command(name="poll")
    @commands.guild_only()
    async def poll(self, ctx: commands.Context, question: str, *options: str):
        if len(options) < 2:
            await ctx.send("Donne au moins 2 options.")
            return
        if len(options) > len(NUMBER_EMOJIS):
            await ctx.send(f"{len(NUMBER_EMOJIS)} options maximum.")
            return

        description = "\n".join(f"{NUMBER_EMOJIS[i]} {opt}" for i, opt in enumerate(options))
        embed = discord.Embed(title=question, description=description, color=discord.Color.blue())
        poll_message = await ctx.send(embed=embed)
        for i in range(len(options)):
            await poll_message.add_reaction(NUMBER_EMOJIS[i])


async def setup(bot: commands.Bot):
    await bot.add_cog(Utility(bot))
