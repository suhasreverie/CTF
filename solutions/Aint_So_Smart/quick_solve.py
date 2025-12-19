#!/usr/bin/env python3
import pub
import ct

# Key insight: If we can compute k such that Q = k*G, then k = m*r
# Then we try to find small m values where (k/m) gives us a 128-bit prime r

# Since m is the flag (small), we can brute force m and check if k/m is 128-bit prime

p = pub.p
a = pub.a  
b = pub.b
G = pub.G
P = ct.P
Q = ct.Q

print("Trying alternative attack: Smart brute force on small m values")
print("Flag is ASCII text, so m is relatively small (< 2^320)")

# The flag format is likely "0x1337{...}"
# Let's estimate: 30-50 characters = 240-400 bits

# Convert to try common flag patterns
patterns = [
    "0x1337{",
    "flag{",
    "CTF{",
]

print("\nTrying to find the flag by testing message structure...")

# Method: Since Q = m*P, if we know part of m, we can narrow the search
# Let's assume flag starts with "0x1337{" and ends with "}"

# Try building the flag character by character
# This is still a discrete log problem but with much smaller search space

# Actually, let me try one more thing - check if r is leaked somehow
# or if there's a pattern in P that reveals r

print(f"\nP = {P}")
print(f"Q = {Q}")
print(f"G = {G}")

# Check: Can we use Kangaroo algorithm with smaller bounds?
# Flag is ~40 bytes = 320 bits, much smaller than 512-bit curve order

print("\nLet SageMath run in background, but trying parallel approach...")
print("Recommendation: Use Pollard's kangaroo with bounds [2^240, 2^400]")
