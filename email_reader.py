import imaplib
import email
from email.header import decode_header
from config import EMAIL_ADDRESS, EMAIL_PASSWORD


def read_latest_email():
    imap = imaplib.IMAP4_SSL("imap.gmail.com")
    imap.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
    imap.select("inbox")

    status, messages = imap.search(None, "UNSEEN")
    email_ids = messages[0].split()

    if not email_ids:
        return None

    latest_email_id = email_ids[-1]
    res, msg = imap.fetch(latest_email_id, "(RFC822)")

    for response in msg:
        if isinstance(response, tuple):
            message = email.message_from_bytes(response[1])
            subject, _ = decode_header(message["Subject"])[0]
            if isinstance(subject, bytes):
                subject = subject.decode()

            sender = message.get("From")
            body = ""

            if message.is_multipart():
                for part in message.walk():
                    if part.get_content_type() == "text/plain":
                        body = part.get_payload(decode=True).decode()
                        break
            else:
                body = message.get_payload(decode=True).decode()

            return {"from": sender, "subject": subject, "body": body}

        imap.logout()

