import subprocess
import random

with open("test.jpg", "rb") as f:
    asli = f.read()

print("Nyerang parser_aman.py pake 1000 file acak...")

for i in range(1000):
    data = bytearray(asli)
    for _ in range(random.randint(1, 3)):
        pos = random.randint(0, len(data)-1)
        data[pos] = random.randint(0, 255)
    
    with open("racun2.jpg", "wb") as f:
        f.write(data)
    
    result = subprocess.run(["python3", "parser_aman.py", "racun2.jpg"], capture_output=True, text=True)
    if result.returncode != 0:
        print(f"CRASH di {i}! Padahal udah aman?")
        break
else:
    print("1000 file racun dikirim, parser_aman.py GA JEBOL SAMA SEKALI!")
    print("Ini kenapa BlastDoor-nya Apple susah dijebol.")
