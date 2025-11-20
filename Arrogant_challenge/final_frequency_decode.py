#!/usr/bin/env python3
import wave
import numpy as np
from scipy import signal

def final_decode():
    # Read audio
    with wave.open('myflag.wav', 'rb') as wav_file:
        frames = wav_file.getnframes()
        audio_data = wav_file.readframes(frames)
        sample_rate = wav_file.getframerate()
    
    audio_array = np.frombuffer(audio_data, dtype=np.int16)
    
    # Focus on active region (3-5 seconds)
    start = int(3.5 * sample_rate)
    end = int(4.5 * sample_rate)
    active = audio_array[start:end]
    
    # Use very small windows to capture each frequency
    window_size = 512
    hop_size = 256
    
    decoded_chars = []
    
    for i in range(0, len(active) - window_size, hop_size):
        window = active[i:i + window_size]
        
        # FFT
        fft = np.fft.fft(window)
        freqs = np.fft.fftfreq(len(window), 1/sample_rate)
        magnitude = np.abs(fft)
        
        # Get dominant frequency
        positive_freqs = freqs[:len(freqs)//2]
        positive_mag = magnitude[:len(magnitude)//2]
        
        if len(positive_mag) > 0:
            max_idx = np.argmax(positive_mag)
            dominant_freq = positive_freqs[max_idx]
            
            # Check if it's in our target range with significant magnitude
            if 5300 < dominant_freq < 5700 and positive_mag[max_idx] > 5000:
                # Method 1: Direct frequency - 5000 = ASCII value
                ascii_val = int(dominant_freq) - 5000
                
                if 32 <= ascii_val <= 126:
                    decoded_chars.append(chr(ascii_val))
                    print(f"Freq {dominant_freq:.1f} Hz -> {ascii_val} = '{chr(ascii_val)}'")
    
    result = ''.join(decoded_chars)
    print(f"\n=== DECODED MESSAGE ===")
    print(result)
    
    if '0x1337' in result:
        print(f"\n🚩 FLAG FOUND: {result}")
    
    # Also try cleaning up the result
    # Remove duplicate characters
    cleaned = []
    for i, char in enumerate(result):
        if i == 0 or char != result[i-1]:
            cleaned.append(char)
    
    cleaned_result = ''.join(cleaned)
    print(f"\n=== CLEANED (no duplicates) ===")
    print(cleaned_result)
    
    if '0x1337' in cleaned_result:
        print(f"\n🚩 CLEANED FLAG: {cleaned_result}")

if __name__ == "__main__":
    final_decode()
