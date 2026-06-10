#!/usr/bin/env bash
# Installa dipendenze principali per prep_olicyber_ctf (Debian/Kali).
# Esegui dalla cartella setup/:  bash installa_ambiente_ctf.sh
# Richiede: sudo per apt (opzionale se salti il blocco apt).

set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VENV="${ROOT}/.venv"

echo "==> Creo virtualenv in ${VENV}"
python3 -m venv "${VENV}"
# shellcheck source=/dev/null
source "${VENV}/bin/activate"
python -m pip install --upgrade pip wheel setuptools

echo "==> pip install (librerie CTF comuni)"
pip install \
  pwntools requests beautifulsoup4 lxml \
  pycryptodome gmpy2 sympy z3-solver \
  scapy pillow numpy capstone unicorn

echo "==> Fatto. Attiva con: source ${VENV}/bin/activate"

if command -v sudo >/dev/null 2>&1; then
  echo
  echo "==> (Opzionale) Pacchetti sistema utili per compilare gmpy2 e strumenti:"
  echo "    sudo apt update && sudo apt install -y build-essential python3-dev libgmp-dev libmpfr-dev libmpc-dev \\"
  echo "      binutils radare2 gdb wireshark tshark tcpdump netcat-openbsd curl wget"
fi
