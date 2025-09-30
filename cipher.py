"""
Simple XOR Encryption Tool
--------------------------
This program encrypts and decrypts messages using XOR and a secret key.
The same function is used for both encryption and decryption.
"""

def xor_encrypt_decrypt(message, key):
    """Encrypt or decrypt a message using XOR with the given key."""
    encrypted_chars = []
    for i, ch in enumerate(message):
        # Convert character to number
        msg_code = ord(ch)
        # Get corresponding key character (repeat key if shorter than message)
        key_code = ord(key[i % len(key)])
        # XOR the two numbers
        xor_code = msg_code ^ key_code
        # Convert back to a character
        encrypted_chars.append(chr(xor_code))
    return "".join(encrypted_chars)


def main():
    print("=== Simple XOR Encryption Tool ===")
    message = input("Enter your message: ")
    key = input("Enter your secret key: ")

    # Encrypt
    encrypted = xor_encrypt_decrypt(message, key)
    print("\nEncrypted text (may look strange!):")
    print(encrypted)

    # Decrypt (apply XOR again with same key)
    decrypted = xor_encrypt_decrypt(encrypted, key)
    print("\nDecrypted text (original message):")
    print(decrypted)


if __name__ == "__main__":
    main()

