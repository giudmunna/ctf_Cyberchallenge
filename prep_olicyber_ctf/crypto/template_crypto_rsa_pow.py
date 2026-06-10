#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Modello operazioni crittografiche comuni in CTF (RSA / modulare) con Python standard.
Per challenge più pesanti valuta sympy / gmpy2 (vedi 00_INSTALLAZIONE...).
Commenti in italiano. Solo challenge autorizzate.
"""

import sys


def esempio_pow_mod() -> None:
    """Esponenziazione modulare: calcola (base ** esp) % mod in modo efficiente."""
    base = 3
    esp = 17
    mod = 65537
    # pow built-in accetta tre argomenti: pow(base, esp, mod)
    risultato = pow(base, esp, mod)
    print(f"pow({base}, {esp}, {mod}) = {risultato}")


def esempio_inverso_modulare(a: int, m: int) -> None:
    """
    Inverso di a modulo m esiste se gcd(a,m)==1.
    pow(a, -1, m) in Python 3.8+ usa l algoritmo esteso di Euclide internamente.
    """
    try:
        inv = pow(a, -1, m)
        print(f"Inverso di {a} mod {m} = {inv}")
    except ValueError:
        print("Inverso non esistente (gcd diverso da 1).", file=sys.stderr)


def main() -> None:
    esempio_pow_mod()
    esempio_inverso_modulare(3, 26)


if __name__ == "__main__":
    main()
