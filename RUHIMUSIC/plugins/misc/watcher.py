# ═══════════════════════════════════════════════════════════
#        🎵 ᴍᴀꜱᴏᴏᴍ x ᴍᴜꜱɪᴄ 🎵
#   Dᴇᴠʟᴏᴘᴇʀ : @NXCRAKESH | Telegram
# ═══════════════════════════════════════════════════════════

from pyrogram import filters
from pyrogram.types import Message

from RUHIMUSIC import app
from RUHIMUSIC.core.call import RUHI

welcome = 20
close = 30


@app.on_message(filters.video_chat_started, group=welcome)
@app.on_message(filters.video_chat_ended, group=close)
async def welcome(_, message: Message):
    await RUHI.force_stop_stream(message.chat.id)

# ═══════════════════════════════════════════════════════════
#         🎵 ᴍᴀꜱᴏᴏᴍ x ᴍᴜꜱɪᴄ 🎵
# ═══════════════════════════════════════════════════════════
