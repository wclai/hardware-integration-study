# 🛠️ OpenBMC Product Management Playbook

### _Bridging Hardware Reality with Cloud Standards_

This repository documents a 5-day technical deep-dive into **OpenBMC**, the industry-standard open-source firmware stack for Board Management Controllers (BMCs).

As a Product Manager, my goal is to ensure that hardware telemetry is accurately translated into actionable data for customers. This study tracks the journey of a single data point (e.g., Temperature) from the **I2C physical wire** through the **D-Bus nervous system** to the **Redfish Northbound API**.

---

## 📅 Curriculum Overview

|**Day**|**Focus Area**|**PM Responsibility**|**Key Technology**|
|---|---|---|---|
|**Day 1**|**Northbound Standards**|Defining the API "Contract"|Redfish, JSON, REST|
|**Day 2**|**Nervous System**|Internal Interface Standardization|D-Bus, `busctl`, IPC|
|**Day 3**|**Southbound Layer**|Hardware-Software Handshake|I2C, SMBus, Kernel Drivers|
|**Day 4**|**Security & Trust**|Risk & Event Management|Secure Boot, SEL, Logging|
|**Day 5**|**Build & Lifecycle**|Manufacturing & Image Constraints|Yocto, BitBake, Flash Sizes|

---

## 💻 Lab Environment Setup

To simulate a real-world development cycle without physical hardware, I have established a **Linux-on-Windows** development environment:

- **Operating System:** Windows 11 with **WSL2 (Windows Subsystem for Linux)** running **Ubuntu**.
    
- **OpenBMC Instance:** A local installation of OpenBMC (simulated via QEMU or local Ubuntu services) accessible at `https://127.0.0.1:2443`.
    
- **IDE:** **VS Code** connected via the **WSL Remote Extension**, allowing for a seamless Linux development experience within a Windows UI.
    
- **Tooling:**
    
    - **Python 3.x** (with `requests` library) for automation.
        
    - **REST Client** (VS Code Extension) for manual Redfish API testing.
        
    - **OpenBMC SDK Tools:** `busctl` for D-Bus and `i2c-tools` for Southbound verification.
        

---

## 📂 Repository Structure

The project is organized by "Day" to reflect the progression from the external user interface down to the hardware build system:

Plaintext

```
openbmc-study/
├── README.md                # General Overview & Lab Setup
├── Day1_Redfish_API/        # Northbound: The "Product Contract"
│   ├── README.md            # Conceptual Overview & Day 1 Lessons
│   ├── test.http            # Manual API Test Suite
│   ├── get_sensor.py        # Automation Script (Python)
│   └── mockapi/             # JSON Design Specs (System, Chassis, Sensors)
├── Day2_DBus_Internal/      # Nervous System: Internal Abstraction
│   └── README.md            # D-Bus Object Mapping & busctl guides
├── Day3_Hardware_I2C/       # Southbound: Physical Verification
│   └── README.md            # I2C Bus Mapping & Hardware Topology
├── Day4_Security_Logging/   # Trust: Secure Boot & Event Logs
│   └── README.md            # SEL Injection & Security Policy Design
│   └── security_demo.py     # mimics a checking on digital signature
└── Day5_Yocto_Build/        # Manufacturing: BitBake & Image Size
    └── README.md            # Recipe Management & Flash Constraints
```

---

## 🏗️ The Architecture of a Feature

Every feature in this playbook is analyzed through three distinct layers:

### 1. The Northbound (External)

Standard: Redfish (DMTF).

The "Shop Window" where the customer sees data. We use JSON payloads over HTTPS to ensure our hardware is compatible with cloud orchestrators like Prometheus, Nagios, or proprietary data center dashboards.

### 2. The Internal (The Nervous System)

Standard: D-Bus.

The "Conveyor Belt" inside the BMC. OpenBMC services use D-Bus to share information. As a PM, I ensure we use standardized D-Bus interfaces so that different hardware components remain interchangeable.

### 3. The Southbound (Physical)

Standard: I2C / SMBus.

The "Physical Reality." This is where the BMC talks to the chips on the motherboard. We verify connectivity here to ensure the Bill of Materials (BOM) is correctly implemented in firmware.

---

## 📈 Learning Objectives

- **Standardization:** Implementing Redfish schemas that pass industry compliance.
    
- **Decoupling:** Why using D-Bus as an abstraction layer allows for faster hardware iterations.
    
- **Security:** Understanding the "Chain of Trust" from the hardware root to the firmware update.
    
- **Optimization:** Balancing feature requests against the strict **32MB/64MB Flash memory limits** of a BMC image.