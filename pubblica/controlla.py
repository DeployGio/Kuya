"""Controlla i collegamenti senza pubblicare niente: YouTube, Motore-3D e, se c'e' la chiave, Buffer."""
import os

import requests

from . import tiktok
from .base import canale, config, segreto, youtube


def motore() -> str:
    base = os.environ.get("GITHUB_API_URL", "https://api.github.com")
    testa = {"Authorization": "Bearer " + segreto("BLOX_TOKEN")}
    r = requests.get(f"{base}/repos/{config()['motore']}/contents/", headers=testa, timeout=60)
    if r.status_code != 200:
        raise RuntimeError(f"HTTP {r.status_code}: BLOX_TOKEN deve poter leggere (Contents) {config()['motore']}")
    return "si legge"


def buffer() -> str:
    if not os.environ.get("BUFFER_API_KEY", "").strip():
        return "chiave non ancora messa"
    return ", ".join(f"{c.get('service')}: {c.get('name')}" for c in tiktok.canali(tiktok.organizzazione())) or "nessun canale"


if __name__ == "__main__":
    errori = 0
    for nome, prova in (("YouTube", lambda: canale(youtube())["snippet"]["title"]), ("Motore 3D", motore), ("Buffer", buffer)):
        try:
            print(f"OK {nome}: {prova()}")
        except (Exception, SystemExit) as e:
            errori += 1
            print(f"ERRORE {nome}: {e}")
    raise SystemExit(1 if errori else 0)
