#!/usr/bin/env python3
import wave
import numpy as np
from scipy.signal import spectrogram

def decode_spectrogram_text():
    # Read audio
    with wave.open('myflag.wav', 'rb') as wav_file:
        frames = wav_file.getnframes()
        audio_data = wav_file.readframes(frames)
        sample_rate = wav_file.getframerate()
    
    audio_array = np.frombuffer(audio_data, dtype=np.int16).astype(float)
    
    # Generate spectrogram
    f, t, Sxx = spectrogram(audio_array, sample_rate, nperseg=256, noverlap=128)
    
    # Focus on frequency range where text appears (5000-6000 Hz based on image)
    freq_min, freq_max = 5000, 6000
    freq_indices = np.where((f >= freq_min) & (f <= freq_max))[0]
    
    # Extract the relevant frequency band
    text_band = Sxx[freq_indices, :]
    
    print(f"Analyzing frequency band {freq_min}-{freq_max} Hz")
    print(f"Spectrogram shape: {text_band.shape}")
    
    # Look for ON/OFF patterns in the spectrogram (text pixels)
    # Threshold to detect "lit" pixels
    threshold = np.mean(text_band) + 2 * np.std(text_band)
    binary_spectro = (text_band > threshold).astype(int)
    
    # The text might be encoded row by row
    # Try reading each frequency row as bits
    print("\n=== Attempting to read text from spectrogram ===")
    
    for row_idx in range(binary_spectro.shape[0]):
        row = binary_spectro[row_idx, :]
        # Look for consecutive ON pixels that might form characters
        if np.sum(row) > 5:  # Row has enough "lit" pixels
            freq = f[freq_indices[row_idx]]
            print(f"Freq {freq:.0f} Hz: {''.join(['█' if p else ' ' for p in row[:100]])}")
    
    # Alternative: Try OCR-like approach on the visual pattern
    # The flag might be literally visible in the spectrogram
    print("\n=== Manual inspection hint ===")
    print("Look at the spectrogram image - the flag might be visually readable!")
    print("The horizontal bands at 5000-6000 Hz should form text characters.")
    
    # Try another approach: each frequency represents a character position
    # and ON times represent which characters to include
    print("\n=== Frequency-to-Character mapping ===")
    
    # For each time slice, find which frequency has maximum energy
    for time_idx in range(0, text_band.shape[1], 10):  # Sample every 10th time slice
        freq_profile = text_band[:, time_idx]
        if np.max(freq_profile) > threshold:
            max_freq_idx = np.argmax(freq_profile)
            freq_val = f[freq_indices[max_freq_idx]]
            
            # Try converting frequency to ASCII
            ascii_candidates = [
                int(freq_val) % 256,
                int(freq_val - 5000),
                int(freq_val - 5300),
                int((freq_val - 5000) / 2),
            ]
            
            for candidate in ascii_candidates:
                if 32 <= candidate <= 126:
                    print(f"Time {time_idx}: {freq_val:.0f} Hz -> '{chr(candidate)}'", end=" ")
                    break
        
    print()

if __name__ == "__main__":
    decode_spectrogram_text()
