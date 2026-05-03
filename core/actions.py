"""
Bot_Fucker — Actions
A NoX Development Tool
Core operations: prune all, leave all, prune + leave.
"""

import time
import asyncio
import discord

from config import PRUNE_DAYS, PRUNE_REASON, DELAY_BETWEEN_PRUNE, DELAY_BETWEEN_LEAVE, DELAY_AFTER_PHASE
from ui.console import header_box, info, ok, warn, err, action, progress, result_prune, result_leave, result_time, THIN
from ui.colors import Y, R, B, RS
from utils.stats import Stats
from utils.helpers import guild_label, has_kick_perms


async def leave_all(client):
    """Leave every server the bot is in."""
    stats = Stats()
    guilds = list(client.guilds)
    total = len(guilds)

    header_box("LEAVING ALL SERVERS")

    if total == 0:
        warn("Bot is not in any servers.")
        return stats

    info(f"Target: {Y}{B}{total}{RS} servers")
    print(THIN)

    t = time.time()

    for i, guild in enumerate(guilds, 1):
        label = guild_label(guild)
        action(f"Leaving {label}")

        try:
            await guild.leave()
            stats.left += 1
            ok(f"Left {label}")

        except discord.HTTPException as e:
            if e.code == 50055:
                warn(f"Bot owns this server — skipped")
            else:
                err(f"HTTP {e.status}: {e.text[:50]}")
            stats.leave_fail += 1

        except Exception as e:
            err(f"Error: {str(e)[:50]}")
            stats.leave_fail += 1

        print(progress(i, total))
        await asyncio.sleep(DELAY_BETWEEN_LEAVE)

    elapsed = time.time() - t

    header_box("OPERATION COMPLETE")
    result_leave(stats.as_dict())
    result_time(elapsed)

    return stats


async def prune_all(client):
    """Prune 1-day inactive members from every server."""
    stats = Stats()
    guilds = list(client.guilds)
    total = len(guilds)

    header_box(f"PRUNING ALL SERVERS ({PRUNE_DAYS} DAY)")

    if total == 0:
        warn("Bot is not in any servers.")
        return stats

    info(f"Target: {Y}{B}{total}{RS} servers")
    print(THIN)

    for i, guild in enumerate(guilds, 1):
        label = guild_label(guild)
        action(f"Pruning {label}")

        try:
            if not has_kick_perms(guild):
                warn(f"No kick perms — skipped")
                stats.prune_fail += 1
                print(progress(i, total))
                await asyncio.sleep(DELAY_BETWEEN_PRUNE)
                continue

            count = await guild.prune_members(
                days=PRUNE_DAYS,
                reason=PRUNE_REASON
            )
            count = count or 0
            stats.pruned += 1
            stats.members_pruned += count
            ok(f"Pruned {R}{B}{count}{RS} members from {label}")

        except discord.Forbidden:
            warn(f"Forbidden — skipped")
            stats.prune_fail += 1

        except discord.HTTPException as e:
            err(f"HTTP {e.status}: {e.text[:50]}")
            stats.prune_fail += 1

        except Exception as e:
            err(f"Error: {str(e)[:50]}")
            stats.prune_fail += 1

        print(progress(i, total))
        await asyncio.sleep(DELAY_BETWEEN_PRUNE)

    return stats


async def prune_and_leave(client):
    """Phase 1: Prune all servers. Phase 2: Leave all servers."""
    t = time.time()

    prune_stats = await prune_all(client)

    info(f"Phase 1 complete. Waiting {DELAY_AFTER_PHASE}s before leaving...")
    await asyncio.sleep(DELAY_AFTER_PHASE)

    guilds = list(client.guilds)
    total = len(guilds)
    leave_stats = Stats()

    header_box("PHASE 2  ─  LEAVING ALL SERVERS")
    info(f"Target: {Y}{B}{total}{RS} servers remaining")
    print(THIN)

    for i, guild in enumerate(guilds, 1):
        label = guild_label(guild)
        action(f"Leaving {label}")

        try:
            await guild.leave()
            leave_stats.left += 1
            ok(f"Left {label}")

        except discord.HTTPException as e:
            if e.code == 50055:
                warn(f"Bot owns this server — skipped")
            else:
                err(f"HTTP {e.status}: {e.text[:50]}")
            leave_stats.leave_fail += 1

        except Exception as e:
            err(f"Error: {str(e)[:50]}")
            leave_stats.leave_fail += 1

        print(progress(i, total))
        await asyncio.sleep(DELAY_BETWEEN_LEAVE)

    elapsed = time.time() - t

    header_box("OPERATION COMPLETE")
    result_prune(prune_stats.as_dict())
    result_leave(leave_stats.as_dict())
    result_time(elapsed)

    return prune_stats, leave_stats
