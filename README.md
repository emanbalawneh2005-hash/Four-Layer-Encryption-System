# Four-Layer Password Encryption System

## Project Overview
This project is part of the Applied Cryptography & Software Engineering course. It implements a four-layer password encryption and decryption system that transforms a simple phrase into a strong encrypted password by chaining four classical encryption algorithms sequentially.

The system supports full encryption and decryption in both directions, with step-by-step output display for verification against handwritten calculations.

## Encryption Layers (Order)
1. Caesar Cipher (Numerical shift)
2. Vigenère Cipher (Keyword substitution)
3. Autokey Cipher (Initial key + plaintext keystream)
4. Playfair Cipher (5x5 matrix with X padding)

Decryption Order (Reverse):
Playfair⁻¹ → Autokey⁻¹ → Vigenère⁻¹ → Caesar⁻¹

## Project Structure
Four-Layer-Encryption-System/
├── cipher.py      # All encryption and decryption functions
├── main.py        # Main program (input, encryption, decryption, display)
└── README.md      # Project documentation

## Requirements
- Python 3.x
- No external libraries (uses only built-in math module)

## How to Run
1. Clone the repository:
   git clone https://github.com/emanbalawneh2005-hash/Four-Layer-Encryption-System.git
   cd Four-Layer-Encryption-System

2. Run:
   python main.py

3. Enter inputs:
   - Plaintext (at least 10 letters)
   - Caesar key (integer, e.g., 3)
   - Vigenère key (e.g., SECRET)
   - Autokey key (e.g., CIPHER)
   - Playfair key (e.g., MONARCHY)

## Example
Input:
Plaintext: KEEPALLDATASAFE
Keys: 3, SECRET, CIPHER, MONARCHY

Output:
- Layer 1 (Caesar): NHHSDOOGDWDVDIH
- Layer 2 (Vigenère): FLJJHHGKFNHOVMJ
- Layer 3 (Autokey): (program output)
- Layer 4 (Playfair): (program output)
- Final Ciphertext: (program output)

Decryption recovers the original plaintext.

## Input Validation
- Rejects phrases with fewer than 10 letters (spaces not counted).
- Validates Caesar key is a valid integer.
- Handles invalid inputs with clear error messages.

## Important Notes
- Playfair may add X between repeated letters or at the end of odd-length text. The clean_playfair_padding() function removes added X during decryption.
- Playfair treats J as I.
- Spaces are removed in Vigenère, Autokey, and Playfair layers.

## Team Members
| Name | Role | Responsibility |
|------|------|----------------|
| Ayah | Team Lead | System planning, Caesar cipher, integration |
| Sara | Layer Developer | Vigenère and Autokey ciphers |
| Eman | Testing & Playfair | Playfair cipher, padding handling, testing evidence |

## Course Information
- Course: Applied Cryptography & Software Engineering
- Project: Four-Layer Password Encryption System
- University: Jadara University

## License
This project is for educational purposes only.
