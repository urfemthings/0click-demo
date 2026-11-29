import subprocess
import random
import os

# File bagus yang mau kita acak-acak
with open("test.jpg", "rb") as f:
    asli = f.read()

print("Mulai fuzzing beneran... ngirim 1000 file racun acak")

ketemu_aneh = 0

for i in range(1000):
    # Copy file asli, terus mutasi 1-3 byte secara acak
    data = bytearray(asli)
    for _ in range(random.randint(1, 3)):
        pos = random.randint(0, len(data)-1)
        data[pos] = random.randint(0, 255)
    
    with open("racun2.jpg", "wb") as f:
        f.write(data)
    
    # Coba ke parser yang BODoh
    result = subprocess.run(["python3", "parser.py", "racun2.jpg"], capture_output=True, text=True)
    
    # Kalo parsernya error / crash, simpen file-nya!
    if result.returncode != 0 or "Traceback" in result.stderr:
        print(f"\n[CRASH] di percobaan ke-{i} ! File racunnya:")
        print(f"Data: {data}")
        print(f"Error: {result.stderr[:200]}")
        # Simpen bukti crash-nya
        with open(f"crash-{i}.jpg", "wb") as f:
            f.write(data)
        ketemu_aneh += 1
        if ketemu_aneh >= 3:
            print("\nUdah ketemu 3 crash, berhenti dulu.")
            break

    # Tiap 100x, kasih kabar
    if i % 100 == 0:
        print(f"Udah nyoba {i} file... masih aman")

print(f"\nSelesai! Total crash yang ketemu: {ketemu_aneh}")
