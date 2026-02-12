
from telethon import TelegramClient, events

# ===== ТВОИ ДАННЫЕ =====
api_id = 21226552
api_hash = "084c0380f94dcc82d9b83223ba2925a3"
# =======================

client = TelegramClient("mysession", api_id, api_hash)

print("Юзер-бот запускается...")

# Ответ на сообщение "ping"
@client.on(events.NewMessage(pattern="ping"))
async def handler(event):
    await event.reply("pong 🏓")

async def main():
    await client.send_message("me", "Юзер-бот успешно запущен ✅")
    await client.run_until_disconnected()

with client:
    client.loop.run_until_complete(main())
