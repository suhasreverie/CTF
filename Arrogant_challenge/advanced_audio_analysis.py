#!/usr/bin/env python3
import wave
import numpy as np
import struct

def analyze_audio_steganography():
    print("=== Advanced Audio Steganography Analysis ===")
    
    # Read the WAV file
    with wave.open('myflag.wav', 'rb') as wav_file:
        frames = wav_file.getnframes()
        audio_data = wav_file.readframes(frames)
        sample_rate = wav_file.getframerate()
        
    # Convert to numpy array of 16-bit signed integers
    audio_array = np.frombuffer(audio_data, dtype=np.int16)
    
    print(f"Audio samples: {len(audio_array)}")
    
    # Method 1: Check different bit positions (not just LSB)
    print("\n=== Multi-bit Analysis ===")
    for bit_pos in range(8):  # Check bits 0-7
        print(f"Checking bit position {bit_pos}:")
        
        bits = []
        for sample in audio_array[:8000]:  # First 8000 samples
            bit = (sample >> bit_pos) & 1
            bits.append(bit)
        
        # Convert bits to characters
        chars = []
        for i in range(0, len(bits) - 7, 8):
            byte = 0
            for j in range(8):
                if i + j < len(bits):
                    byte |= bits[i + j] << j
            
            if 32 <= byte <= 126:
                chars.append(chr(byte))
        
        text = ''.join(chars[:50])  # First 50 chars
        if len(text.strip()) > 5:
            print(f"  Bit {bit_pos} text: {text}")
            if '0x1337' in text or 'flag' in text.lower():
                print(f"  🚩 FLAG FOUND in bit {bit_pos}: {text}")
    
    # Method 2: Check file size vs expected size
    print(f"\n=== File Size Analysis ===")
    with open('myflag.wav', 'rb') as f:
        file_data = f.read()
    
    file_size = len(file_data)
    wav_header_size = 44  # Standard WAV header size
    expected_audio_size = frames * 2  # 16-bit = 2 bytes per sample
    expected_total_size = wav_header_size + expected_audio_size
    
    print(f"File size: {file_size} bytes")
    print(f"Expected size: {expected_total_size} bytes")
    print(f"Extra bytes: {file_size - expected_total_size}")
    
    if file_size > expected_total_size:
        extra_data = file_data[expected_total_size:]
        print(f"Found {len(extra_data)} extra bytes!")
        
        # Try to decode extra data
        extra_text = ''.join(chr(b) for b in extra_data if 32 <= b <= 126)
        print(f"Extra data as text: {extra_text}")
        
        if '0x1337' in extra_text:
            print(f"🚩 FLAG FOUND in extra data: {extra_text}")
    
    # Method 3: Amplitude-based encoding
    print(f"\n=== Amplitude Analysis ===")
    
    # Look for patterns in amplitude changes
    amplitude_changes = []
    for i in range(1, min(1000, len(audio_array))):
        diff = abs(audio_array[i] - audio_array[i-1])
        if diff > 1000:  # Significant change
            amplitude_changes.append(1)
        else:
            amplitude_changes.append(0)
    
    # Convert amplitude changes to text
    amp_chars = []
    for i in range(0, len(amplitude_changes) - 7, 8):
        byte = 0
        for j in range(8):
            if i + j < len(amplitude_changes):
                byte |= amplitude_changes[i + j] << j
        
        if 32 <= byte <= 126:
            amp_chars.append(chr(byte))
    
    amp_text = ''.join(amp_chars[:50])
    if len(amp_text.strip()) > 3:
        print(f"Amplitude text: {amp_text}")
        if '0x1337' in amp_text:
            print(f"🚩 FLAG FOUND in amplitude: {amp_text}")
    
    # Method 4: Frequency domain analysis - check for hidden frequencies
    print(f"\n=== Frequency Domain Analysis ===")
    
    # Apply FFT to look for hidden data in frequency domain
    fft_data = np.fft.fft(audio_array[:1024])  # First 1024 samples
    
    # Look at the phases of frequency components
    phases = np.angle(fft_data)
    
    # Convert phases to binary data
    phase_bits = []
    for phase in phases[:512]:  # Use half due to symmetry
        # Convert phase to binary (positive/negative)
        phase_bits.append(1 if phase > 0 else 0)
    
    # Convert to characters
    phase_chars = []
    for i in range(0, len(phase_bits) - 7, 8):
        byte = 0
        for j in range(8):
            if i + j < len(phase_bits):
                byte |= phase_bits[i + j] << j
        
        if 32 <= byte <= 126:
            phase_chars.append(chr(byte))
    
    phase_text = ''.join(phase_chars[:50])
    if len(phase_text.strip()) > 3:
        print(f"Phase text: {phase_text}")
        if '0x1337' in phase_text:
            print(f"🚩 FLAG FOUND in phases: {phase_text}")
    
    # Method 5: Check for data in specific sample positions
    print(f"\n=== Positional Analysis ===")
    
    # Every 100th sample
    positional_data = []
    for i in range(0, len(audio_array), 100):
        if i < len(audio_array):
            positional_data.append(audio_array[i] & 0xFF)  # Get lower byte
    
    pos_text = ''.join(chr(b) for b in positional_data[:100] if 32 <= b <= 126)
    if len(pos_text.strip()) > 5:
        print(f"Positional text: {pos_text}")
        if '0x1337' in pos_text:
            print(f"🚩 FLAG FOUND in positions: {pos_text}")

if __name__ == "__main__":
    analyze_audio_steganography()

