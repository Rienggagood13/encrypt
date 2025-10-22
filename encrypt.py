# --- FUNGSI CAESAR CIPHER ---
def caesar_cipher(text, shift, mode='encrypt'):
    """
    Fungsi umum untuk enkripsi/dekripsi Caesar Cipher.
    Mode 'encrypt' atau 'decrypt'.
    """
    result = ""
    if mode == 'decrypt':
        shift = 26 - shift # Mengubah pergeseran untuk dekripsi

    for char in text:
        if char.isalpha():
            start_char = 'A' if char.isupper() else 'a'
            char_index = ord(char) - ord(start_char)
            new_index = (char_index + shift) % 26
            new_char = chr(new_index + ord(start_char))
            result += new_char
        else:
            result += char
    return result

# --- FUNGSI VIGENÈRE CIPHER ---
def normalize_key(key):
    """Membersihkan dan mengkapitalisasi kata kunci."""
    return ''.join(filter(str.isalpha, key)).upper()

def vigenere_cipher(text, key, mode='encrypt'):
    """
    Fungsi umum untuk enkripsi/dekripsi Vigenère Cipher.
    Mode 'encrypt' atau 'decrypt'.
    """
    normalized_key = normalize_key(key)
    if not normalized_key:
        return text # Kembalikan teks asli jika kunci kosong

    key_length = len(normalized_key)
    key_index = 0
    result = ""

    for char in text:
        if char.isalpha():
            start_char = 'A' if char.isupper() else 'a'
            shift = ord(normalized_key[key_index % key_length]) - ord('A')

            char_index = ord(char) - ord(start_char)

            if mode == 'encrypt':
                new_index = (char_index + shift) % 26
            else: # Decrypt
                new_index = (char_index - shift + 26) % 26
            
            new_char = chr(new_index + ord(start_char))
            result += new_char
            key_index += 1
        else:
            result += char
            
    return result

# ----------------------------------------------------------------------

# --- SISTEM UTAMA INTERAKTIF ---
def main_cipher_system():
    print("==============================================")
    print(" SISTEM ENKRIPSI CAESAR & VIGENÈRE INTERAKTIF ")
    print("==============================================")

    while True:
        # 1. Pilih Metode
        method = input("Pilih metode (1: Caesar, 2: Vigenère, 'keluar'): ").lower()

        if method == 'keluar':
            print("Sistem dihentikan. Sampai jumpa!")
            break
        
        if method not in ('1', '2'):
            print("⚠️ Pilihan metode tidak valid. Silakan masukkan 1, 2, atau 'keluar'.\n")
            continue

        # 2. Pilih Operasi
        mode = input("Pilih operasi (enkripsi/dekripsi): ").lower()
        if mode not in ('enkripsi', 'dekripsi'):
            print("⚠️ Operasi tidak valid. Harus 'enkripsi' atau 'dekripsi'.\n")
            continue

        # 3. Input Teks
        text = input("Masukkan teks: ")
        result = ""

        # 4. Proses Berdasarkan Metode
        if method == '1': # Caesar
            try:
                shift = int(input("Masukkan kunci pergeseran (angka 1-25): "))
                if not (1 <= shift <= 25):
                    raise ValueError
                
                result = caesar_cipher(text, shift, mode)
                print(f"\n✅ Hasil {mode} Caesar: {result}")
                
            except ValueError:
                print("❌ Kunci pergeseran harus berupa angka antara 1 dan 25.\n")
                continue

        elif method == '2': # Vigenère
            key = input("Masukkan kata kunci (hanya huruf): ")
            if not normalize_key(key):
                 print("❌ Kata kunci tidak boleh kosong atau tanpa huruf.\n")
                 continue
            
            result = vigenere_cipher(text, key, mode)
            print(f"\n✅ Hasil {mode} Vigenère (Kunci: {normalize_key(key)}): {result}")
            
        print("\n----------------------------------------------\n")

# Jalankan Sistem
if __name__ == "__main__":
    main_cipher_system()