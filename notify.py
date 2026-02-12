# notify.py

import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import logging
from dotenv import load_dotenv
load_dotenv()

def send_email(subject: str, body: str):
    """
    Send email using SMTP credentials from environment variables.
    Required env vars:
    SMTP_SERVER, SMTP_PORT, SMTP_USER, SMTP_PASS, ALERT_EMAIL
    """

    try:
        smtp_server = os.getenv("SMTP_SERVER")
        smtp_port = int(os.getenv("SMTP_PORT", "587"))
        smtp_user = os.getenv("SMTP_USER")
        smtp_pass = os.getenv("SMTP_PASS")
        alert_email = os.getenv("ALERT_EMAIL")

        if not all([smtp_server, smtp_user, smtp_pass, alert_email]):
            logging.error("SMTP environment variables not fully set")
            return

        msg = MIMEMultipart()
        msg["From"] = smtp_user
        msg["To"] = alert_email
        msg["Subject"] = subject

        msg.attach(MIMEText(body, "plain"))

        with smtplib.SMTP(smtp_server, smtp_port) as server:
            server.starttls()
            server.login(smtp_user, smtp_pass)
            server.send_message(msg)

        logging.info("Alert email sent successfully")

    except Exception:
        logging.exception("Failed to send alert email")

