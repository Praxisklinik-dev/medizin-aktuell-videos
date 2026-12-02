"""Legt die Serien-Playlists an, ordnet Videos zu und setzt die Kanalbeschreibung.
Idempotent: Vorhandene Playlists (gleicher Titel) und bereits enthaltene Videos werden übersprungen.
Bei erschöpftem Tageskontingent (quotaExceeded) wird sauber abgebrochen; erneuter Lauf macht weiter."""
import json, os, sys
from googleapiclient.errors import HttpError
sys.path.insert(0, os.path.dirname(__file__))
from yt_upload import youtube

HERE = os.path.dirname(__file__)
SPEC = json.load(open(os.path.join(HERE, "playlists.json"), encoding="utf-8"))
LOG = os.path.join(HERE, "playlists_state.json")


def quota(e):
    return isinstance(e, HttpError) and ("quotaExceeded" in str(e) or e.resp.status == 429)


def main():
    yt = youtube()
    state = {"playlists": {}, "description_set": False, "done": False, "errors": []}
    try:
        # Kanalbeschreibung
        ch = yt.channels().list(part="brandingSettings", mine=True).execute()["items"][0]
        bs = ch.get("brandingSettings", {})
        bs.setdefault("channel", {})
        if bs["channel"].get("description") != SPEC["channel_description"]:
            bs["channel"]["description"] = SPEC["channel_description"]
            yt.channels().update(part="brandingSettings", body={"id": ch["id"], "brandingSettings": bs}).execute()
        state["description_set"] = True
        # vorhandene Playlists
        have, tok = {}, None
        while True:
            r = yt.playlists().list(part="snippet", mine=True, maxResults=50, pageToken=tok).execute()
            for p in r.get("items", []):
                have[p["snippet"]["title"]] = p["id"]
            tok = r.get("nextPageToken")
            if not tok:
                break
        for pl in SPEC["playlists"]:
            pid = have.get(pl["title"])
            if not pid:
                pid = yt.playlists().insert(part="snippet,status", body={
                    "snippet": {"title": pl["title"], "description": pl["description"], "defaultLanguage": "de"},
                    "status": {"privacyStatus": "public"}}).execute()["id"]
            inside, tok = set(), None
            while pl["title"] in have:  # neue Playlists sind sofort leer (Liste liefert anfangs 404)
                try:
                    r = yt.playlistItems().list(part="contentDetails", playlistId=pid, maxResults=50, pageToken=tok).execute()
                except HttpError as e:
                    if e.resp.status == 404:
                        break
                    raise
                inside |= {i["contentDetails"]["videoId"] for i in r.get("items", [])}
                tok = r.get("nextPageToken")
                if not tok:
                    break
            added = []
            for vid in pl["videos"]:
                if vid in inside:
                    continue
                try:
                    yt.playlistItems().insert(part="snippet", body={"snippet": {
                        "playlistId": pid, "resourceId": {"kind": "youtube#video", "videoId": vid}}}).execute()
                    added.append(vid)
                except HttpError as e:
                    if quota(e):
                        raise
                    state["errors"].append(f"{pl['title']}: {vid}: {e.resp.status}")
            state["playlists"][pl["title"]] = {"id": pid, "videos": len(inside) + len(added), "added_now": added}
        state["done"] = True
    except HttpError as e:
        if quota(e):
            state["errors"].append("Tageskontingent erschöpft – nächster Lauf macht weiter")
        else:
            state["errors"].append(str(e)[:300])
    json.dump(state, open(LOG, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(state, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
