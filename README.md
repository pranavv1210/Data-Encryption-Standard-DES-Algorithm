# Educational DES-style Encryption Interface

## Important security note

This repository is a learning exercise, **not an implementation of DES**. Its current block function is a simple XOR placeholder. The ECB-style wrapper and padding are included to demonstrate interfaces and byte handling only.

XOR, ECB-style processing, and this placeholder provide no meaningful security. Do not use this project to encrypt personal, financial, business, or other real data. Use a well-maintained cryptographic library and authenticated encryption for real applications.

## What the project demonstrates

- A Python CLI for text and file round-trips.
- A Tkinter GUI for entering text and hexadecimal values.
- Byte conversion and block-aligned processing.
- PKCS#7-style padding and validation.

## Run the GUI

```bash
python gui_des.py
```

Enter an 8-byte key as 16 hexadecimal characters, then enter plaintext or hexadecimal input.

## CLI

Encrypt text:

```bash
python des.py enc --key 133457799BBCDFF1 --text "HELLO"
```

Decrypt a hex string produced by the program:

```bash
python des.py dec --key 133457799BBCDFF1 --hex "<ciphertext hex>"
```

Encrypt and decrypt files:

```bash
python des.py enc --key 133457799BBCDFF1 --infile msg.txt --outfile ct.bin
python des.py dec --key 133457799BBCDFF1 --infile ct.bin --outfile out.txt
```

## Tests

Run the standard-library regression suite:

```bash
python -m unittest
```

The tests cover round-trips, malformed padding, and ciphertext block alignment.

## Scope

The block operation is XOR, not DES. This project is not a cryptographic implementation or a substitute for a secure encryption library.
