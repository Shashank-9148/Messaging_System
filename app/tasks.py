import os
import logging
from datetime import datetime
import smtplib
from email.mime.text import MIMEText
from .celery_worker import celery

# === Force absolute path to log file ===
LOG_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), 'app.log'))

# === Remove all handlers and reconfigure logging ===
for handler in logging.root.handlers[:]:
    logging.root.removeHandler(handler)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    filename=LOG_PATH,
    filemode='a',
)

# === Log test message on startup ===
logging.info("[STARTUP] Celery worker logging is initialized.")
logging.info("message has been sent")



#  Configure logging ONCE, at module level
if not logging.getLogger().hasHandlers():
    logging.basicConfig(
        filename=LOG_PATH,
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        filemode='a'  # Append to the file
    )

@celery.task
def send_email_task(recipient_email):
    sender = os.getenv("SMTP_SENDER")
    password = os.getenv("SMTP_PASSWORD")
    smtp_server = os.getenv("SMTP_SERVER", "smtp.gmail.com")
    smtp_port = int(os.getenv("SMTP_PORT", 587))

    msg = MIMEText("This is a test email sent via Celery.")
    msg["Subject"] = "Test Email"
    msg["From"] = sender
    msg["To"] = recipient_email

    with smtplib.SMTP(smtp_server, smtp_port) as server:
        server.starttls()
        server.login(sender, password)
        server.sendmail(sender, [recipient_email], msg.as_string())

@celery.task
def log_time_task():
    logging.info(f"Time logged: {datetime.now()}")
