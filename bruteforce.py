from caesar import decrypt

def brute_force(ciphertext):
    """
    Teste toutes les clés possibles (1 à 25)
    et retourne une liste de résultats.
    """
    results = []

    for key in range(1, 26):
        plaintext = decrypt(ciphertext, key)
        results.append({
            "key": key,
            "plaintext": plaintext
        })

    return results
