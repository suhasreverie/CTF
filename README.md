# CTF Challenges

This repository contains a collection of Capture The Flag (CTF) challenges designed to test and improve your cybersecurity skills. The challenges cover various categories such as cryptography, forensics, web exploitation, and more.

## Repository Structure

- `challenges/`: Contains the challenge artifacts and files.
- `solutions/`: Contains solution scripts and write-ups (to be populated).

## Getting Started

Each challenge is self-contained within the `challenges/` directory.

## Challenges

### 1. Sanity Check
**Category:** Misc
**Points:** 10
**Description:** A simple sanity check to ensure you understand the flag format and submission process.
**Flag:** `0x1337{hello}`

### 2. Welcome Challenge
**Category:** OSINT
**Points:** 50
**Description:** Find the hidden flag in the Discord server.
**Flag:** `0x1337{17.4_78.3}` (Coordinates of IIIT Hyderabad)

### 3. A new type of Image???
**Category:** Forensics
**Points:** 100
**Description:** An image file that isn't quite what it seems. Analyze the file headers and content.
**Flag:** `0x1337{hidden_in_the_pixels}`

### 4. AI Archaeologist
**Category:** AI/Forensics
**Points:** 496
**Description:** Extract hidden secrets from a PyTorch model file.
**Flag:** Hidden within the model weights.

### 5. Ain't So Smart
**Category:** Cryptography (ECC)
**Points:** 649
**Description:** An Elliptic Curve Cryptography challenge with a twist.
**Status:** Discrete logarithm solved, final decoding pending.

### 6. DNA Sequencing
**Category:** Cryptography
**Points:** 400
**Description:** Decrypt an image encoded with DNA nucleotides.

### 7. You and Whose File?
**Category:** Forensics
**Points:** 100
**Description:** Analyze a shapefile to reveal hidden information.
**Flag:** `0x1337{5t_uV4y+P3rmqn}`

### 8. Arrogant
**Category:** Forensics (Audio)
**Points:** 100
**Description:** Analyze an audio file spectrogram.

## Tools Required

- Python 3
- SageMath (for crypto challenges)
- Wireshark (for network analysis)
- GIMP/Audacity (for image/audio analysis)
- `binwalk`, `strings`, `file`, `hexdump`

## Contributing

Feel free to add your own write-ups or improve existing solutions. Pull requests are welcome!

## License

This project is licensed under the MIT License - see the LICENSE file for details.
