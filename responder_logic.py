def generate_reply(body):
    body = body.lower()
    if "meeting" in body:
        return "Thank you for your email. I'm available for a meeting. Please share your availability."
    elif "thank" in body:
        return "You're most welcome! Let me know if you need anything else."
    elif "help" in body:
        return "Happy to help. Could you please provide more details?"
    else:
        return "Thank you for your message. I'll get back to you as soon as possible."