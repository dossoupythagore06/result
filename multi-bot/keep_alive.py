import os

from aiohttp import web


async def _health(request: web.Request) -> web.Response:
    return web.Response(text="Bot en ligne")


async def start_keep_alive():
    """Petit serveur HTTP pour satisfaire le port impose par Render (plan gratuit)."""
    app = web.Application()
    app.router.add_get("/", _health)
    runner = web.AppRunner(app)
    await runner.setup()
    port = int(os.environ.get("PORT", "10000"))
    site = web.TCPSite(runner, "0.0.0.0", port)
    await site.start()
    return runner
