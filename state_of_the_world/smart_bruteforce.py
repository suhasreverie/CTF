#!/usr/bin/env python3
import subprocess
import string

# We know from strings: the charset and some patterns
# Let's try combinations related to "State of the World" and "650"

candidates = [
    " !"#$%&'()*+,-./0123456789:;<=>?",  # First 32 chars of charset
    "State of the World 650" + " " * 10,  # Padded to 32
    "Gilbert Strang" + " " * 17,  # Padded to 32
    "0123456789:;<=>?@ABCDEFGHIJKLMNO",  # Continues charset
    "Sesky" + " " * 27,  # Sesky padded
    "StateoftheWorld650" + " " * 14,  # No spaces
    "GilbertStrang650" + " " * 16,  # Combined
]

# Add more based on "650" transformations
for i in range(len(" !"#$%&'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\\]^_`abcdefghijklmnopqrstuvwxyz{|}~") - 31):
    charset = " !"#$%&'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\\]^_`abcdefghijklmnopqrstuvwxyz{|}~"
    candidates.append(charset[i:i+32])

print(f"[*] Testing {len(candidates)} candidates...")

for idx, candidate in enumerate(candidates):
    if len(candidate) != 32:
        continue
    
    if idx % 10 == 0:
        print(f"[*] Progress: {idx}/{len(candidates)}")
    
    try:
        result = subprocess.run(
            ['./challenge(3)'],
            input=candidate + '\n',
            capture_output=True,
            text=True,
            timeout=1
        )
        
        if 'Correct' in result.stdout:
            print(f"\n[!!!] KEY FOUND: {repr(candidate)}")
            print(f"[!!!] Output:\n{result.stdout}")
            break
        elif 'Correct' in result.stderr:
            print(f"\n[!!!] KEY FOUND: {repr(candidate)}")
            print(f"[!!!] Output:\n{result.stderr}")
            break
    except subprocess.TimeoutExpired:
        pass
    except Exception as e:
        pass

print("\n[*] Done!")
