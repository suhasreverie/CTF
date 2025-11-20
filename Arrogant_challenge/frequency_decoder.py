#!/usr/bin/env python3
import wave
import numpy as np
from scipy import signal
import matplotlib.pyplot as plt

def decode_frequency_data():
    print("=== Frequency-Based Decoding ===")
    
    # Read audio
    with wave.open('myflag.wav', 'rb') as wav_file:
        frames = wav_file.getnframes()
        audio_data = wav_file.readframes(frames)
        sample_rate = wav_file.getframerate()
    
    audio_array = np.frombuffer(audio_data, dtype=np.int16)
    
    # Focus on the active part (around 3-5 seconds based on spectrogram)
    start_sample = int(3.0 * sample_rate)  # 3 seconds
    end_sample = int(5.0 * sample_rate)    # 5 seconds
    
    active_audio = audio_array[start_sample:end_sample]
    
    print(f"Analyzing {len(active_audio)} samples from the active region")
    
    # Method 1: DTMF Decoding (phone keypad tones)
    print("\n=== DTMF Frequency Analysis ===")
    
    # DTMF frequencies
    dtmf_freqs = {
        (697, 1209): '1', (697, 1336): '2', (697, 1477): '3', (697, 1633): 'A',
        (770, 1209): '4', (770, 1336): '5', (770, 1477): '6', (770, 1633): 'B',
        (852, 1209): '7', (852, 1336): '8', (852, 1477): '9', (852, 1633): 'C',
        (941, 1209): '*', (941, 1336): '0', (941, 1477): '#', (941, 1633): 'D'
    }
    
    # Method 2: Direct frequency analysis
    print("\n=== Direct Frequency Analysis ===")
    
    # Compute FFT of the active region
    fft_result = np.fft.fft(active_audio)
    freqs = np.fft.fftfreq(len(active_audio), 1/sample_rate)
    
    # Get magnitude spectrum
    magnitude = np.abs(fft_result)
    
    # Find dominant frequencies
    # Only look at positive frequencies up to Nyquist
    positive_freqs = freqs[:len(freqs)//2]
    positive_magnitude = magnitude[:len(magnitude)//2]
    
    # Find peaks in the frequency spectrum
    peaks, _ = signal.find_peaks(positive_magnitude, height=np.max(positive_magnitude)*0.1)
    
    print("Dominant frequencies found:")
    dominant_freqs = []
    for peak in peaks:
        freq = positive_freqs[peak]
        if 100 < freq < 10000:  # Reasonable audio frequency range
            dominant_freqs.append(int(freq))
            print(f"  {freq:.1f} Hz (magnitude: {positive_magnitude[peak]:.1f})")
    
    # Method 3: Frequency-to-ASCII conversion
    print(f"\n=== Frequency-to-ASCII Conversion ===")
    
    # Try converting frequencies to ASCII values
    dominant_freqs.sort()
    for freq in dominant_freqs:
        # Try different mappings
        ascii_val1 = freq % 256  # Direct modulo
        ascii_val2 = (freq // 10) % 256  # Divide by 10 first
        ascii_val3 = (freq - 5000) % 256 if freq > 5000 else freq % 256  # Offset from 5000Hz
        
        for i, val in enumerate([ascii_val1, ascii_val2, ascii_val3], 1):
            if 32 <= val <= 126:
                print(f"  {freq} Hz -> Method {i}: {val} = '{chr(val)}'")
    
    # Method 4: Time-domain frequency analysis (sliding window)
    print(f"\n=== Time-Domain Frequency Analysis ===")
    
    # Use shorter time windows to catch frequency changes
    window_size = 1024  # Small window
    decoded_chars = []
    
    for i in range(0, len(active_audio) - window_size, window_size // 2):
        window = active_audio[i:i + window_size]
        
        # FFT of this window
        window_fft = np.fft.fft(window)
        window_freqs = np.fft.fftfreq(len(window), 1/sample_rate)
        window_magnitude = np.abs(window_fft)
        
        # Find dominant frequency in this window
        positive_window_freqs = window_freqs[:len(window_freqs)//2]
        positive_window_magnitude = window_magnitude[:len(window_magnitude)//2]
        
        if len(positive_window_magnitude) > 0:
            max_idx = np.argmax(positive_window_magnitude)
            dominant_freq = positive_window_freqs[max_idx]
            
            if 1000 < dominant_freq < 10000 and positive_window_magnitude[max_idx] > 1000:
                # Try to convert to ASCII
                ascii_candidates = [
                    int(dominant_freq) % 256,
                    int(dominant_freq / 10) % 256,
                    int(dominant_freq - 5000) % 256 if dominant_freq > 5000 else int(dominant_freq) % 256,
                    int(dominant_freq / 100) % 128 + 32  # Map to printable range
                ]
                
                for candidate in ascii_candidates:
                    if 32 <= candidate <= 126:
                        char = chr(candidate)
                        decoded_chars.append(char)
                        print(f"  Window {i//512}: {dominant_freq:.1f} Hz -> {candidate} = '{char}'")
                        break
    
    # Look for flag pattern
    decoded_text = ''.join(decoded_chars)
    print(f"\nDecoded text: {decoded_text}")
    
    if '0x1337' in decoded_text:
        print(f"🚩 FLAG FOUND: {decoded_text}")
    
    # Method 5: Try specific frequency ranges from spectrogram
    print(f"\n=== Spectrogram-guided Analysis ===")
    print("Based on spectrogram, focusing on 5000-6000 Hz range...")
    
    # Filter to 5000-6000 Hz range and analyze
    target_freqs = [f for f in dominant_freqs if 5000 <= f <= 6000]
    print(f"Frequencies in 5000-6000 Hz range: {target_freqs}")
    
    flag_chars = []
    for freq in target_freqs:
        # Multiple conversion attempts
        conversions = [
            freq - 5000,           # Offset from base frequency
            (freq - 5000) // 10,   # Scaled down
            freq % 128,            # Direct modulo 128
            (freq // 10) % 128,    # Scaled modulo
        ]
        
        for conv in conversions:
            if 32 <= conv <= 126:
                flag_chars.append(chr(conv))
                print(f"  {freq} Hz -> {conv} = '{chr(conv)}'")
    
    if flag_chars:
        potential_flag = ''.join(flag_chars)
        print(f"Potential flag from frequency range: {potential_flag}")

if __name__ == "__main__":
    decode_frequency_data()
