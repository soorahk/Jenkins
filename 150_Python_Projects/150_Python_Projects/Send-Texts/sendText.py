from twilio.rest import Client


def send_sms(to_phone_number, from_phone_number, message_body):
    """Send an SMS using Twilio API."""
    # Twilio Account SID and Auth Token
    account_sid = "YOUR_ACCOUNT_SID"
    auth_token = "YOUR_AUTH_TOKEN"

    # Initialize the Twilio client
    client = Client(account_sid, auth_token)

    # Send the SMS
    message = client.messages.create(
        to=to_phone_number,
        from_=from_phone_number,
        body=message_body
    )

    # Print the message SID for confirmation
    print("Message SID:", message.sid)


if __name__ == "__main__":
    # Replace with actual phone numbers and message body
    recipient_number = "RECIPIENT_PHONE_NUMBER"
    twilio_number = "TWILIO_PHONE_NUMBER"
    sms_body = "Hello from Python!"

    send_sms(recipient_number, twilio_number, sms_body)
