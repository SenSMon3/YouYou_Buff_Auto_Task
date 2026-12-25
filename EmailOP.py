"""Mail notifications for the local task."""
from email.message import EmailMessage
import smtplib
import ssl

from youyou_config import Mail


def send_mail(settings: Mail, subject: str, body: str) -> None:
    message = EmailMessage()
    message["From"] = settings.user
    message["To"] = settings.recipient
    message["Subject"] = subject
    message.set_content(body)
    with smtplib.SMTP_SSL(
        settings.host, settings.port, timeout=15, context=ssl.create_default_context()
    ) as server:
        server.login(settings.user, settings.password)
        server.send_message(message)
