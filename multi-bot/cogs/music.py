import asyncio
import functools

import discord
from discord.ext import commands
import yt_dlp

YTDL_OPTS = {
    "format": "bestaudio/best",
    "noplaylist": True,
    "quiet": True,
    "default_search": "ytsearch",
    "source_address": "0.0.0.0",
}

FFMPEG_OPTS = {
    "before_options": "-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5",
    "options": "-vn",
}

ytdl = yt_dlp.YoutubeDL(YTDL_OPTS)


class GuildMusicState:
    def __init__(self):
        self.queue: list[dict] = []
        self.voice_client: discord.VoiceClient | None = None


class Music(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot
        self.states: dict[int, GuildMusicState] = {}

    def get_state(self, guild_id: int) -> GuildMusicState:
        return self.states.setdefault(guild_id, GuildMusicState())

    async def _extract(self, query: str) -> dict:
        loop = asyncio.get_running_loop()
        partial = functools.partial(ytdl.extract_info, query, download=False)
        data = await loop.run_in_executor(None, partial)
        if "entries" in data:
            data = data["entries"][0]
        return data

    def _play_next(self, guild: discord.Guild):
        state = self.get_state(guild.id)
        if not state.queue or state.voice_client is None:
            return
        track = state.queue.pop(0)
        source = discord.FFmpegPCMAudio(track["url"], **FFMPEG_OPTS)
        state.voice_client.play(source, after=lambda err: self._play_next(guild))

    @commands.command(name="join")
    async def join(self, ctx: commands.Context):
        if ctx.author.voice is None or ctx.author.voice.channel is None:
            await ctx.send("Rejoins un salon vocal d'abord.")
            return
        channel = ctx.author.voice.channel
        state = self.get_state(ctx.guild.id)
        if state.voice_client is None:
            state.voice_client = await channel.connect()
        else:
            await state.voice_client.move_to(channel)
        await ctx.send(f"Connecte a {channel.name}.")

    @commands.command(name="leave")
    async def leave(self, ctx: commands.Context):
        state = self.get_state(ctx.guild.id)
        if state.voice_client is not None:
            await state.voice_client.disconnect()
            state.voice_client = None
            state.queue.clear()
            await ctx.send("Deconnecte du salon vocal.")

    @commands.command(name="play")
    async def play(self, ctx: commands.Context, *, query: str):
        if ctx.author.voice is None:
            await ctx.send("Rejoins un salon vocal d'abord.")
            return

        state = self.get_state(ctx.guild.id)
        if state.voice_client is None:
            state.voice_client = await ctx.author.voice.channel.connect()

        async with ctx.typing():
            data = await self._extract(query)
            track = {"url": data["url"], "title": data.get("title", query)}
            state.queue.append(track)
            await ctx.send(f"Ajoute a la file : **{track['title']}**")

        if not state.voice_client.is_playing() and not state.voice_client.is_paused():
            self._play_next(ctx.guild)

    @commands.command(name="pause")
    async def pause(self, ctx: commands.Context):
        state = self.get_state(ctx.guild.id)
        if state.voice_client and state.voice_client.is_playing():
            state.voice_client.pause()
            await ctx.send("Musique en pause.")

    @commands.command(name="resume")
    async def resume(self, ctx: commands.Context):
        state = self.get_state(ctx.guild.id)
        if state.voice_client and state.voice_client.is_paused():
            state.voice_client.resume()
            await ctx.send("Lecture reprise.")

    @commands.command(name="skip")
    async def skip(self, ctx: commands.Context):
        state = self.get_state(ctx.guild.id)
        if state.voice_client and (state.voice_client.is_playing() or state.voice_client.is_paused()):
            state.voice_client.stop()
            await ctx.send("Piste suivante.")

    @commands.command(name="stop")
    async def stop(self, ctx: commands.Context):
        state = self.get_state(ctx.guild.id)
        state.queue.clear()
        if state.voice_client:
            state.voice_client.stop()
        await ctx.send("Lecture arretee et file videe.")

    @commands.command(name="queue")
    async def queue_(self, ctx: commands.Context):
        state = self.get_state(ctx.guild.id)
        if not state.queue:
            await ctx.send("File d'attente vide.")
            return
        lines = [f"{i + 1}. {t['title']}" for i, t in enumerate(state.queue)]
        await ctx.send("\n".join(lines))


async def setup(bot: commands.Bot):
    await bot.add_cog(Music(bot))
