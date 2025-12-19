#!/usr/bin/env python3
from PIL import Image
import numpy as np

# Load image
img = Image.open('ultra_high_res.png')
pixels = np.array(img)

# Convert to grayscale if needed
if len(pixels.shape) == 3:
    brightness = np.mean(pixels, axis=2)
else:
    brightness = pixels

# Find the signal region (rows with high brightness)
signal_threshold = np.mean(brightness) + 1.5 * np.std(brightness)
signal_rows = np.where(np.max(brightness, axis=1) > signal_threshold)[0]

print(f"Found {len(signal_rows)} signal rows")
print(f"Signal rows range: {signal_rows[0]} to {signal_rows[-1]}")

# Extract the main signal region (middle of the band)
# The text should be in a specific subset of rows
start_row = signal_rows[len(signal_rows)//3]  # Skip first third
end_row = signal_rows[2*len(signal_rows)//3]  # Take middle section

print(f"\nExtracting text from rows {start_row} to {end_row}")
print("="*80)

# Combine rows to form the complete text image
for row in range(start_row, min(start_row + 10, end_row)):  # Show first 10 rows
    row_data = brightness[row, :]
    # Threshold
    threshold = np.mean(row_data) + 0.5 * np.std(row_data)
    binary = (row_data > threshold).astype(int)
    
    # Print as visual with smaller representation
    pattern = ''.join(['█' if b else ' ' for b in binary[::2]])  # Every 2nd pixel
    if np.sum(binary) > 10:  # Only show rows with significant signal
        print(pattern)

print("="*80)
print("\nThe flag should be readable in the pattern above!")
print("Look for the text '0x1337{...}' in the blocks")

# Try to isolate just the text portion (middle time range)
time_start = len(row_data) // 3
time_end = 2 * len(row_data) // 3

print(f"\n Zooming into middle section (columns {time_start} to {time_end}):")
print("="*80)

for row in range(start_row, min(start_row + 15, end_row)):
    row_data = brightness[row, time_start:time_end]
    threshold = np.mean(row_data) + 0.5 * np.std(row_data)
    binary = (row_data > threshold).astype(int)
    
    pattern = ''.join(['█' if b else ' ' for b in binary])
    if np.sum(binary) > 5:
        print(pattern[:150])  # First 150 characters
