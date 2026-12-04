"""
╔══════════════════════════════════════════════════╗
║              B O T _ F U C K E R                 ║
║     Automatic Server Pruner & Leaver Tool        ║
║            v1.0 — Nukers Territory by Rc         ║
╚══════════════════════════════════════════════════╝

Usage:
    python main.py

Flow:
    1. Enter bot token
    2. Bot connects → shows info
    3. Interactive menu:
       [1] Leave All        — leaves every server
       [2] Prune + Leave    — 1-day prune → then leave all
       [3] Server List      — view all servers
       [4] Exit
"""

import sys
import asyncio
import os

os.system("")
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

from colorama import init
init(autoreset=True)

from ui.colors import R, C, M, RS
from ui.console import cls, info, err, LINE
from ui.banner import BANNER, TAGLINE, SUBTITLE, NOX_FOOTER
from core.bot import BotFucker
from core.menu import interactive_loop


async def run(token: str):
    """Start the bot and run the interactive menu concurrently."""
    client = BotFucker()

    async with client:
        bot_task = asyncio.create_task(client.start(token, reconnect=False))
        menu_task = asyncio.create_task(interactive_loop(client))

        done, pending = await asyncio.wait(
            [bot_task, menu_task],
            return_when=asyncio.FIRST_COMPLETED
        )

        for task in pending:
            task.cancel()
            try:
                await task
            except (asyncio.CancelledError, Exception):
                pass


def main():
    cls()
    print(BANNER)
    print(LINE)
    print(TAGLINE)
    print(SUBTITLE)
    print(LINE)

    print(f"\n  {C}  ┌─ Enter Bot Token ──────────────────────────┐{RS}")
    token = input(f"  {C}  │{RS}  Token {M}►{RS} ").strip()
    print(f"  {C}  └─────────────────────────────────────────────┘{RS}\n")

    if not token:
        err("No token provided. Exiting.")
        sys.exit(1)

    info("Connecting to Discord...")

    try:
        asyncio.run(run(token))
    except Exception as e:
        if "LoginFailure" in type(e).__name__ or "Improper token" in str(e):
            err(f"{R}Invalid token! Check and try again.{RS}")
        else:
            err(f"Fatal: {e}")
        sys.exit(1)
    finally:
        print(NOX_FOOTER)


if __name__ == "__main__":
    main()
