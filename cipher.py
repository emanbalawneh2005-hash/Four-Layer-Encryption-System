import math

# ==========================================
# 1. Caesar / Shift Cipher
# ==========================================
def encrypt_shift(text, key):
    result = ""
    for char in text:
        if char.isalpha():
            base = 65 if char.isupper() else 97
            result += chr((ord(char) - base + key) % 26 + base)
        else:
            result += char
    return result

def decrypt_shift(text, key):
    return encrypt_shift(text, -key)

# ==========================================
# 2. Vigenère Cipher
# ==========================================
def encrypt_vigenere(text, key):
    text = text.upper().replace(" ", "")
    key = key.upper()
    result = ""
    for i in range(len(text)):
        p = ord(text[i]) - 65
        k = ord(key[i % len(key)]) - 65
        result += chr((p + k) % 26 + 65)
    return result

def decrypt_vigenere(text, key):
    text = text.upper().replace(" ", "")
    key = key.upper()
    result = ""
    for i in range(len(text)):
        c = ord(text[i]) - 65
        k = ord(key[i % len(key)]) - 65
        result += chr((c - k) % 26 + 65)
    return result

# ==========================================
# 3. Autokey Cipher
# ==========================================
def encrypt_autokey(text, key):
    text = text.upper().replace(" ", "")
    key = key.upper()
    full_key = (key + text)[:len(text)]
    result = ""
    for i in range(len(text)):
        p = ord(text[i]) - 65
        k = ord(full_key[i]) - 65
        result += chr((p + k) % 26 + 65)
    return result

def decrypt_autokey(text, key):
    text = text.upper().replace(" ", "")
    key = key.upper()
    result = ""
    key_stream = list(key)
    for i in range(len(text)):
        c = ord(text[i]) - 65
        k = ord(key_stream[i]) - 65
        p = (c - k) % 26
        result += chr(p + 65)
        key_stream.append(chr(p + 65))
    return result

# ==========================================
# 4. Playfair Cipher implementationed by eman
# ==========================================
def generate_playfair_matrix(key):
    key = key.upper().replace("J", "I")
    matrix, seen = [], set()
    for char in key:
        if char not in seen and char.isalpha():
            seen.add(char)
            matrix.append(char)
    for char in "ABCDEFGHIKLMNOPQRSTUVWXYZ":
        if char not in seen:
            matrix.append(char)
    return [matrix[i:i+5] for i in range(0, 25, 5)]

def find_pos(matrix, char):
    for r, row in enumerate(matrix):
        if char in row:
            return r, row.index(char)
    return None

def encrypt_playfair(text, key):
    matrix = generate_playfair_matrix(key)
    text = text.upper().replace("J", "I").replace(" ", "")
    prepared = ""
    i = 0
    while i < len(text):
        a = text[i]
        b = text[i+1] if i+1 < len(text) else 'X'
        if a == b:
            prepared += a + 'X'
            i += 1
        else:
            prepared += a + b
            i += 2
    if len(prepared) % 2 != 0:
        prepared += 'X'
    result = ""
    for i in range(0, len(prepared), 2):
        r1, c1 = find_pos(matrix, prepared[i])
        r2, c2 = find_pos(matrix, prepared[i+1])
        if r1 == r2:
            result += matrix[r1][(c1+1)%5] + matrix[r2][(c2+1)%5]
        elif c1 == c2:
            result += matrix[(r1+1)%5][c1] + matrix[(r2+1)%5][c2]
        else:
            result += matrix[r1][c2] + matrix[r2][c1]
    return result

def decrypt_playfair(text, key):
    matrix = generate_playfair_matrix(key)
    text = text.upper().replace("J", "I").replace(" ", "")
    result = ""
    for i in range(0, len(text), 2):
        r1, c1 = find_pos(matrix, text[i])
        r2, c2 = find_pos(matrix, text[i+1])
        if r1 == r2:
            result += matrix[r1][(c1-1)%5] + matrix[r2][(c2-1)%5]
        elif c1 == c2:
            result += matrix[(r1-1)%5][c1] + matrix[(r2-1)%5][c2]
        else:
            result += matrix[r1][c2] + matrix[r2][c1]
    return result

# ==========================================
# Clean Playfair Padding - implemented by eman
# ==========================================
def clean_playfair_padding(text):
    result = ""
    i = 0
    while i < len(text):
        if i + 1 < len(text) and text[i] == text[i+1] and text[i+1] == 'X':
            result += text[i]
            i += 2
        else:
            result += text[i]
            i += 1
    if result.endswith('X'):
        result = result[:-1]
    return result
