#!/usr/bin/env python3
import wave
import numpy as np
import matplotlib.pyplot as plt

# Open the WAV file
try:
    with wave.open('myflag.wav', 'rb') as wav_file:
        # Get audio parameters
        frames = wav_file.getnframes()
        sample_rate = wav_file.getframerate()
        channels = wav_file.getnchannels()
        sample_width = wav_file.getsampwidth()
        
        print(f"Audio info:")
        print(f"  Frames: {frames}")
        print(f"  Sample rate: {sample_rate} Hz")
        print(f"  Channels: {channels}")
        print(f"  Sample width: {sample_width} bytes")
        print(f"  Duration: {frames/sample_rate:.2f} seconds")
        
        # Read all audio data
        audio_data = wav_file.readframes(frames)
        
    # Convert to numpy array
    if sample_width == 1:
        audio_array = np.frombuffer(audio_data, dtype=np.uint8)
    elif sample_width == 2:
        audio_array = np.frombuffer(audio_data, dtype=np.int16)
    else:
        audio_array = np.frombuffer(audio_data, dtype=np.int32)
    
    print(f"Audio array shape: {audio_array.shape}")
    print(f"Audio array dtype: {audio_array.dtype}")
    
    # Method 1: Check LSB (Least Significant Bits)
    print("\n=== LSB Analysis ===")
    lsb_data = []
    for sample in audio_array[:8000]:  # First 8000 samples
        lsb_data.append(sample & 1)  # Extract LSB
    
    # Convert LSB bits to bytes
    lsb_bytes = []
    for i in range(0, len(lsb_data) - 7, 8):
        byte = 0
        for j in range(8):
            byte |= lsb_data[i + j] << j
        if 32 <= byte <= 126:  # Printable ASCII
            lsb_bytes.append(chr(byte))
    
    lsb_text = ''.join(lsb_bytes[:200])  # First 200 chars
    print(f"LSB text: {lsb_text}")
    
    if '0x1337' in lsb_text:
        print(f"🚩 FLAG FOUND IN LSB: {lsb_text}")
    
    # Method 2: Check for spectogram patterns
    print("\n=== Spectrogram Analysis ===")
    # This would create a visual spectrogram - flag might be hidden as image
    
    # Method 3: Statistical analysis
    print("\n=== Statistical Analysis ===")
    print(f"Min value: {np.min(audio_array)}")
    print(f"Max value: {np.max(audio_array)}")
    print(f"Mean: {np.mean(audio_array):.2f}")
    print(f"Std: {np.std(audio_array):.2f}")
    
    # Method 4: Check end of data for hidden content
    print("\n=== End-of-file Analysis ===")
    end_samples = audio_array[-1000:]  # Last 1000 samples
    
    # Look for patterns in the end
    end_bytes = []
    for sample in end_samples:
        if sample_width == 2:
            # Extract bytes from 16-bit samples
            end_bytes.append(sample & 0xFF)
            end_bytes.append((sample >> 8) & 0xFF)
    
    end_text = ''.join(chr(b) for b in end_bytes if 32 <= b <= 126)
    print(f"End text: {end_text[:100]}")
    
    if '0x1337' in end_text:
        print(f"🚩 FLAG FOUND AT END: {end_text}")

except Exception as e:
    print(f"Error analyzing audio: {e}")

# Method 5: Check raw file for hidden data
print("\n=== Raw File Analysis ===")
with open('myflag.wav', 'rb') as f:
    data = f.read()
    
    # Look for flag in raw bytes
    if b'0x1337' in data:
        flag_start = data.find(b'0x1337')
        flag_area = data[flag_start:flag_start+50]
        print(f"🚩 FLAG FOUND IN RAW DATA: {flag_area}")
    
    # Check for hidden data after WAV content
    wav_header_size = 44  # Standard WAV header
    actual_audio_size = frames * channels * sample_width
    expected_file_size = wav_header_size + actual_audio_size
    
    if len(data) > expected_file_size:
        hidden_data = data[expected_file_size:]
        print(f"Found {len(hidden_data)} bytes of hidden data after audio!")
        print(f"Hidden data: {hidden_data[:100]}")
        
        # Try to decode hidden data
        hidden_text = ''.join(chr(b) for b in hidden_data if 32 <= b <= 126)
        if hidden_text:
            print(f"Hidden text: {hidden_text}")
            if '0x1337' in hidden_text:
                print(f"🚩 FLAG FOUND IN HIDDEN DATA: {hidden_text}")

