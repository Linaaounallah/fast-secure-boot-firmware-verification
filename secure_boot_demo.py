#!/usr/bin/env python3

import os
import time
import hashlib

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey


def mesurer_temps(fonction):
    debut = time.perf_counter()

    for i in range(20):
        fonction()

    fin = time.perf_counter()

    return (fin - debut) * 1000 / 20

# 1. Créer les clés
cle_privee = Ed25519PrivateKey.generate()
cle_publique = cle_privee.public_key()


# 2. Créer un firmware fictif de 64 Ko
firmware = os.urandom(64 * 1024)


# 3. Signer le firmware
signature = cle_privee.sign(firmware)


# 4. Vérifier le firmware
def verifier(firmware, signature):
    try:
        cle_publique.verify(signature, firmware)
        return True
    except InvalidSignature:
        return False


# 5. Tester un firmware original
print("TEST 1 : Firmware original")

if verifier(firmware, signature):
    print("OK : Démarrage autorisé")
else:
    print("ERREUR : Démarrage refusé")


# 6. Modifier un bit du firmware
firmware_modifie = bytearray(firmware)
firmware_modifie[0] ^= 1

print("\nTEST 2 : Firmware modifié")

if verifier(bytes(firmware_modifie), signature):
    print("ERREUR : Firmware modifié accepté")
else:
    print("OK : Démarrage refusé")


# 7. Mesurer les performances
print("\nMESURE DES TEMPS")

for taille in [32, 64, 128]:

    data = os.urandom(taille * 1024)
    sig = cle_privee.sign(data)

    temps_sha = mesurer_temps(
        lambda: hashlib.sha256(data).digest()
    )

    temps_signature = mesurer_temps(
        lambda: verifier(data, sig)
    )

    print(f"{taille} Ko : SHA-256 = {temps_sha:.3f} ms"
          f" | Ed25519 = {temps_signature:.3f} ms")

# Simulation du processus de démarrage
def demarrer(firmware, signature):
    print("\n--- DEMARRAGE DU SYSTEME ---")

    if verifier(firmware, signature):
        print("Signature valide")
        print("Application autorisee a demarrer")
        return True
    else:
        print("Signature invalide")
        print("Demarrage bloque")
        return False

# TEST 3 : Firmware original
print("\nTEST 3 : Demarrage avec firmware original")
demarrer(firmware, signature)

# TEST 4 : Firmware modifie
print("\nTEST 4 : Demarrage avec firmware modifie")
demarrer(bytes(firmware_modifie), signature)

# TEST 5 : Firmware signé avec une mauvaise clé
print("\nTEST 5 : Signature non autorisée")

mauvaise_cle = Ed25519PrivateKey.generate()
fausse_signature = mauvaise_cle.sign(firmware)

demarrer(firmware, fausse_signature)