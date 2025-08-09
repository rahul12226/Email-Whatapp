from twilio.rest import Client

account_sid = ''
auth_token = ''
twilio_number = ''  # Twilio sandbox
your_number = ''  # Your verified number

def send_whatsapp(msg):
    client = Client(account_sid, auth_token)
    message = client.messages.create(
        body=msg,
        from_=twilio_number,
        to=your_number
    )
    print(f"Sent: {message.sid}")
