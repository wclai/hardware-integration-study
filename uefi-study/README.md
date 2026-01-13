# 💻 BIOS/UEFI Product Management Playbook

### _The Architecture of Hardware Initialization and the Chain of Trust_

This repository documents a 5-day deep dive into **Unified Extensible Firmware Interface (UEFI)** architecture. While the BMC (Board Management Controller) acts as the "Manager," the BIOS/UEFI acts as the "Brain" of the server, responsible for hardware training, security enforcement, and handing off control to the Operating System.

---

## 📅 Curriculum Overview

|**Day**|**Focus Area**|**PM Responsibility**|**Key Technology**|
|---|---|---|---|
|**Day 1**|**The Boot Flow**|Optimizing "Time-to-Boot" SLAs|SEC, PEI, DXE, BDS Stages|
|**Day 2**|**Configuration**|Managing UX and Persistence|HII, VFR, NVRAM Variables|
|**Day 3**|**Security & Trust**|Defining the Root of Trust|Secure Boot, TPM 2.0, PCRs|
|**Day 4**|**Host Interface**|Cross-Chip Communication|IPMI/KCS, Post Codes|
|**Day 5**|**Lifecycle & Update**|Ensuring "No-Brick" Reliability|Capsule Update, Dual-ROM|

---

## 💻 Lab Environment Setup

To simulate BIOS logic without specialized hardware or SPI programmers:

- **Simulation Engine:** Python 3.x used to model firmware logic, state machines, and cryptographic verification.
    
- **Logic Verification:** Manual trace analysis of simulated "Port 80h" post codes.
    
- **IDE:** VS Code with WSL2 (Ubuntu) for script execution and documentation.
    

---

## 📂 Repository Structure

The `uefi-study/` directory is organized by architectural layer, containing conceptual documentation and logic simulators:

Plaintext

```
uefi-study/
├── README.md                # General BIOS Overview & Lab Setup
├── Day1_Boot_Stages/        # Understanding the Boot Flow
│   ├── README.md            # Lessons on SEC/PEI/DXE/BDS
│   └── boot_sim.py          # Port 80h Progress Code Simulator
├── Day2_HII_NVRAM/          # Settings & Persistence
│   ├── README.md            # Lessons on VFR, HII, and NVRAM
│   └── nvram_sim.py         # Setting Dependency & Flash Manager
├── Day3_Secure_Boot_TPM/    # Security & Root of Trust
│   ├── README.md            # Lessons on PK/KEK/db/dbx and TPM
│   └── secure_boot_sim.py   # Signature Whitelist Verifier
├── Day4_Host_Interface/     # The BMC-BIOS Link
│   ├── README.md            # Lessons on KCS, IPMI, and Sideband
│   └── host_interface_sim.py# Post Code Heartbeat Simulator
└── Day5_Capsule_Update/     # Firmware Lifecycle
    ├── README.md            # Lessons on EDK II and Fit Tool
    └── update_sim.py        # Capsule Update & Recovery Simulator
```

---

## 🏗️ Core Architectural Concepts

### 1. The Boot Timeline (The Handover)

As a PM, understanding the timeline is critical for debugging.

- **PEI Stage:** Does the system have memory yet?
    
- **DXE Stage:** Are the PCIe cards discovered?
    
- **BDS Stage:** Which OS should we pick?
    

### 2. The Configuration Database (HII/NVRAM)

Modern BIOS isn't just code; it's a database. We study how **Human Interface Infrastructure (HII)** displays menus and how **NVRAM** stores those choices permanently on the SPI Flash chip.

### 3. The Security Gates (Secure Boot & TPM)

Security is the "First Line of Defense." We explore how the BIOS uses **Public/Private Keys** to verify the OS signature and how the **TPM (Trusted Platform Module)** records "measurements" of every step to detect tampering.

---

## 📈 Learning Objectives

- **Boot Optimization:** Identifying bottlenecks in hardware training to reduce boot times.
    
- **Firmware Reliability:** Designing recovery paths (Dual-SPI Flash) to prevent "bricking" during updates.
    
- **Compliance:** Ensuring the BIOS meets industry standards (NIST 800-147) for firmware integrity.
    
- **Interoperability:** Managing the complex handshake between the BIOS and the BMC.