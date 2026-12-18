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
message["subject"] = f"Latin Word Daily: {current_word['word']}"
message["From"] = sender_email
message["To"] = recipient_email
body = f"""
Word: {current_word['word']}
Pronunciation: {current_word['pronounce']}
Meaning: {current_word['meaning']}
Example: {current_word['example']}
English Translation: {current_word['translation']}
"""

message.set_content(body)

with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
    server.login(sender_email, gmail_password)
    server.send_message(message)

print(message.get_content())

print(message["Subject"])

print(current_word)