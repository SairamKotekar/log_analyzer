import smtplib
from email.message import EmailMessage

def send_alert(error_count):

    email = EmailMessage()

    email["Subject"] = "CRITICAL SERVER ALERT"
    email["From"] = "abc@mail.com"
    email["To"] = "abc@mail.com"

    email.set_content(
        f"""
CRITICAL SERVER ALERT

Internal Server Errors Detected: {error_count}

Immediate investigation required.
"""
    )

    with smtplib.SMTP("smtp.gmail.com", 587) as smtp:
        smtp.starttls()

        smtp.login(
            "abc@mail.com",
            "vacfefqyhqwcbota"
        )

        smtp.send_message(email)

    print("Alert email sent successfully!")
if __name__ == "__main__":
    send_alert(15)
