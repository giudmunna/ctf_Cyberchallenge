#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Modello per challenge web: sessione HTTP, cookie, parametri.
Commenti in italiano — da adattare al regolamento della gara (no IA in gara).
Usa solo su target autorizzati (CTF / lab).
"""

import re
import sys

import requests  # pip install requests

# URL base della challenge (esempio segnaposto)
BASE_URL = "http://example.ctf:8080"


def main() -> None:
    # Sessione: mantiene cookie tra le richieste come un browser
    s = requests.Session()

    # Opzionale: header personalizzati (User-Agent, token, ecc.)
    s.headers.update({"User-Agent": "ctf-prep-template/1.0"})

    # Esempio GET con query string
    params = {"id": "1"}
    try:
        r = s.get(f"{BASE_URL}/", params=params, timeout=10)
    except requests.RequestException as exc:
        # Errore di rete: host irraggiungibile, timeout, ecc.
        print(f"Errore richiesta: {exc}", file=sys.stderr)
        sys.exit(1)

    print("Status:", r.status_code)
    print("Headers risposta (estratti):", dict(list(r.headers.items())[:5]))

    # Cerca pattern tipo flag{...} nella risposta (regex semplice)
    testo = r.text
    flags = re.findall(r"flag\{[^}]+\}", testo, flags=re.IGNORECASE)
    if flags:
        print("Possibili flag trovate:", flags)

    # Esempio POST (decommenta e adatta)
    # dati = {"user": "admin", "pass": "' OR '1'='1"}
    # r2 = s.post(f"{BASE_URL}/login", data=dati, timeout=10)
    # print(r2.text[:500])


if __name__ == "__main__":
    main()
