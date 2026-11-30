#!/usr/bin/env python3
"""Envoie un App Bundle à Google Play sans passer par la CI.

Utile pour la toute première version (Google n'accepte alors qu'une release en brouillon
via l'API) ou si la CI est indisponible. La CI fait la même chose à chaque tag.

    python3 -m venv /tmp/play && /tmp/play/bin/pip install google-api-python-client google-auth
    /tmp/play/bin/python scripts/release/play_upload.py app.aab 0.12.1 \
        --key ~/.tauri/youliar-play-publisher.json --status draft

Le texte « Nouveautés » vient de `scripts/release/notes.sh <version> --play`.
"""
import argparse
import os
import subprocess

from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

PACKAGE = "com.barracudapps.youliar"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("aab")
    p.add_argument("version")
    p.add_argument("--key", default=os.path.expanduser("~/.tauri/youliar-play-publisher.json"))
    p.add_argument("--track", default="production")
    p.add_argument("--status", default="completed", choices=["draft", "completed"])
    a = p.parse_args()

    notes = subprocess.run([os.path.join(ROOT, "scripts/release/notes.sh"), a.version, "--play"],
                           check=True, capture_output=True, text=True).stdout.strip()
    creds = service_account.Credentials.from_service_account_file(
        a.key, scopes=["https://www.googleapis.com/auth/androidpublisher"])
    api = build("androidpublisher", "v3", credentials=creds, cache_discovery=False).edits()

    edit = api.insert(packageName=PACKAGE, body={}).execute()["id"]
    media = MediaFileUpload(a.aab, mimetype="application/octet-stream", resumable=True)
    bundle = api.bundles().upload(packageName=PACKAGE, editId=edit, media_body=media).execute()
    code = bundle["versionCode"]
    print(f"AAB envoyé : versionCode {code}")
    api.tracks().update(packageName=PACKAGE, editId=edit, track=a.track, body={
        "track": a.track,
        "releases": [{
            "name": a.version,
            "versionCodes": [str(code)],
            "status": a.status,
            "releaseNotes": [{"language": "fr-FR", "text": notes}],
        }],
    }).execute()
    api.commit(packageName=PACKAGE, editId=edit).execute()
    print(f"Release {a.version} ({a.status}) enregistrée sur la piste {a.track}.")


if __name__ == "__main__":
    main()
