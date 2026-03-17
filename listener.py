import asyncio
import os
import requests
from telethon import TelegramClient, events
from telethon.sessions import StringSession

api_id = os.environ["API_ID"]
api_hash = os.environ["API_HASH"]
session_string = os.environ["SESSION_STRING"]
N8N_WEBHOOK = os.environ["N8N_WEBHOOK"]

async def main():
    client = TelegramClient(StringSession(session_string), api_id, api_hash)

    @client.on(events.NewMessage(incoming=True))
    async def handler(event):
        sender = await event.get_sender()
        chat = await event.get_chat()
        payload = {
            "username": sender.username,
            "name": sender.first_name,
            "chat_id": event.chat_id,
            "chat_name": getattr(chat, "title", None),
            "message": event.message.text
        }
        try:
            requests.post(N8N_WEBHOOK, json=payload, timeout=5)
            print("Message sent to n8n:", payload)
        except Exception as e:
            print("Webhook failed:", e)

    await client.start()
    print("Telegram listener started...")
    await client.run_until_disconnected()

if __name__ == "__main__":
    asyncio.run(main())
