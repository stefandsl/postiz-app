"""Crea in Postiz le bozze dei post per un video MellodifAI, una per canale e lingua.

Le bozze restano in Postiz: Stefan le legge, da l'ok e le pubblica da li.
Uso:
  set POSTIZ_URL=http://localhost:4007
  set POSTIZ_API_KEY=<chiave da Postiz, Impostazioni > Public API>
  python postiz_drafts.py post.json            # crea le bozze
  python postiz_drafts.py post.json --dry-run  # mostra solo cosa farebbe
  python postiz_drafts.py --channels           # elenca i canali collegati

post.json:
{
  "video_url": "https://youtu.be/1lYv3MYQWUw",
  "hashtags": "#AI #GPT63Astra #AIMusic #MellodifAI",
  "texts": {"en": "...", "it": "...", "ro": "...", "ru": "...", "ja": "..."},
  "channels": {"x": "en", "linkedin": "en", "facebook": ["en","it","ro","ru","ja"], "vk": "ru"}
}
"channels" usa l'identificativo Postiz del canale (x, linkedin, facebook, instagram-standalone,
threads, youtube, vk, ...). Una lista crea un post separato per lingua.
"""
import json, os, sys, urllib.request
from datetime import datetime, timezone

BASE = os.environ.get("POSTIZ_URL", "http://localhost:4007").rstrip("/") + "/api/public/v1"
KEY = os.environ.get("POSTIZ_API_KEY", "")


def call(method, path, body=None):
    req = urllib.request.Request(BASE + path, method=method,
                                 data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Authorization": KEY, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read() or b"null")


def main():
    if not KEY:
        sys.exit("Manca POSTIZ_API_KEY")
    integrations = [i for i in call("GET", "/integrations") if not i.get("disabled")]
    if "--channels" in sys.argv:
        for i in integrations:
            print(f'{i["identifier"]:22} {i["name"]:30} {i["id"]}')
        return
    cfg = json.load(open(sys.argv[1], encoding="utf-8"))
    dry = "--dry-run" in sys.argv
    now = datetime.now(timezone.utc).isoformat()
    for ident, langs in cfg["channels"].items():
        targets = [i for i in integrations if i["identifier"] == ident]
        if not targets:
            print(f"[salto] nessun canale collegato per {ident}")
            continue
        for lang in ([langs] if isinstance(langs, str) else langs):
            content = f'{cfg["texts"][lang]}\n\n{cfg["video_url"]}\n{cfg.get("hashtags", "")}'.strip()
            for t in targets:
                body = {"type": "draft", "shortLink": False, "date": now, "tags": [],
                        "posts": [{"integration": {"id": t["id"]},
                                   "value": [{"content": content, "image": []}]}]}
                if dry:
                    print(f"[dry-run] {ident}/{lang} -> {t['name']}: {content[:60]}...")
                else:
                    call("POST", "/posts", body)
                    print(f"[bozza] {ident}/{lang} -> {t['name']}")


if __name__ == "__main__":
    main()
