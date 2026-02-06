import smtplib
from email.message import EmailMessage
from pathlib import Path

def send_email(
    subject: str,
    body: str,
    attachment_path: Path,
    email_user: str,
    email_pass: str,
    email_host: str,
    email_port: int,
    email_to: list[str]
):
    msg = EmailMessage()
    msg["From"] = email_user
    msg["To"] = ", ".join(email_to)
    msg["Subject"] = subject
    msg.set_content(body)

    with open(attachment_path, "rb") as f:
        file_data = f.read()
        file_name = attachment_path.name

    msg.add_attachment(
        file_data,
        maintype="application",
        subtype="octet-stream",
        filename=file_name
    )

    with smtplib.SMTP_SSL(email_host, email_port) as server:
        server.login(email_user, email_pass)
        server.send_message(msg)
