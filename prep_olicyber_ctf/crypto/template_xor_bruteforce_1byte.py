#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Bruteforce XOR a byte singolo su ciphertext (molto comune in crypto/misc CTF).
Commenti in italiano. Solo challenge autorizzate.
"""

import string


def punteggio_inglese(testo: str) -> float:
    """Heuristica semplice: più lettere/spazi comuni = punteggio più alto."""
    freq = "etaoinshrdlcumwfgypbvkjxqz "
    s = testo.lower()
    if not s:
        return 0.0
    buoni = sum(1 for c in s if c in freq or c in string.printable)
    return buoni / len(s)


def xor_tutto(data: bytes, chiave: int) -> bytes:
    k = chiave & 0xFF
    return bytes(b ^ k for b in data)


def main() -> None:
    # Esempio: sostituisci con bytes letti da file o da hex
    cipher = bytes.fromhex("0a1b2c")  # segnaposto

    migliore = (0, -1.0, b"")
    for k in range(256):
        pt = xor_tutto(cipher, k)
        try:
            dec = pt.decode("utf-8", errors="replace")
        except Exception:
            continue
        p = punteggio_inglese(dec)
        if p > migliore[1]:
            migliore = (k, p, pt)

    k, _, pt = migliore
    print("Chiave (byte):", k)
    print("Plaintext:", pt)


if __name__ == "__main__":
    main()
