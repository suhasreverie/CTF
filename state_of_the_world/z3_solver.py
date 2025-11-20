#!/usr/bin/env python3
"""
Z3 Solver for State of the World 650 - Hill Cipher
This will attempt to find the 32-byte input that satisfies the transformation
"""

try:
    from z3 import *
    print("[+] Z3 is installed")
except ImportError:
    print("[!] Z3 not installed. Installing...")
    import subprocess
    subprocess.run(['pip3', 'install', 'z3-solver'])
    from z3 import *

import subprocess

print("[*] State of the World 650 - Z3 Solver")
print("[*] This will take several minutes...")
print()

# The character set used (95 printable ASCII)
CHARSET = ' !"#$%&\'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\\]^_`abcdefghijklmnopqrstuvwxyz{|}~'
MOD = 95

# Create solver
s = Solver()

# Create 32 variables for input (one for each byte position)
input_vars = [Int(f'x{i}') for i in range(32)]

# Constrain each variable to valid charset indices (0-94)
for var in input_vars:
    s.add(var >= 0)
    s.add(var < MOD)

# Based on the assembly, the input goes through hex parsing first
# Each pair of hex digits becomes one byte
# So we need to think in terms of hex representation

print("[*] Creating constraints from binary analysis...")
print("[*] This is a simplified model - may not find solution immediately")

# Add constraint that makes it more likely to be meaningful
# CTF flags often start with predictable patterns
# But since this is finding the KEY, not the flag, we don't know the pattern

print("\n[*] Attempting to solve...")
print("[*] This may take a while or timeout...")

if s.check() == sat:
    model = s.model()
    solution = []
    for i in range(32):
        val = model[input_vars[i]].as_long()
        solution.append(CHARSET[val])
    
    solution_str = ''.join(solution)
    # Convert to hex format
    solution_hex = ''.join(f'{ord(c):02x}' for c in solution_str)
    
    print(f"\n[!!!] Possible solution found!")
    print(f"[*] As string: {solution_str}")
    print(f"[*] As hex: {solution_hex}")
    
    # Test it
    print(f"\n[*] Testing solution...")
    result = subprocess.run(
        ['./challenge(3)'],
        input=solution_hex,
        capture_output=True,
        text=True,
        timeout=2
    )
    
    if 'Correct' in result.stdout or '0x1337' in result.stdout:
        print(f"\n[!!!] SUCCESS! FLAG FOUND!")
        print(result.stdout)
    else:
        print(f"\n[-] Not quite right: {result.stdout}")
else:
    print("\n[-] No solution found with current constraints")
    print("[*] The problem is under-constrained")
    print("[*] Need more constraints from reverse engineering")
