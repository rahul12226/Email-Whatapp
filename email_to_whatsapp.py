from check_email import check_latest_email
from send_whatsapp import send_whatsapp
import time

last_subject = None

while True:
    msg = check_latest_email()
    if msg and msg != last_subject:
        send_whatsapp(msg)
        last_subject = msg
    time.sleep(60)  # check every 1 minute
