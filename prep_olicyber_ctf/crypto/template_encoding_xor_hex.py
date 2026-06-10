#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Operazioni di encoding tipiche in challenge web/crypto (come in CyberChef).
XOR, hex, base64. Commenti in italiano.
"""

import base64
import binascii


def xor_bytes(dati: bytes, chiave: bytes) -> bytes:
    """XOR ciclico: ripete la chiave se è più corta del messaggio."""
    if not chiave:
        raise ValueError("La chiave XOR non può essere vuota.")
    out = bytearray()
    for i, b in enumerate(dati):
        out.append(b ^ chiave[i % len(chiave)])
    return bytes(out)


def main() -> None:
    # Esempio messaggio e chiave
    messaggio = b"Hello CTF"
    chiave = b"K"

    x = xor_bytes(messaggio, chiave)
    print("XOR risultato (hex):", binascii.hexlify(x).decode())

    # Base64
    codificato = base64.b64encode(messaggio)
    print("Base64:", codificato.decode())
    print("Decode:", base64.b64decode(codificato))


if __name__ == "__main__":
    main()
