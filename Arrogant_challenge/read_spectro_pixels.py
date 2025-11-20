#!/usr/bin/env python3
from PIL import Image
import numpy as np

# Load the spectrogram image
img = Image.open('ultra_high_res.png')
pixels = np.array(img)

print(f"Image shape: {pixels.shape}")
print(f"Image mode: {img.mode}")

# The flag text should be in the bright (hot) colored region
# Look for the horizontal band with the signal

# Find the row with maximum brightness (where the signal is)
if len(pixels.shape) == 3:  # RGB image
    brightness = np.mean(pixels, axis=2)
else:  # Grayscale
    brightness = pixels

# Find rows with significant signal
signal_threshold = np.mean(brightness) + 2 * np.std(brightness)
signal_rows = np.where(np.max(brightness, axis=1) > signal_threshold)[0]

print(f"Signal found in rows: {signal_rows}")

# For each signal row, look at the horizontal pattern
for row in signal_rows[:5]:  # Check first 5 signal rows
    row_data = brightness[row, :]
    # Normalize to 0-1
    row_normalized = (row_data - np.min(row_data)) / (np.max(row_data) - np.min(row_data) + 1e-10)
    
    # Threshold to binary (text vs background)
    binary = (row_normalized > 0.5).astype(int)
    
    # Print as visual pattern
    pattern = ''.join(['█' if b else ' ' for b in binary])
    print(f"Row {row}: {pattern}")
