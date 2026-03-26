from telegram import Bot
from django.conf import settings
from .models import Schedule
from datetime import date

def send_today_schedule(chat_id):
    bot = Bot(token=settings.TELEGRAM_BOT_TOKEN)

    schedules = Schedule.objects.filter(date=date.today())

    text = "📅 Jadval:\n"
    for s in schedules:
        text += f"{s.start_time} {s.course}\n"

    bot.send_message(chat_id=chat_id, text=text)