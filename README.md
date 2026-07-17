# Quantum Security Toolkit

This toolkit contains Python scripts that simulate fundamental concepts in Quantum Cryptography, specifically focusing on Quantum Key Distribution (QKD) and eavesdropping detection.

## Files Overview

### 1. `bb84.py`
This script provides a basic simulation of the **BB84 Protocol**, which is a quantum key distribution scheme. 
* It generates random classical bits and encoding bases for Alice.
* It generates random measurement bases for Bob.
* It simulates the process of Alice and Bob comparing their bases over a public channel to establish a secure shared secret key.

**Usage:**
```bash
python bb84.py
```

### 2. `attack.py`
This script simulates an **eavesdropping attack** on a transmitted key.
* A shared secret key is generated.
* It simulates Eve's interference by randomly flipping bits in the key with a 30% probability (representing errors introduced by quantum measurement).
* The script then compares the original key and the modified key to count the errors and detect the presence of an eavesdropper.

**Usage:**
```bash
python attack.py
```

### 3. `detect.py`
This script calculates the **error rate** between Alice's and Bob's keys to determine if eavesdropping has occurred.
* It takes predefined keys for Alice and Bob.
* It calculates the percentage of errors (mismatches) between the two keys.
* If the error rate exceeds a certain threshold (e.g., 10%), it flags the transmission as compromised ("Eavesdropping detected").

*Note: The current error calculation logic in `detect.py` is for demonstration purposes and contains a deliberate mismatch calculation to showcase the error threshold.*

**Usage:**
```bash
python detect.py
```

## Requirements
These scripts use standard Python libraries (`random`) and do not require any external dependencies. Ensure you have Python 3 installed.
