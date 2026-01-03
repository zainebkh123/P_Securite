def encrypt(plaintext, key):
    result = ""
    for char in plaintext:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + key) % 26 + base)
        else:
            result += char
    return result


def decrypt(ciphertext, key):
    return encrypt(ciphertext, -key)

