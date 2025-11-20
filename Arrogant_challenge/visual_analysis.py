#!/usr/bin/env python3
import wave
import numpy as np
import matplotlib.pyplot as plt

def analyze_waveform_visually():
    print("=== Visual Waveform Analysis ===")
    
    # Read audio data
    with wave.open('myflag.wav', 'rb') as wav_file:
        frames = wav_file.getnframes()
        audio_data = wav_file.readframes(frames)
        sample_rate = wav_file.getframerate()
    
    audio_array = np.frombuffer(audio_data, dtype=np.int16)
    
    # Method 1: Look at the actual waveform for patterns
    print("Creating waveform visualization...")
    
    plt.figure(figsize=(15, 8))
    
    # Plot first 10000 samples to look for patterns
    plt.subplot(2, 1, 1)
    plt.plot(audio_array[:10000])
    plt.title("Waveform (First 10000 samples)")
    plt.ylabel("Amplitude")
    
    # Plot the entire waveform
    plt.subplot(2, 1, 2)
    plt.plot(audio_array[::100])  # Every 100th sample for overview
    plt.title("Full Waveform Overview")
    plt.xlabel("Sample")
    plt.ylabel("Amplitude")
    
    plt.tight_layout()
    plt.savefig('waveform_analysis.png', dpi=150)
    print("Waveform saved as 'waveform_analysis.png'")
    
    # Method 2: Create spectrogram
    plt.figure(figsize=(12, 6))
    plt.specgram(audio_array, Fs=sample_rate, cmap='viridis')
    plt.title("Spectrogram - Look for Visual Patterns")
    plt.ylabel("Frequency (Hz)")
    plt.xlabel("Time (s)")
    plt.colorbar()
    plt.savefig('spectrogram.png', dpi=150)
    print("Spectrogram saved as 'spectrogram.png'")
    
    # Method 3: Look for ASCII patterns in different interpretations
    print("\n=== Alternative Data Interpretations ===")
    
    # Try interpreting every N samples as ASCII
    for step in [1, 2, 4, 8, 16]:
        print(f"\nTrying every {step} samples as ASCII:")
        ascii_data = []
        for i in range(0, min(1000, len(audio_array)), step):
            val = abs(audio_array[i]) % 256
            if 32 <= val <= 126:
                ascii_data.append(chr(val))
        
        text = ''.join(ascii_data[:100])
        if len(text.strip()) > 5:
            print(f"  Step {step}: {text[:50]}")
            if '0x1337' in text or 'flag' in text.lower():
                print(f"  🚩 FOUND: {text}")
    
    # Method 4: Try different byte orderings
    print(f"\n=== Different Byte Interpretations ===")
    
    # High byte of each sample
    high_bytes = []
    for sample in audio_array[:1000]:
        high_byte = (sample >> 8) & 0xFF
        if 32 <= high_byte <= 126:
            high_bytes.append(chr(high_byte))
    
    high_text = ''.join(high_bytes[:50])
    if len(high_text.strip()) > 3:
        print(f"High bytes: {high_text}")
        if '0x1337' in high_text:
            print(f"🚩 FOUND in high bytes: {high_text}")
    
    # Low byte of each sample
    low_bytes = []
    for sample in audio_array[:1000]:
        low_byte = sample & 0xFF
        if 32 <= low_byte <= 126:
            low_bytes.append(chr(low_byte))
    
    low_text = ''.join(low_bytes[:50])
    if len(low_text.strip()) > 3:
        print(f"Low bytes: {low_text}")
        if '0x1337' in low_text:
            print(f"🚩 FOUND in low bytes: {low_text}")

if __name__ == "__main__":
    analyze_waveform_visually()

