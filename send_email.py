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

# UNQUOTE THIS ON CHRISTMAS EVE OR WHEN EVERYTHING IS READY
#Christmas SafeGuard - Won't run until Christmas Day
# if days_passed < 0 and os.environ.get("GITHUB_EVENT_NAME") == "schedule" :
#    print("Christmas hasn't arrived. Skipping sceduled email.")
#    raise SystemExit(0)

word_index = max(0, days_passed) % len(words)

current_word = words[word_index]


sender_email = os.environ.get("GMAIL_ADDRESS")
#Change recipient to kalenes E-mail in GITHUB Secrets
recipient_email = os.environ.get("RECIPIENT_EMAIL")
gmail_password = os.environ.get("GMAIL_APP_PASSWORD")
message = EmailMessage()
message["Subject"] = "Your Latin Word of the Day Is Ready!"
message["From"] = f"DugwayTech <{sender_email}>"
message["To"] = recipient_email
message["Bcc"] = os.environ.get("MONITOR_EMAIL")
body = """Good Morning Hunny!

Your Latin word of the day is waiting for you.

Visit Latin Word Daily to discover today's word, pronunciation, meaning,
and example sentence.

https://dugwaytech.github.io/latin-word-daily/

Have a wonderful day!

Love you sweethaht!
"""

message.set_content(body)
html_body = """
<html>
  <body style="margin: 0; padding: 24px; background-color: rgb(232, 215, 184); font-family: Georgia, serif; color: rgb(44, 41, 38);">

    <div style="max-width: 500px; margin: 0 auto; padding: 32px; background-color: rgb(250, 245, 232); border: 1px solid rgb(112, 38, 50);">

      <h1 style="text-align: center; color: rgb(112, 38, 50); font-size: 28px; margin: 0 0 24px;">
        Latin Word Daily
      </h1>

      <p style="font-size: 16px; line-height: 1.6;">
        Good morning hunny!
      </p>

      <p style="font-size: 16px; line-height: 1.6;">
        Your Latin word of the day is waiting for you.
      </p>

      <p style="font-size: 16px; line-height: 1.6;">
        Visit Latin Word Daily to discover today's word, pronunciation,
        meaning, and example sentence.
      </p>

      <p style="text-align: center; margin: 32px 0;">
        <a href="https://dugwaytech.github.io/latin-word-daily/"
           style="display: inline-block; padding: 14px 24px; background-color: rgb(112, 38, 50); color: rgb(250, 245, 232); text-decoration: none; font-size: 16px; font-weight: bold; border-radius: 4px;">
          Visit Latin Word Daily
        </a>
      </p>

      <p style="font-size: 16px; line-height: 1.6;">
        Have a wonderful day!
      </p>

      <p style="font-size: 16px; line-height: 1.6; margin-bottom: 0;">
        Love you sweethaht!
      </p>

    </div>

  </body>
</html>
"""
message.add_alternative(html_body, subtype="html")

with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
    server.login(sender_email, gmail_password)
    server.send_message(message)