# -------------------------------------------------------------
# Title: Atbash Cipher Implementation
# Group of Authors: Bahram, Mehrab, Farooq
# Date: Oct 22,2025
# Description:
#   This program implements the Atbash Cipher — a classical cipher
#   that reverses the alphabet (A ↔ Z, B ↔ Y, ..., Z ↔ A).
#   It supports both encryption and decryption since the cipher
#   is symmetric. Non-alphabetic characters remain unchanged.
# -------------------------------------------------------------

def atbash_cipher(text):
    """Encrypt or decrypt text using the Atbash Cipher."""
    result = ""
    
    for char in text:
        if char.isupper():
            # Map A-Z → Z-A
            result += chr(ord('Z') - (ord(char) - ord('A')))
        elif char.islower():
            # Map a-z → z-a
            result += chr(ord('z') - (ord(char) - ord('a')))
        else:
            # Leave non-alphabetic characters unchanged
            result += char
    return result


# --- Main Program Execution ---
if __name__ == "__main__":
    print("=== Atbash Cipher ===")
    plaintext = input("Enter text to encrypt: ")

    encrypted = atbash_cipher(plaintext)
    decrypted = atbash_cipher(encrypted)  
    
    # Same function reverses it back
    print("\nEncrypted text:", encrypted)
    print("Decrypted text (verification):", decrypted)
