#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Legge un file .pcap e stampa estratti ASCII dei payload TCP (CTF forensics rete).
Richiede: pip install scapy
Commenti in italiano. Usa solo pcap forniti dalla challenge.
"""

import argparse
import re
import sys

try:
    from scapy.all import IP, Raw, TCP, rdpcap
except ImportError:
    print("Installa scapy: pip install scapy", file=sys.stderr)
    sys.exit(1)


def main() -> None:
    parser = argparse.ArgumentParser(description="Estrae stringhe da payload TCP in pcap")
    parser.add_argument("pcap", help="Percorso file .pcap")
    parser.add_argument(
        "--needle",
        default="",
        help="Se non vuoto, stampa solo pacchetti che contengono questa sottostringa",
    )
    args = parser.parse_args()

    pkts = rdpcap(args.pcap)
    flag_re = re.compile(rb"flag\{[^}]+\}", re.IGNORECASE)

    for i, pkt in enumerate(pkts):
        if not pkt.haslayer(TCP) or not pkt.haslayer(Raw):
            continue
        load = bytes(pkt[Raw].load)
        if args.needle and args.needle.encode() not in load:
            continue
        testo = load.decode("utf-8", errors="replace")
        if flag_re.search(load):
            print(f"--- pacchetto #{i} (possibile flag) ---")
        else:
            print(f"--- pacchetto #{i} ---")
        if len(testo) > 400:
            print(testo[:400], "...")
        else:
            print(testo)


if __name__ == "__main__":
    main()
