# Secure AES-256 Encrypted Chat Application

A lightweight, multi-client, end-to-end encrypted chat server and client implementation using Python and standard cryptographic libraries. 

## Overview
This project demonstrates the practical application of symmetric encryption over standard TCP network sockets. It ensures that all data transmitted between the server and clients remains entirely confidential and protected from network eavesdropping (sniffing).

## Key Security Features
* **AES-256 Encryption:** Utilizes the Advanced Encryption Standard in Cipher Block Chaining (CBC) mode.
* **Dynamic Initialization Vectors (IV):** Generates a cryptographically secure, random 16-byte IV for every single message. This prevents known-plaintext and replay attacks by ensuring identical messages produce entirely different ciphertexts.
* **Secure Padding:** Implements PKCS7 padding (`Crypto.Util.Padding`) to securely handle variable-length user input.
* **Concurrent Connections:** The server utilizes threading to safely handle and log multiple simultaneous client connections.

## Prerequisites
* Python 3.x
* `pycryptodome` library

## Installation & Setup (Linux / Kali)

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/abubakermukhtar042-dev/Syntecxhub_Encrypted-Chat-App.git](https://github.com/abubakermukhtar042-dev/Syntecxhub_Encrypted-Chat-App.git)
   cd Syntecxhub_Encrypted-Chat-App
