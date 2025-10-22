def normalize_key(key):
    """Membersihkan dan mengkapitalisasi kata kunci."""
    # Pastikan kunci hanya terdiri dari huruf dan diubah menjadi huruf besar
    return ''.join(filter(str.isalpha, key)).upper()

def vigenere_encrypt(plaintext, key):
    """
    Mengenkripsi teks menggunakan Vigenère Cipher.
    """
    ciphertext = ""
    normalized_key = normalize_key(key)
    key_length = len(normalized_key)
    key_index = 0

    for char in plaintext:
        if char.isalpha():
            # Tentukan base (A atau a)
            start_char = 'A' if char.isupper() else 'a'
            
            # Dapatkan nilai pergeseran dari kunci (0-25)
            # Contoh: 'B' -> 1, 'C' -> 2
            shift = ord(normalized_key[key_index % key_length]) - ord('A')
            
            # Hitung posisi karakter asli (0-25)
            char_index = ord(char) - ord(start_char)
            
            # Lakukan enkripsi (C = P + K) mod 26
            new_index = (char_index + shift) % 26
            
            # Konversi kembali ke karakter
            new_char = chr(new_index + ord(start_char))
            ciphertext += new_char
            
            # Pindah ke karakter kunci berikutnya HANYA jika karakter dienkripsi
            key_index += 1
        else:
            # Karakter non-alfabet dibiarkan
            ciphertext += char
            
    return ciphertext

def vigenere_decrypt(ciphertext, key):
    """
    Mendekripsi teks menggunakan Vigenère Cipher.
    """
    plaintext = ""
    normalized_key = normalize_key(key)
    key_length = len(normalized_key)
    key_index = 0

    for char in ciphertext:
        if char.isalpha():
            start_char = 'A' if char.isupper() else 'a'
            
            # Dapatkan nilai pergeseran dari kunci (0-25)
            shift = ord(normalized_key[key_index % key_length]) - ord('A')
            
            # Hitung posisi karakter terenkripsi (0-25)
            char_index = ord(char) - ord(start_char)
            
            # Lakukan dekripsi (P = C - K) mod 26
            # Tambahkan 26 sebelum modulo untuk memastikan hasil selalu positif
            new_index = (char_index - shift + 26) % 26
            
            # Konversi kembali ke karakter
            new_char = chr(new_index + ord(start_char))
            plaintext += new_char
            
            # Pindah ke karakter kunci berikutnya HANYA jika karakter didekripsi
            key_index += 1
        else:
            plaintext += char
            
    return plaintext

# ----------------------------------------------------------------------

def vigenere_cipher_system():
    """
    Fungsi utama untuk menjalankan sistem Vigenère Cipher interaktif.
    """
    print("===============================================")
    print("  SISTEM VIGENÈRE CIPHER (ENKRIPSI & DEKRIPSI) ")
    print("===============================================")

    while True:
        try:
            # 1. Pilih Mode Operasi
            mode = input("Pilih mode (enkripsi/dekripsi) atau ketik 'keluar': ").lower()

            if mode == 'keluar':
                print("Terima kasih, sistem dihentikan.")
                break
            elif mode not in ('enkripsi', 'dekripsi'):
                print("⚠️ Pilihan tidak valid. Silakan masukkan 'enkripsi' atau 'dekripsi'.")
                continue

            # 2. Input Teks
            text = input(f"Masukkan teks yang akan di{mode}: ")

            # 3. Input Kata Kunci
            key = input("Masukkan kata kunci (hanya huruf): ")
            
            if not normalize_key(key):
                 print("⚠️ Kata kunci tidak boleh kosong dan harus mengandung setidaknya satu huruf.")
                 continue

            # 4. Proses dan Tampilkan Hasil
            if mode == 'enkripsi':
                result = vigenere_encrypt(text, key)
                print("\n✅ Teks Terenkripsi (Ciphertext):", result)
            elif mode == 'dekripsi':
                result = vigenere_decrypt(text, key)
                print("\n✅ Teks Terdekripsi (Plaintext):", result)
            
            print("\n----------------------------------------------\n")

        except Exception as e:
            print(f"❌ Terjadi kesalahan: {e}")
            print("\n----------------------------------------------\n")

# Jalankan Sistem
if __name__ == "__main__":
    vigenere_cipher_system()