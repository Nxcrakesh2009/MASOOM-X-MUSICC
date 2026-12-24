# ═══════════════════════════════════════════════════════════
#        🎵 ᴍᴀꜱᴏᴏᴍ x ᴍᴜꜱɪᴄ 🎵
#   Dᴇᴠʟᴏᴘᴇʀ : @NXCRAKESH | Telegram
# ═══════════════════════════════════════════════════════════

import time

import psutil

from RUHIMUSIC.misc import _boot_
from RUHIMUSIC.utils.formatters import get_readable_time


async def bot_sys_stats():
    bot_uptime = int(time.time() - _boot_)
    UP = f"{get_readable_time(bot_uptime)}"
    CPU = f"{psutil.cpu_percent(interval=0.5)}%"
    RAM = f"{psutil.virtual_memory().percent}%"
    DISK = f"{psutil.disk_usage('/').percent}%"
    return UP, CPU, RAM, DISK

# ═══════════════════════════════════════════════════════════
#         🎵 ᴍᴀꜱᴏᴏᴍ x ᴍᴜꜱɪᴄ 🎵
# ═══════════════════════════════════════════════════════════
