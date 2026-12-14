# Postiz per MellodifAI e profili di Stefan

Postiz e un'alternativa open source (AGPL-3.0) a Blotato. Pubblica e programma post su X, LinkedIn, Facebook, Instagram, Threads, YouTube, TikTok, Reddit, VK, Telegram e Moltbook da un'unica schermata. Odnoklassniki non e supportato.

## Installazione sul PC (Windows, Docker Desktop)
1. Installa Docker Desktop e lascialo acceso, servono almeno 4 GB di RAM liberi (Postgres, Redis, Temporal, Elasticsearch).
2. `git clone -b mellodifai https://github.com/stefandsl/postiz-app` e poi `cd postiz-app\mellodifai`
3. `powershell -ExecutionPolicy Bypass -File setup.ps1`

## Installazione su Debian 13
`git clone -b mellodifai https://github.com/stefandsl/postiz-app && cd postiz-app/mellodifai && sudo ./debian13-install.sh`
Installa Docker dal repository ufficiale e avvia Postiz. In seguito si puo togliere Docker e far girare il codice direttamente, per ora si parte cosi.
4. Al primo avvio viene creato `.env` con JWT e password del database casuali. Apri http://localhost:4007, crea il tuo utente, poi in `.env` metti `DISABLE_REGISTRATION=true` e rilancia.

## Collegare i social
Per ogni social crei tu un'app sviluppatore e copi le chiavi in `.env`, poi `docker compose up -d` e in Postiz "Add channel".
Callback da inserire nelle app: `<POSTIZ_URL>/integrations/social/<nome>` con nome x, linkedin, facebook, instagram-standalone, threads, youtube, tiktok, reddit, vk.
- X: developer.x.com, app con OAuth 2.0 e permesso read+write.
- LinkedIn: linkedin.com/developers, prodotto "Share on LinkedIn" e "Sign In with LinkedIn using OpenID Connect".
- Meta (Facebook, Instagram, Threads): developers.facebook.com. Per pubblicare su Instagram serve un account Business o Creator collegato a una Pagina. Alcuni permessi richiedono la revisione di Meta.
- YouTube: Google Cloud, lo stesso progetto del canale MellodifAI, YouTube Data API v3 gia attiva.
- VK: id.vk.com, app web, poi l'ID in VK_ID.
Se Postiz gira solo in locale, alcune piattaforme (Meta, TikTok) vogliono un indirizzo https pubblico: si puo usare Cloudflare Tunnel e mettere quell'indirizzo in POSTIZ_URL.

## Uso con MellodifAI
Quando un video diventa pubblico si crea un post per lingua e lo si lascia in bozza. Stefan lo legge, da l'ok e Postiz pubblica su tutti i social insieme.
Odnoklassniki resta manuale, con il widget https://connect.ok.ru/offer?url=<link video>.

## Bozze automatiche dai video MellodifAI
`postiz_drafts.py` crea in Postiz una bozza per ogni canale e lingua partendo da un file JSON (c'e `esempio_earth_home.json` con i testi di oggi).
1. In Postiz, Impostazioni, genera la chiave della Public API.
2. `set POSTIZ_API_KEY=...` poi `python postiz_drafts.py --channels` per vedere i canali collegati.
3. `python postiz_drafts.py esempio_earth_home.json --dry-run` per controllare, poi senza `--dry-run` per creare le bozze.
Le bozze non partono da sole: le apri in Postiz, le leggi e premi pubblica.
