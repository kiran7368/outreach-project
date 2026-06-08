import csv
import smtplib
from email.mime.text import MIMEText

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
EMAIL = "kiranbabukaligithi7148@gmail.com"
PASSWORD = "fbbd honq pysv hsus"

def send_email(to_email, name):
    subject = "Quick Connect"
    body = f"Hi {name},\n\nI wanted to connect with you.\n\nThanks,\nKiran"

    msg = MIMEText(body)
    msg['Subject'] = subject
    msg['From'] = EMAIL
    msg['To'] = to_email

    try:
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(EMAIL, PASSWORD)
        server.sendmail(EMAIL, to_email, msg.as_string())
        server.quit()
        print(f"Email sent to {name}")
    except Exception as e:
        print(f"Error: {e}")

def main():
    with open("leads.csv", newline='') as file:
        reader = csv.DictReader(file)
        for row in reader:
            send_email(row['email'], row['name'])

if __name__ == "__main__":
    main()