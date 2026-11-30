#!/usr/bin/env python3
"""Remplace les visuels de la fiche Google Play (fr-FR) par ceux de store/.

Icône, bannière et captures de téléphone, dans l'ordre des noms de fichier. Les textes
ne sont pas touchés. Régénérer d'abord les images avec scripts/store/promo.sh.

    python3 -m venv /tmp/play && /tmp/play/bin/pip install google-api-python-client google-auth
    /tmp/play/bin/python scripts/store/play_listing.py [--key ~/.tauri/youliar-play-publisher.json]
"""
import argparse
import glob
import os

from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

PACKAGE = "com.barracudapps.youliar"
LANG = "fr-FR"
STORE = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "store")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--key", default=os.path.expanduser("~/.tauri/youliar-play-publisher.json"))
    a = p.parse_args()
    creds = service_account.Credentials.from_service_account_file(
        a.key, scopes=["https://www.googleapis.com/auth/androidpublisher"])
    api = build("androidpublisher", "v3", credentials=creds, cache_discovery=False).edits()
    edit = api.insert(packageName=PACKAGE, body={}).execute()["id"]
    images = api.images()

    def upload(kind, path):
        mime = "image/jpeg" if path.endswith(".jpg") else "image/png"
        images.upload(packageName=PACKAGE, editId=edit, language=LANG, imageType=kind,
                      media_body=MediaFileUpload(path, mimetype=mime)).execute()
        print(f"✓ {kind} ← {os.path.relpath(path, STORE)}")

    for kind, path in [("icon", "graphics/icon-512.png"), ("featureGraphic", "graphics/feature-1024x500.jpg")]:
        images.deleteall(packageName=PACKAGE, editId=edit, language=LANG, imageType=kind).execute()
        upload(kind, os.path.join(STORE, path))
    images.deleteall(packageName=PACKAGE, editId=edit, language=LANG, imageType="phoneScreenshots").execute()
    for path in sorted(glob.glob(os.path.join(STORE, "screenshots/phone/*.png"))):
        upload("phoneScreenshots", path)
    api.commit(packageName=PACKAGE, editId=edit).execute()
    print("Fiche mise à jour (Google examine la modification avant de l'afficher).")


if __name__ == "__main__":
    main()
