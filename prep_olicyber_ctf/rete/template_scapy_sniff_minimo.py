#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sniff minimo con Scapy (analisi traffico — modulo network del corso).
Installazione tipica: pip install scapy
Serve spesso capo root o capability per cattura raw.
Commenti in italiano. Usa solo su reti di laboratorio / tue.
"""

# from scapy.all import sniff, TCP, IP  # decommenta quando scapy è installato


def callback_pacchetto(pkt) -> None:
    """Stampa un riassunto per ogni pacchetto catturato."""
    # if pkt.haslayer(TCP) and pkt.haslayer(IP):
    #     ip = pkt[IP]
    #     tcp = pkt[TCP]
    #     print(f"{ip.src}:{tcp.sport} -> {ip.dst}:{tcp.dport} flags={tcp.flags}")
    print(pkt.summary())


def main() -> None:
    # sniff(filter="tcp port 80", prn=callback_pacchetto, count=10)
    print(
        "Decommenta import e corpo quando scapy è installato e hai permessi di cattura."
    )


if __name__ == "__main__":
    main()
