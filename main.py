from email_reader import read_latest_email
from responder_logic import generate_reply
from email_sender import send_email


def main():
    email_data = read_latest_email()
    if not email_data:
        print("📭 No new unread emails.")
        return

    print(f"📨 New email from: {email_data['from']}")
    print(f"📝 Subject: {email_data['subject']}")
    print(f"📃 Body:\n{email_data['body']}")

    reply = generate_reply(email_data["body"])
    send_email(email_data["from"], email_data["subject"], reply)
    print("✅ Smart reply sent!")


if __name__ == "__main__":
    main()

