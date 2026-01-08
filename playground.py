import smtplib
import datetime as dt
from random import choice


now = dt.datetime.now()
year = now.year
month = now.month
day = now.day
day_of_week = now.weekday()

print(day_of_week)

with open('quotes.txt', 'r') as file:
    quotes = file.read().splitlines()
    print(quotes)


my_email = "aliezzeddine10@gmail.com"
password = "lfeveasicqdypjfq"

if day_of_week == 4:
    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(user=my_email, password=password)
        connection.sendmail(
            from_addr=my_email,
            to_addrs="misterobot619@gmail.com",
            msg=f"Subject:Monday Motivation Quote\n\n{choice(quotes)}"
        )
