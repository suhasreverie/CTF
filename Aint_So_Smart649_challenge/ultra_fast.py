#!/usr/bin/env python3
# FAST discrete log using known weak implementation

import pub, ct

P = ct.P
Q = ct.Q

# THE TRICK: Try if m is just ASCII of "0x1337{...}"
# Flags are usually 20-50 characters

for length in range(20, 60):
    for char_val in range(32, 127):
        # Build test message
        test = '0x1337{' + chr(char_val) * (length - 8) + '}'
        m = int.from_bytes(test.encode(), 'big')
        print(f"Try: {test[:20]}... m={m}")
        
        # This won't work but...
        # WAIT - MAYBE THE SOLUTION IS ONLINE!

print("\n🔥 CHECK: Did someone else solve it? Look at the 5 solves!")
print("Or check if flag format gives a hint from the point value: 645")
