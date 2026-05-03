"""
Bot_Fucker — Console UI
A NoX Development Tool
Logging, progress bars, menus, boxes — all terminal rendering lives here.
"""

import os
from datetime import datetime
from ui.colors import R, G, Y, C, M, W, D, B, RS
from config import PROGRESS_BAR_WIDTH



def cls():
    """Clear the terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')


def timestamp():
    """Current time formatted for log output."""
    return f"{D}{datetime.now().strftime('%H:%M:%S')}{RS}"



LINE = f"  {D}{'━' * 56}{RS}"
THIN = f"  {D}{'─' * 56}{RS}"


def _log(icon, color, msg):
    print(f"  {D}[{RS}{timestamp()}{D}]{RS} {color}{icon}{RS} {msg}")


def info(msg):
    """Informational log (cyan dot)."""
    _log("•", C, msg)


def ok(msg):
    """Success log (green check)."""
    _log("✓", G, msg)


def warn(msg):
    """Warning log (yellow triangle)."""
    _log("⚠", Y, msg)


def err(msg):
    """Error log (red X)."""
    _log("✗", R, msg)


def action(msg):
    """Action log (magenta arrow)."""
    _log("►", M, msg)


def progress(current, total, width=PROGRESS_BAR_WIDTH):
    """Render a colored progress bar with percentage."""
    filled = int(width * current / total) if total else 0
    bar = f"{G}{'█' * filled}{D}{'░' * (width - filled)}{RS}"
    pct = (current / total * 100) if total else 0
    return f"  {D}[{RS}{bar}{D}]{RS} {W}{pct:.0f}%{RS} {D}({current}/{total}){RS}"


def header_box(title):
    """Print a centered header box."""
    pad = (52 - len(title)) // 2
    rem = 54 - pad - len(title)
    print(f"\n  {M}╔{'═' * 54}╗{RS}")
    print(f"  {M}║{' ' * pad}{B}{W}{title}{RS}{M}{' ' * rem}║{RS}")
    print(f"  {M}╚{'═' * 54}╝{RS}\n")


def bot_info_card(user, guild_count):
    """Display the connected bot information card."""
    print(LINE)
    print(f"  {W}{B}  Bot:{RS}       {C}{user.name}#{user.discriminator}{RS}")
    print(f"  {W}{B}  ID:{RS}        {D}{user.id}{RS}")
    print(f"  {W}{B}  Servers:{RS}   {Y}{B}{guild_count}{RS}")
    print(f"  {W}{B}  Status:{RS}    {G}● Connected{RS}")
    print(f"  {W}{B}  Powered:{RS}   {M}NoX Development{RS}")
    print(LINE)


def main_menu():
    """Render the interactive option menu."""
    import re
    def _vis_len(s):
        """Length of string without ANSI escape codes."""
        return len(re.sub(r'\x1b\[[0-9;]*m', '', s))

    def _row(content=""):
        """Build a box row with perfectly aligned borders."""
        vis = _vis_len(content)
        pad = 54 - vis
        return f"  {M}║{RS}{content}{' ' * pad}{M}║{RS}"

    w = 54
    top    = f"  {M}╔{'═' * w}╗{RS}"
    sep    = f"  {M}╠{'═' * w}╣{RS}"
    bottom = f"  {M}╚{'═' * w}╝{RS}"

    print(f"""
{top}
{_row(f"  {D}NoX Development // BotFucker v1.0{RS}")}
{sep}
{_row()}
{_row(f"   {W}{B}[1]{RS} {R}► Leave All Servers{RS}")}
{_row(f"       {D}Instantly leaves every server{RS}")}
{_row()}
{_row(f"   {W}{B}[2]{RS} {R}► Prune + Leave All{RS}")}
{_row(f"       {D}1-day prune in all servers, then leave{RS}")}
{_row()}
{_row(f"   {W}{B}[3]{RS} {C}► Server List{RS}")}
{_row(f"       {D}View all servers the bot is in{RS}")}
{_row()}
{_row(f"   {W}{B}[4]{RS} {Y}► Exit{RS}")}
{_row()}
{bottom}
""")


def result_prune(stats):
    """Print prune result box."""
    print(f"  {W}{B}  ╭─ Prune Results ─────────────────────────╮{RS}")
    print(f"  {W}  │  Servers Pruned:    {G}{B}{stats['pruned']:<6}{RS}              {W}│{RS}")
    print(f"  {W}  │  Prune Failed:      {R}{B}{stats['prune_fail']:<6}{RS}              {W}│{RS}")
    print(f"  {W}  │  Members Removed:   {R}{B}{stats['members_pruned']:<6}{RS}              {W}│{RS}")
    print(f"  {W}{B}  ╰──────────────────────────────────────────╯{RS}")
    print()


def result_leave(stats):
    """Print leave result box."""
    print(f"  {W}{B}  ╭─ Leave Results ─────────────────────────╮{RS}")
    print(f"  {W}  │  Servers Left:      {G}{B}{stats['left']:<6}{RS}              {W}│{RS}")
    print(f"  {W}  │  Leave Failed:      {R}{B}{stats['leave_fail']:<6}{RS}              {W}│{RS}")
    print(f"  {W}{B}  ╰──────────────────────────────────────────╯{RS}")


def result_time(elapsed):
    """Print elapsed time."""
    print(f"\n  {D}  Completed in {W}{elapsed:.2f}s{RS}")
    print(THIN)


def server_list(guilds):
    """Display a formatted server list."""
    header_box("SERVER LIST")
    if not guilds:
        warn("No servers found.")
        return

    print(f"  {D}  {'#':<4} {'Server Name':<30} {'Members':<10} {'ID'}{RS}")
    print(f"  {D}  {'─'*4} {'─'*30} {'─'*10} {'─'*20}{RS}")

    for i, g in enumerate(guilds, 1):
        mc = g.member_count or "?"
        name = g.name[:28] + ".." if len(g.name) > 30 else g.name
        print(f"  {W}  {i:<4}{RS} {C}{name:<30}{RS} {Y}{mc:<10}{RS} {D}{g.id}{RS}")

    print(f"\n  {D}  Total: {W}{B}{len(guilds)}{RS} {D}servers{RS}")
    print(THIN)
