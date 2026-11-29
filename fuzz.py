import subprocess

for i in [10, 50, 100, 255]:
    print(f"\n--- Coba panjang palsu: {i} ---")
    with open("racun.jpg", "wb") as f:
        f.write(b"ABCD" + bytes([i]) + b"A" * 10)
    
    result = subprocess.run(["python3", "parser.py", "racun.jpg"], capture_output=True, text=True)
    print(result.stdout)
    print(result.stderr)
