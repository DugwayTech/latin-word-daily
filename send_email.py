import json
import os
import smtplib
from datetime import datetime, date
from email.message import EmailMessage
from zoneinfo import ZoneInfo
with open("words.json", "r", encoding="utf-8") as file:
    words = json.load(file)

today = datetime.now(ZoneInfo("America/Denver")).date()

start_date = date(2026, 12, 25)

days_passed = (today - start_date).days

word_index = max(0, days_passed) % len(words)

current_word = words[word_index]


sender_email = os.environ.get("GMAIL_ADDRESS")
recipient_email = os.environ.get("RECIPIENT_EMAIL")
gmail_password = os.environ.get("GMAIL_APP_PASSWORD")
message = EmailMessage()
message["subject"] = "Your Latin Word of the Day Is Ready!"
message["From"] = sender_email
message["To"] = recipient_email
body = """Good Morning Hunny!

Your Latin word of the day is waiting for you.

Visit Latin Word Daily to discover today's word, pronunciation, meaning,
and example sentence.

https://dugwaytech.github.io/latin-word-daily/

Have a wonderful day!

Love you sweethaht!
"""

message.set_content(body)

with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
    server.login(sender_email, gmail_password)
    server.send_message(message)

print(message.get_content())

print(message["Subject"])

print(current_word)