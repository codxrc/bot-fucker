"""
Bot_Fucker — Interactive Menu Loop
Handles user input after the bot connects.
"""

import asyncio

from ui.colors import R, Y, W, M, B, RS
from ui.console import cls, bot_info_card, main_menu, info, warn, server_list
from ui.banner import BANNER
from core.actions import leave_all, prune_and_leave


async def confirm_prompt(message):
    """Async-safe confirmation prompt. Returns True if user types YES."""
    response = await asyncio.to_thread(
        input,
        f"\n  {R}{B}  ⚠ {message} Type {W}YES{R} ► {RS}"
    )
    return response.strip().upper() == "YES"


async def interactive_loop(client):
    """Main menu loop — runs after bot is connected."""
    await client.wait_until_ready_flag()

    cls()
    print(BANNER)
    bot_info_card(client.user, len(client.guilds))

    while True:
        main_menu()

        choice = await asyncio.to_thread(
            input, f"  {W}  Select option {M}►{RS} "
        )
        choice = choice.strip()

        if choice == "1":
            count = len(client.guilds)
            if count == 0:
                warn("Bot is not in any servers.")
                continue

            if await confirm_prompt(f"Leave ALL {Y}{count}{R} servers?"):
                await leave_all(client)
            else:
                warn("Aborted.")

        elif choice == "2":
            count = len(client.guilds)
            if count == 0:
                warn("Bot is not in any servers.")
                continue

            if await confirm_prompt(f"Prune 1-day + Leave ALL {Y}{count}{R} servers?"):
                await prune_and_leave(client)
            else:
                warn("Aborted.")

        elif choice == "3":
            server_list(list(client.guilds))

        elif choice == "4":
            info("Shutting down...")
            await client.close()
            break

        else:
            warn("Invalid option. Pick 1, 2, 3, or 4.")
