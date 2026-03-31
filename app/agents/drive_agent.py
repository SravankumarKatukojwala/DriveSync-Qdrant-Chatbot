from googleapiclient.discovery import build
from google.oauth2.service_account import Credentials
from app.config import GOOGLE_DRIVE_FOLDER_ID

SCOPES = ['https://www.googleapis.com/auth/drive.readonly']

class DriveAgent:
    def __init__(self):
        creds = Credentials.from_service_account_file(
            "service_account.json", scopes=SCOPES
        )
        self.service = build('drive', 'v3', credentials=creds)

    def list_files(self):
        res = self.service.files().list(
            q=f"'{GOOGLE_DRIVE_FOLDER_ID}' in parents and trashed=false",
            fields="files(id, name, modifiedTime, mimeType)"
        ).execute()

        return res.get("files", [])

    def download_file(self, file_id):
        return self.service.files().get_media(fileId=file_id).execute()