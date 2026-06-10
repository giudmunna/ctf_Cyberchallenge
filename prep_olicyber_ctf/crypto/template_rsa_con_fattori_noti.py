#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Decifra RSA quando conosci p e q (tipico CTF dopo fattorizzazione debole).
Commenti in italiano. Usa solo su dati della challenge autorizzata.
"""

from Crypto.Util.number import long_to_bytes

# --- Inserisci qui i valori della challenge (esempio segnaposto) ---
# Se p o q sono 0, lo script non può funzionare: compila i dati reali dalla challenge.
p = 0
q = 0
e = 65537
c = 0  # ciphertext come intero


def main() -> None:
    if p == 0 or q == 0 or c == 0:
        print("Imposta p, q, c con i valori della challenge prima di eseguire.")
        return

    n = p * q
    phi = (p - 1) * (q - 1)
    d = pow(e, -1, phi)
    m = pow(c, d, n)

    print("Messaggio (intero):", m)
    print("Come bytes:", long_to_bytes(m))


if __name__ == "__main__":
    main()
