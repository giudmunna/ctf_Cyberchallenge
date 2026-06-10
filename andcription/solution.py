#!/usr/bin/env python3

#suca sergio
from pwn import *
import time

HOST = "10.100.0.2"
PORT = 30492
NUM_QUERIES = 60          # di solito 40-50 bastano

# stabilisce una connessione remota al server specificato da HOST e PORT utilizzando la libreria pwntools.

io = remote(HOST, PORT) 
 
full_flag = 0
flag_len = None

for i in range(NUM_QUERIES):
    pw = str(i).encode()
    #invia la password (in questo caso, semplicemente l'indice i convertito in stringa e poi in bytes) al server dopo aver ricevuto il prompt "Password? ".
    io.sendlineafter(b'Password? ', pw) 
    line = io.recvline().decode().strip() #riceve la risposta del server, la decodifica da bytes a stringa e rimuove eventuali spazi bianchi.
    print(f"[+] Query {i+1}: {line}")
    
    hex_andc = line.split()[-1]   # prendi la parte hex
    andc_bytes = bytes.fromhex(hex_andc) #converte la stringa esadecimale in bytes.
    
    if flag_len is None:
        flag_len = len(andc_bytes)#salva la lunghezza della flag (in bytes) alla prima iterazione, in modo da poterla utilizzare successivamente per convertire l'intero completo della flag in bytes.
    
    andc_int = int.from_bytes(andc_bytes, 'big')
    full_flag |= andc_int

recovered = full_flag.to_bytes(flag_len, 'big')
print("\n[+] Flag recuperata:")
print(recovered)

try:
    print(recovered.decode())
except:
    pass