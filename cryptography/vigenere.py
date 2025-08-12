#!/usr/bin/env python3
import string

def vigenere_decrypt(ciphertext, key):
    """
    Decrypt a Vigenere cipher (A–Z only, ignoring non-letters).
    """
    ciphertext = ciphertext.upper()
    key = key.upper()
    valid_chars = string.ascii_uppercase

    idx = 0
    plaintext = ""

    for c in ciphertext:
        if c not in valid_chars:
            plaintext += c
        else:
            v1 = ord(c) - ord("A")
            v2 = ord(key[idx]) - ord("A")
            plaintext += chr(((v1 - v2) % 26) + ord("A"))
            idx = (idx + 1) % len(key)

    return plaintext


if __name__ == "__main__":
    ciphertext = "rgnoDVD{O0NU_WQ3_G1G3O3T3_A1AH3S_cc82272b}"
    key = "CYLAB"
    print(vigenere_decrypt(ciphertext, key))
