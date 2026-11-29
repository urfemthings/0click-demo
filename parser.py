import sys

def baca_gambar(nama_file):
    with open(nama_file, 'rb') as f:
        data = f.read()
    
    panjang = data[4] 
    print(f"Panjang yang dibaca: {panjang} dari file {nama_file}")
    isi = data[5 : 5 + panjang]
    print(f"Berhasil baca: {isi}")
    return True

# Kalo dikasih nama file dari fuzz.py, pake itu. Kalo engga, pake test.jpg
nama = sys.argv[1] if len(sys.argv) > 1 else "test.jpg"
baca_gambar(nama)
