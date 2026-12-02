"""A stand-in for a real AI model.

It lets us build and test the rest of the app first. Real models sometimes add
capitals, spaces and full stops to their answers, so this one does too.
"""


def fake_model(context):
    email = context.split("Email:")[-1].lower()
    if "cancel" in email:
        return "Cancellation!"
    if "charged" in email or "refund" in email:
        return "Billing."
    if "password" in email or "log in" in email:
        return " account\n"
    if "error" in email or "crash" in email:
        return "Technical"
    return "I'm not sure."
