# 🚀 Day 4: Security, Logging & Trust

## 📌 1. Conceptual Overview: The "Chain of Trust"

A BMC is the most powerful chip in a server. If compromised, an attacker can control the power, flash the BIOS, or spy on the host OS.1 As a PM, I manage the **Chain of Trust** to ensure only authorized code runs on our hardware.

### **The PM's Defense Strategy**

- **Integrity:** Ensuring the firmware hasn't been tampered with (Hashing).
    
- **Authenticity:** Ensuring the firmware comes from our factory (Signing).
    
- **Non-Repudiation:** Creating immutable logs of every update attempt.
    

---

## 🏗️ 2. The Log Hierarchy: Redfish vs. SEL

In OpenBMC, we maintain logs in two distinct formats to satisfy different types of customers and management tools.

|**Feature**|**IPMI SEL (Legacy)**|**Redfish Event Log (Modern)**|
|---|---|---|
|**Format**|Binary-coded (Hex)|Human-readable JSON|
|**Target User**|Hardware Technicians / PXE Tools|Cloud Dashboards / SREs|
|**Capacity**|Limited (Standardized size)|High (Dynamic file storage)|
|**PM Choice**|Support for backward compatibility.|Primary path for modern UX features.|

---

## 🏗️ 3. Verification Lab: Code Signing Simulation

To demonstrate how the BMC prevents malicious firmware from being installed, I developed a Python simulation (`secure_verify.py`). This script mimics a **Hardware Root of Trust** checking a digital signature during a code update.

Python

```
import hashlib
import time

def calculate_hash(data):
    """Simulates SHA-256 hashing of a firmware binary"""
    return hashlib.sha256(data.encode()).hexdigest()

def sign_firmware(data_hash, private_key="PRIVATE_KEY_ADMIN"):
    """Simulates signing a hash using a private key (Factory Side)"""
    # In reality, this uses RSA/ECDSA encryption
    signature = f"SIG_{data_hash[::-1]}_{private_key}"
    return signature

def verify_firmware(original_data, signature, public_key="PUBLIC_KEY_USER"):
    """Simulates the BMC verifying the signature before update (BMC Side)"""
    print("\n[BMC Security Engine] Starting Verification...")
    time.sleep(1) 
    
    received_hash = calculate_hash(original_data)
    
    try:
        # Extract the hash from the 'signature'
        extracted_hash = signature.split("_")[1][::-1]
    except IndexError:
        return False

    print(f"  > Received Firmware Hash: {received_hash}")
    print(f"  > Decrypted Signature Hash: {extracted_hash}")

    return received_hash == extracted_hash

# --- Execution Simulation ---
firmware_v1 = "OpenBMC_v1.0_Standard_Build"

# Scenario A: Valid Update
print("\n--- Scenario A: Valid Update ---")
fw_hash = calculate_hash(firmware_v1)
fw_sig = sign_firmware(fw_hash)

if verify_firmware(firmware_v1, fw_sig):
    print("Result: ✅ Signature Valid. Proceeding to flash firmware.")
else:
    print("Result: ❌ Signature Invalid. Rejecting update.")

# Scenario B: Hack Attempt (Modified content)
print("\n--- Scenario B: Tampered Firmware ---")
hacked_firmware = firmware_v1 + "_with_backdoor"
if verify_firmware(hacked_firmware, fw_sig):
    print("Result: ✅ Signature Valid (Security Failure!)")
else:
    print("Result: ❌ Signature Invalid! Tampering detected. Triggering Security Log.")
```

---

## 🛠️ 4. Logging & Audit (The "Post-Mortem")

When **Scenario B** occurs, the system must not only block the update but also record the event. A PM defines the "Actionability" of these logs.

Manual Log Injection (Acceptance Testing):

If a signature fails, we must ensure a Critical Event is visible in the Redfish API for the customer.

Bash

```
# Force a 'Security Violation' log entry into the BMC via D-Bus
busctl call xyz.openbmc_project.Logging \
/xyz/openbmc_project/logging \
xyz.openbmc_project.Logging.Create \
Create sss 3 \
"xyz.openbmc_project.Common.Error.SignatureInvalid" \
"xyz.openbmc_project.Logging.Entry.Level.Critical" \
0
```

---

## 📝 5. PM Summary: Lessons Learned

- **Actionable Security:** A signature failure should trigger an immediate alert to the Data Center's Security tool (SIEM).
    
- **Audit Trail:** Redfish logs provide the rich context needed to understand _why_ an update failed, while SEL ensures older tools don't miss the "Critical" state.
    
- **The Trust Anchor:** Security starts at the hardware level. Software-based verification like the script above must eventually be rooted in hardware keys (ROM).

---

## 🏁 Success Criteria

- [ ] Accessed the Redfish LogService via the Northbound API.
    
- [ ] Successfully injected a manual error to test system-wide health reporting.
    
- [ ] Documented the security requirements for Firmware Integrity (Code Signing).
    

---

**Next Step:** We have the API, the Nervous System, the Physical Wires, and the Security Logs. Now we need to actually **Build** the firmware image.

**Are you ready for the final day? Day 5: Yocto Project & Build Systems.** We will learn how to "cook" the Linux image and manage the strict storage limits of a BMC.