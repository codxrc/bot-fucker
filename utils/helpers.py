"""
Bot_Fucker — Helpers
A Nukers Territory Tool
"""

import discord


def guild_label(guild):
    """Consistent guild display string for logs."""
    from ui.colors import W, D, RS
    return f"{W}{guild.name}{RS} {D}({guild.id}){RS}"


def has_kick_perms(guild):
    """Check if the bot has kick_members permission in a guild."""
    me = guild.me
    if me is None:
        return False
    return me.guild_permissions.kick_members


def is_owner_guild(error):
    """Check if an HTTPException means the bot owns the guild."""
    return isinstance(error, discord.HTTPException) and error.code == 50055
