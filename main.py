from cipher import (
    encrypt_shift, decrypt_shift,
    encrypt_vigenere, decrypt_vigenere,
    encrypt_autokey, decrypt_autokey,
    encrypt_playfair, decrypt_playfair,
    clean_playfair_padding
)

# Input validation (at least 10 letters, spaces not counted) - Eman
def validate_input(text):
    letters_only = "".join(c for c in text if c.isalpha())
    if len(letters_only) < 10:
        print("\n Error: Phrase must contain at least 10 letters (spaces not counted).")
        return False
    return True

# Validate Autokey key length (must be at least 2 letters) - Eman
def validate_autokey_key(key):
    key_clean = key.strip()
    if len(key_clean) < 2:
        print("\n Error: Autokey key must be at least 2 letters (e.g., CIPHER, KEY).")
        print("   (Using a single letter like 'z' with Playfair causes decryption failure.)")
        return False
    return True

if __name__ == "__main__":
    plaintext = input("Enter plaintext (at least 10 letters): ")

    # Validate input - Eman
    if not validate_input(plaintext):
        exit()

    original_letters_count = len("".join(c for c in plaintext if c.isalpha()))

    try:
        caesar_key = int(input("Enter Caesar key (e.g., 3): "))
    except ValueError:
        print("\n Error: Caesar key must be a number.")
        exit()

    vigenere_key = input("Enter Vigenère key (e.g., SECRET): ")
    autokey_key = input("Enter Autokey key (e.g., CIPHER): ")

    # Validate Autokey key length - Eman
    if not validate_autokey_key(autokey_key):
        exit()

    playfair_key = input("Enter Playfair key (e.g., MONARCHY): ")

    print("\n" + "=" * 55)
    print("Plaintext:", plaintext)
    print("=" * 55)

    # ---------- ENCRYPTION ----------
    c1 = encrypt_shift(plaintext, caesar_key)
    print(f"\n[1] Caesar (key={caesar_key}):\n    {c1}")

    c2 = encrypt_vigenere(c1, vigenere_key)
    print(f"\n[2] Vigenère (key={vigenere_key}):\n    {c2}")

    c3 = encrypt_autokey(c2, autokey_key)
    print(f"\n[3] Autokey (key={autokey_key}):\n    {c3}")

    c4 = encrypt_playfair(c3, playfair_key)
    print(f"\n[4] Playfair (key={playfair_key}):\n    {c4}")

    print("\n" + "=" * 55)
    print("FINAL CIPHERTEXT:", c4)
    print("=" * 55)

    # ---------- DECRYPTION ----------
    d4 = decrypt_playfair(c4, playfair_key)
    print(f"\n[Decrypt 4] Playfair⁻¹:\n    {d4}")

    d3 = decrypt_autokey(d4, autokey_key)
    print(f"\n[Decrypt 3] Autokey⁻¹:\n    {d3}")

    d2 = decrypt_vigenere(d3, vigenere_key)
    print(f"\n[Decrypt 2] Vigenère⁻¹:\n    {d2}")

    d1 = decrypt_shift(d2, caesar_key)
    print(f"\n[Decrypt 1] Caesar⁻¹:\n    {d1}")

    # Clean Playfair X padding - Eman
    recovered = clean_playfair_padding(d1, original_letters_count)

    print("\n" + "=" * 55)
    print("RECOVERED PLAINTEXT:", recovered)
    print("=" * 55)
