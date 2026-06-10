#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Conversione intero <-> bytes (RSA, DH, molti formati CTF).
"""
from Crypto.Util.number import bytes_to_long, long_to_bytes


def main() -> None:
    # Da bytes a intero (es. flag interpretata come big-endian)
    b = b"flag{esempio}"
    x = bytes_to_long(b)
    print("bytes_to_long:", x)

    # Da intero a bytes (rimuove zeri iniziali se length non fissata)
    y = long_to_bytes(x)
    print("long_to_bytes:", y)

    # Lunghezza fissa (utile se il blocco ha padding a sinistra)
    n = 256 // 8
    z = long_to_bytes(x).rjust(n, b"\x00")
    print("rjust a", n, "byte:", z)


if __name__ == "__main__":
    main()
