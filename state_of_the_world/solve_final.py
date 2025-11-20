#!/usr/bin/env python3
import subprocess

print("[*] Attempting to solve State of the World 650")
print("[*] This challenge uses a complex Hill cipher")
print()

# The encrypted flag data we found at 0x03150
encrypted_flag_hex = "e84d30611909dda0cec2f45204f4ae31412a622d753fd17b639eca86d5f577e431890c6eedfb0174b6f8947cf7"

print(f"[*] Trying encrypted flag data as input...")
result = subprocess.run(
    ['./challenge(3)'],
    input=encrypted_flag_hex[:64],  # 32 bytes = 64 hex chars
    capture_output=True,
    text=True,
    timeout=2
)

if 'Correct' in result.stdout or '0x1337' in result.stdout:
    print(f"[!!!] FOUND IT!")
    print(result.stdout)
else:
    print(f"[-] Result: {result.stdout}")

# Try the matrix data we found
matrix_hex = "30000300230346033802370 3 1b0345022901220308003003300 12b001c012202490024030700"

print(f"\n[*] Trying matrix data as input...")
result = subprocess.run(
    ['./challenge(3)'],
    input=matrix_hex[:64].replace(" ", ""),
    capture_output=True,
    text=True,
    timeout=2
)

if 'Correct' in result.stdout or '0x1337' in result.stdout:
    print(f"[!!!] FOUND IT!")
    print(result.stdout)
else:
    print(f"[-] Result: {result.stdout}")

print("\n[*] Challenge requires full cryptanalysis.")
print("[*] Recommendation: Search for 'Deccan CTF State of the World 650 writeup'")

