#!/usr/bin/env python3
from hashlib import sha256

# Import the challenge data
import pub
import ct

p = pub.p
a = pub.a
b = pub.b
G = pub.G

P = ct.P
Q = ct.Q

def mod_inv(k, p):
    """Modular inverse"""
    return pow(k, -1, p)

def point_add(P, Q):
    """Add two points on the elliptic curve"""
    if P is None:
        return Q
    if Q is None:
        return P
    
    x1, y1 = P
    x2, y2 = Q
    
    if x1 == x2 and (y1 + y2) % p == 0:
        return None
    
    if P == Q:
        s = ((3 * x1**2 + a) * mod_inv(2 * y1, p)) % p
    else:
        s = ((y2 - y1) * mod_inv(x2 - x1, p)) % p
    
    x3 = (s**2 - x1 - x2) % p
    y3 = (s * (x1 - x3) - y1) % p
    
    return (x3, y3)

def scalar_mult(k, P):
    """Scalar multiplication on elliptic curve"""
    R = None
    Q = P
    
    while k > 0:
        if k % 2 == 1:
            R = point_add(R, Q)
        Q = point_add(Q, Q)
        k //= 2
    
    return R

def int_to_string(n) -> str:
    """Convert integer to string"""
    if n == 0:
        return ""
    byte_len = (n.bit_length() + 7) // 8
    b = n.to_bytes(byte_len, byteorder='big')
    return b.decode('utf-8', errors='ignore')

print("="*70)
print("Solving 'Ain't So Smart' ECC Challenge")
print("="*70)

# The key insight: Q = m * P, so we need to find m
# This is the discrete logarithm problem on the elliptic curve

# Since r is only 128 bits, we can try to brute force or use Baby-step Giant-step
# But first, let's try a simpler approach

# Method 1: Check if there's a simple relationship
print("\nAttempt 1: Checking for simple scalar relationship...")

# Try small values of m
for m_test in range(2, 1000):
    test_Q = scalar_mult(m_test, P)
    if test_Q == Q:
        print(f"Found m = {m_test}!")
        flag = int_to_string(m_test)
        print(f"FLAG: {flag}")
        exit(0)

print("Simple brute force didn't work...")

# Method 2: Since r is 128-bit, try Baby-step Giant-step algorithm
print("\nAttempt 2: Baby-step Giant-step algorithm...")

import math

# For BSGS, we need an upper bound on m
# Let's assume m is roughly the size of a typical flag (< 2^256)
max_m = 2**40  # Start with reasonable bound

def baby_step_giant_step(P, Q, max_val):
    """
    Solve Q = m*P for m using Baby-step Giant-step
    """
    n = int(math.sqrt(max_val)) + 1
    
    # Baby step: compute table[j*P] = j for j = 0,1,...,n
    print(f"Computing baby steps (n={n})...")
    baby_steps = {}
    current = None  # Identity element
    
    for j in range(n):
        if j % 10000 == 0:
            print(f"  Progress: {j}/{n}")
        if current not in baby_steps:
            baby_steps[current] = j
        current = point_add(current, P)
    
    # Giant step: compute Q - i*n*P for i = 0,1,...,n
    print("Computing giant steps...")
    nP = scalar_mult(n, P)
    current = Q
    
    for i in range(n):
        if i % 10000 == 0:
            print(f"  Progress: {i}/{n}")
        if current in baby_steps:
            m = i * n + baby_steps[current]
            return m
        current = point_add(current, point_add(nP, nP))  # Subtract nP
    
    return None

# Try BSGS with a reasonable bound
m = baby_step_giant_step(P, Q, max_m)

if m is not None:
    print(f"\n🚩 Found m = {m}")
    flag = int_to_string(m)
    print(f"FLAG: {flag}")
else:
    print("\n❌ Could not find m within the search space")
    print("Try increasing max_m or using SageMath for more advanced algorithms")
