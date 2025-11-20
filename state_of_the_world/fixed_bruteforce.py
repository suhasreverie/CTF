#!/usr/bin/env python3
import subprocess

# Create all 32-character candidates from the charset
charset = ' !"#$%&\'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\\]^_`abcdefghijklmnopqrstuvwxyz{|}~'

candidates = []

# Add specific guesses
candidates.append(' !"#$%&\'()*+,-./0123456789:;<=>?')  # First 32 of charset
candidates.append('State of the World 650          ')  # Padded to 32
candidates.append('Gilbert Strang                  ')  # Padded to 32
candidates.append('0123456789:;<=>?@ABCDEFGHIJKLMNO')
candidates.append('Sesky                           ')

# Generate all 32-character sliding windows from charset
for i in range(len(charset) - 31):
    candidates.append(charset[i:i+32])

print(f'[*] Testing {len(candidates)} candidates...')

for idx, candidate in enumerate(candidates):
    if len(candidate) != 32:
        continue
    
    if idx % 10 == 0:
        print(f'[*] Progress: {idx}/{len(candidates)}')
    
    try:
        result = subprocess.run(
            ['./challenge(3)'],
            input=candidate,
            capture_output=True,
            text=True,
            timeout=1
        )
        
        output = result.stdout + result.stderr
        if 'Correct' in output:
            print(f'\n[!!!] KEY FOUND: {repr(candidate)}')
            print(f'[!!!] Output:\n{output}')
            with open('found_key.txt', 'w') as f:
                f.write(candidate)
            break
    except Exception as e:
        pass

print('\n[*] Done!')
