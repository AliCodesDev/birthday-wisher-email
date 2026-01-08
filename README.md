# Birthday Wisher

Automated birthday email sender that reminds you and sends personalized greeting letters to friends and family on their special days.

## Features

- **Automatic Birthday Detection**: Checks daily for birthdays matching today's date
- **Personalized Letters**: Randomly selects from template letters and inserts recipient names
- **Email Automation**: Sends letters via email to birthday celebrants
- **CSV Data Management**: Store birthdays in a simple CSV file format
- **Easy Setup**: Just add your contacts' information to `birthdays.csv`

## How to Use

1. **Update birthdays.csv**: Add your friends and family with their birthdays:

   ```
   name,email,year,month,day
   Alice,alice@email.com,1990,12,25
   Bob,bob@email.com,1985,06,15
   ```

2. **Run the script**: `python main.py`

3. The script will automatically check if today matches any birthday and send a personalized letter

## File Structure

```
day32_Birthday_Wisher/
├── main.py              # Main script
├── birthdays.csv        # Contacts and birthdays (add your data here)
├── quotes.txt           # Optional quote collection
└── letter_templates/
    ├── letter_1.txt     # Letter template 1
    ├── letter_2.txt     # Letter template 2
    └── letter_3.txt     # Letter template 3
```

## Requirements

- Python 3.x
- pandas
- smtplib (built-in)

## Setup

1. Update `birthdays.csv` with your contacts
2. Ensure letter templates contain `[NAME]` placeholder to be replaced with actual names
3. Configure SMTP settings in `main.py` for your email provider
4. Run daily (via cron job or scheduled task) for automatic birthday reminders

## Email Providers

Common SMTP servers:

- Gmail: smtp.gmail.com
- Yahoo: smtp.mail.yahoo.com
- Outlook: smtp-mail.outlook.com
- Hotmail: smtp.live.com

## Notes

- Keep your email credentials secure - consider using environment variables
- Create at least 3 different letter templates for variety
- Test with your own email first before sending to others

Happy birthday wishes! 🎂🎉
