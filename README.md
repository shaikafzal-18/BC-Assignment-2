
# Cryptography and Blockchain Fundamentals

## Project Description

This project is a menu-driven console application developed using Python.

It demonstrates SHA-256 hashing, RSA digital signatures, and a simple Vehicle Registration System.

## Features

### 1. SHA-256 Hashing
- Accepts a text message from the user.
- Generates its SHA-256 hash.
- Displays the original message and hash value.

### 2. Digital Signature
- Generates RSA public and private keys.
- Signs a message using the private key.
- Verifies the digital signature using the public key.
- Displays whether the signature is valid or invalid.
- Detects modified messages.

### 3. Vehicle Registration System
- Registers vehicles using number plates.
- Stores owner name and vehicle model.
- Retrieves vehicle details using number plates.
- Prevents duplicate number plates.
- Displays an error if a vehicle is not found.

## Technologies Used
- Python 3
- SHA-256
- RSA Cryptography
- Digital Signatures
- Python Dictionaries
- Object-Oriented Programming

## Installation

Install the required library:

pip install -r requirements.txt

## How to Run

Execute the following command:

python main.py

## Main Menu

1. Generate SHA-256 Hash
2. Digital Signature
3. Vehicle Registration System
4. Exit

## Input Validation
- Empty messages are rejected.
- Empty vehicle details are rejected.
- Duplicate vehicle number plates are prevented.
- Invalid menu selections are handled.
- Invalid digital signatures are detected.

## Security Concepts

SHA-256 generates a cryptographic hash.

RSA uses a public-private key pair for digital signatures.

The private key signs the message, while the public key verifies it.

## Storage

Vehicle information is stored in a Python dictionary during program execution.

Note: Vehicle data and generated keys are not permanently stored.

## Author
SHAIK AFZAL