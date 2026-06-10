#!/usr/bin/env python3

import os
from hashlib import sha256

flag = os.getenv('FLAG', 'CCIT{redacted}').encode() 
#assegna a flag il valore della variabile d'ambiente FLAG, se non è impostata assegna 'CCIT{redacted}' come valore di default. 
# La stringa viene poi convertita in bytes usando encode().
iflag = int.from_bytes(flag) 
#converte la stringa di bytes flag in un intero utilizzando la funzione from_bytes() e lo assegna alla variabile iflag. 
# Questo permette di eseguire operazioni bitwise sull'intero rappresentante la flag.

while 1:
    pw = input('Password? ').encode() #chiede all'utente di inserire una password, la converte in bytes e la assegna alla variabile pw.
    k = int.from_bytes(sha256(pw).digest()) #calcola l'hash SHA-256 della password e lo converte in un intero.
    andc = (iflag & k).to_bytes(len(flag)) #esegue l'operazione bitwise AND tra iflag e k, poi converte il risultato in bytes.
    print(f'Here\'s your andcrypted flag: {andc.hex()}')#stampa il risultato dell'operazione AND in formato esadecimale.
