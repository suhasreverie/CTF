#!/usr/bin/env python3

# From the earlier output, we have these dominant frequencies sorted:
frequencies = [5380, 5382, 5384, 5387, 5389, 5392, 5397, 5399, 5402, 5403, 5406, 5407, 5410, 5412, 5414, 5418, 5419, 5420, 5421, 5423, 5424, 5425, 5427, 5429, 5431, 5433, 5435, 5436, 5437, 5439, 5442, 5444, 5445, 5446, 5448, 5450, 5452, 5454, 5455, 5457, 5458, 5460, 5462, 5463, 5466, 5468, 5469, 5471, 5473, 5474, 5476, 5478, 5481, 5483, 5484, 5485, 5487, 5488, 5489, 5491, 5492, 5494, 5497, 5498, 5500, 5502, 5504, 5506, 5508, 5510, 5511, 5512, 5514, 5516, 5518, 5519, 5521, 5523, 5526, 5528, 5529, 5531, 5533, 5534, 5536, 5537, 5538, 5540, 5542, 5543, 5545, 5547, 5548, 5552, 5554, 5555, 5556, 5558, 5559, 5563, 5565, 5567, 5571, 5573, 5576, 5578, 5579, 5582, 5583, 5585, 5586, 5588, 5590, 5593, 5594, 5597, 5599, 5601, 5605]

print("=== Method 1: Direct frequency to ASCII (mod 256) ===")
result1 = ''.join(chr(f % 256) for f in frequencies if 32 <= f % 256 <= 126)
print(result1)
if '0x1337' in result1 or 'flag' in result1.lower():
    print(f"🚩 FOUND: {result1}")

print("\n=== Method 2: Frequency // 10 to ASCII ===")  
result2 = ''.join(chr((f // 10) % 256) for f in frequencies if 32 <= (f // 10) % 256 <= 126)
print(result2)
if '0x1337' in result2 or 'flag' in result2.lower():
    print(f"🚩 FOUND: {result2}")

print("\n=== Method 3: (Frequency - 5000) to ASCII ===")
result3 = ''.join(chr(f - 5000) for f in frequencies if 32 <= f - 5000 <= 126)
print(result3)
if '0x1337' in result3 or 'flag' in result3.lower():
    print(f"🚩 FOUND: {result3}")

print("\n=== Method 4: (Frequency - 5300) to ASCII ===")
result4 = ''.join(chr(f - 5300) for f in frequencies if 32 <= f - 5300 <= 126)
print(result4)
if '0x1337' in result4 or 'flag' in result4.lower():
    print(f"🚩 FOUND: {result4}")

print("\n=== Method 5: Rounding frequencies and mapping ===")
# Round to nearest 5 Hz and map
rounded_freqs = [round(f / 5) * 5 for f in frequencies]
unique_freqs = sorted(set(rounded_freqs))
print(f"Unique rounded frequencies: {unique_freqs[:20]}...")

# Try different base offsets
for base in [5300, 5350, 5400]:
    result = ''.join(chr(f - base) for f in unique_freqs if 32 <= f - base <= 126)
    if len(result) > 5:
        print(f"Base {base}: {result[:50]}")
        if '0x1337' in result:
            print(f"🚩 FOUND with base {base}: {result}")
