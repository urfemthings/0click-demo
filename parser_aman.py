import sys

def baca_gambar_aman(nama_file):
    with open(nama_file, 'rb') as f:
        data = f.read()
    
    panjang = data[4]
    print(f"Panjang yang diminta: {panjang}, tapi file asli cuma: {len(data)-5} byte")
    
    # INI OBATNYA: CEK DULU SEBELUM PERCAYA!
    if panjang > len(data) - 5:
        print("DITOLAK! Ini file racun, panjangnya ngaco. Gue tolak baca!")
        return False
    
    isi = data[5 : 5 + panjang]
    print(f"Aman, berhasil baca: {isi}")
    return True

nama = sys.argv[1] if len(sys.argv) > 1 else "test.jpg"
baca_gambar_aman(nama)
