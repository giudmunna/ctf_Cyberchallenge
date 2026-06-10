#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Trova offset fino al return address usando pattern cyclic (pwntools).
Commenti in italiano. Esegui il binario in gdb, copia il valore in RIP/EIP, incolla qui.
"""

from pwn import context, cyclic, cyclic_find

# Allinea architettura alla challenge (es. amd64 vs i386)
context.arch = "amd64"


def main() -> None:
    # Valore del registro istruzione al crash (es. 0x6161616a) — sostituisci
    valore_rip = 0x6161616A
    offset = cyclic_find(valore_rip)
    print("Offset stimato:", offset)

    # Genera pattern per la prossima prova (lunghezza adattabile)
    lunghezza = 200
    pattern = cyclic(lunghezza)
    print("Pattern (primi 40 byte):", pattern[:40])


if __name__ == "__main__":
    main()
