import os.path
import base64
import time
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# If modifying, delete token.json
SCOPES = ['']

def get_service():
    creds = None
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    else:
        flow = InstalledAppFlow.from_client_secrets_file(
            'credentials.json', SCOPES)
        creds = flow.run_local_server(port=0)
        with open('token.json', 'w') as token:
            token.write(creds.to_json())
    return build('gmail', 'v1', credentials=creds)

def check_latest_email():
    service = get_service()
    result = service.users().messages().list(userId='me', labelIds=['INBOX'], maxResults=1).execute()
    messages = result.get('messages', [])
    if not messages:
        return None

    msg = service.users().messages().get(userId='me', id=messages[0]['id'], format='full').execute()
    payload = msg.get('payload', {})
    headers = payload.get('headers', [])

    subject = next((h['value'] for h in headers if h['name'] == 'Subject'), 'No Subject')
    sender = next((h['value'] for h in headers if h['name'] == 'From'), 'Unknown Sender')

    # Extract the body
    body = ''
    parts = payload.get('parts')
    if parts:
        for part in parts:
            if part.get('mimeType') == 'text/plain':
                data = part['body'].get('data')
                if data:
                    body = base64.urlsafe_b64decode(data).decode('utf-8')
                    break
    else:
        # Fallback: sometimes body is in payload['body']
        data = payload.get('body', {}).get('data')
        if data:
            body = base64.urlsafe_b64decode(data).decode('utf-8')

    body = body.strip().replace('\r', '').replace('\n', ' ')[:1000]  # limit to 1000 characters

    return f"📧 New Email\nFrom: {sender}\nSubject: {subject}\nBody: {body}"


if __name__ == "__main__":
    print(check_latest_email())
