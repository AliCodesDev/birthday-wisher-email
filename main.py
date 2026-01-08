##################### Hard Starting Project ######################

# 1. Update the birthdays.csv with your friends & family's details.
# HINT: Make sure one of the entries matches today's date for testing purposes.

# 2. Check if today matches a birthday in the birthdays.csv
# HINT 1: Only the month and day matter.
# HINT 2: You could create a dictionary from birthdays.csv that looks like this:
# birthdays_dict = {
#     (month, day): data_row
# }
# HINT 3: Then you could compare and see if today's month/day matches one of the keys in birthday_dict like this:
# if (today_month, today_day) in birthdays_dict:

# 3. If step 2 is true, pick a random letter from letter templates and replace the [NAME] with the person's actual name from birthdays.csv
# HINT: https://www.w3schools.com/python/ref_string_replace.asp

# 4. Send the letter generated in step 3 to that person's my_email address.
# HINT: Gmail(smtp.gmail.com), Yahoo(smtp.mail.yahoo.com), Hotmail(smtp.live.com), Outlook(smtp-mail.outlook.com)

import smtplib
import datetime as dt
import random
import os
import pandas as pd

my_email = "aliezzeddine10@gmail.com"
password = "lfeveasicqdypjfq"


now = dt.datetime.now()
year = now.year
month = now.month
day = now.day
print(day, month)


birthdays = pd.read_csv('birthdays.csv')

print(birthdays)

birthdays_dict = {(row.month, row.day): row for (index, row) in birthdays.iterrows()}

if (month, day) in birthdays_dict:
    name = (birthdays_dict[(month, day)]['name'])
    email = (birthdays_dict[(month, day)]['email'])
    print(name, email)
    directory = "letter_templates"
    files = os.listdir(directory)
    random_file = random.choice(files)
    file_path = os.path.join(directory, random_file)

    with open(file_path, 'r') as letter:
        content = letter.read()
        happy_letter = content.replace("[NAME]", name)

    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(user=my_email, password=password)
        connection.sendmail(
            from_addr=my_email,
            to_addrs=f"{email}",
            msg=f"Subject:Birthday Wish\n\n{happy_letter}"
        )


