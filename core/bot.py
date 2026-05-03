"""
Bot_Fucker — Bot Client
A NoX Development Tool
Discord client with ready-event gating for the interactive menu.
"""

import discord
import asyncio

from config import INTENTS_GUILDS, INTENTS_MEMBERS


class BotFucker(discord.Client):
    """
    Thin Discord client that fires a ready event
    so the interactive loop can proceed.
    """

    def __init__(self):
        intents = discord.Intents.default()
        intents.guilds = INTENTS_GUILDS
        intents.members = INTENTS_MEMBERS
        super().__init__(intents=intents)

        self.ready_flag = asyncio.Event()

    async def on_ready(self):
        """Signal that the bot is connected and ready."""
        self.ready_flag.set()

    async def wait_until_ready_flag(self):
        """Block until on_ready fires."""
        await self.ready_flag.wait()
