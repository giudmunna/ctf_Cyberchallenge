#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Modello pwntools: connessione remota o processo locale.
Allineato al materiale "Radare2 presentation" (pwntools come framework exploitation).
Commenti in italiano. Usa solo in contesti CTF/lab autorizzati.
"""

from pwn import *  # pip install pwntools

# Contesto: imposta architettura/endianness se serve (es. amd64 remoto Linux)
# context.arch = "amd64"
# context.os = "linux"
# context.log_level = "debug"  # utile in debug; in gara spesso "info" o "error"


def main() -> None:
    # --- Scegli UNA delle due modalità ---

    # Modalità REMOTO: sostituisci host e porta della challenge
    use_remote = False
    host, porta = "challenge.ctf", 1337

    # Modalità LOCALE: path al binario (per test con libc locale)
    binario = "./vuln"

    if use_remote:
        # connessione TCP verso il servizio remoto
        io = remote(host, porta)
    else:
        # processo locale; argv opzionali: process([binario, "arg1"])
        io = process(binario)

    # Invio/ricezione linee (ricorda \\n a fine comando)
    # io.sendlineafter(b"prompt: ", b"input utente")
    # risposta = io.recvline()

    # Invio payload binario (shellcode, ROP grezzo, ecc.)
    # payload = b"A" * 64 + p64(0x401234)
    # io.send(payload)

    # Interattivo: shell sul canale (utile dopo exploit riuscito)
    # io.interactive()

    io.close()


if __name__ == "__main__":
    main()
