# Fast Secure Boot – Firmware Verification Prototype

**Python | Ed25519 | SHA-256 | Firmware Integrity | Performance Benchmark**

## Overview

This project is an educational Python prototype demonstrating how digital signatures can be used to verify firmware integrity and authenticity before execution.

It was developed to explore the trade-off between cryptographic verification and execution time in resource-constrained embedded systems.

## Features

- Firmware signature generation using Ed25519
- Signature verification using a trusted public key
- Detection of firmware modification
- SHA-256 and Ed25519 execution-time benchmarking
- Comparison across different firmware sizes

## Verification Process

1. Generate an Ed25519 private/public key pair.
2. Create a simulated firmware image.
3. Sign the firmware using the private key.
4. Verify the signature with the public key.
5. Reject the firmware if verification fails.

## Experimental Results

Measurements obtained on a Windows PC using Python:

| Firmware size | SHA-256 | Ed25519 verification |
|---|---:|---:|
| 32 KiB | 0.040 ms | 0.286 ms |
| 64 KiB | 0.070 ms | 0.309 ms |
| 128 KiB | 0.083 ms | 0.364 ms |

The results illustrate the execution-time overhead of cryptographic verification and its dependence on firmware size.

These are indicative PC measurements, not STM32 boot-time measurements. SHA-256 hashing alone does not establish firmware authenticity.

## Installation

```bash
python -m pip install -r requirements.txt
```

## Run

```bash
python secure_boot_demo.py
```

## Limitations

This is a PC-based educational demonstration, **not a production Secure Boot implementation or an STM32 bootloader**.

It does not implement hardware-protected keys, a hardware root of trust, anti-rollback protection or an actual MCU startup sequence.

## Future Improvements

- Firmware verification on STM32 hardware
- Boot-time measurements using hardware instrumentation
- Comparison of verification strategies under MCU constraints
- Investigation of secure firmware update mechanisms


## Experimental Results

The following screenshot shows successful firmware
verification tests and cryptographic execution times
measured on a Windows PC.

![Firmware verification results](images/test_results.png)

## Author

**Lina Aounallah**  
Electrical Engineering Student – École Nationale Supérieure d'Ingénieurs de Tunis 