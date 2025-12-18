from telegram import Bot
import asyncio
import os

class TelegramNotifier:
    def __init__(self, bot_token, chat_id):
        if not all([bot_token, chat_id]):
            raise ValueError("Telegram bot token and chat ID must be provided for TelegramNotifier.")
        self.bot = Bot(token=bot_token)
        self.chat_id = chat_id

    async def send_alert(self, message):
        try:
            await self.bot.send_message(chat_id=self.chat_id, text=message)
            print("Telegram message sent successfully.")
            return True
        except Exception as e:
            print(f"Error sending Telegram message: {e}")
            return False

    def send_alert_sync(self, message):
        # Helper to run async send_alert in a synchronous context
        loop = asyncio.get_event_loop()
        if loop.is_running():
            # If a loop is already running, create a new task
            return loop.create_task(self.send_alert(message))
        else:
            # If no loop is running, run the coroutine until it completes
            return loop.run_until_complete(self.send_alert(message))
