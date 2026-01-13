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
    time.sleep(1) # Simulate computation time
    
    # 1. Re-calculate hash from the received file
    received_hash = calculate_hash(original_data)
    
    # 2. Extract and 'decrypt' the hash from the signature
    # In reality, the public key decrypts the signature to reveal the hash
    try:
        extracted_hash = signature.split("_")[1][::-1]
    except IndexError:
        return False

    print(f"  > Received Firmware Hash: {received_hash}")
    print(f"  > Decrypted Signature Hash: {extracted_hash}")

    # 3. Final comparison
    return received_hash == extracted_hash

# --- Execution Simulation ---

firmware_v1 = "OpenBMC_v1.0_Standard_Build"
print(f"Original Firmware Content: {firmware_v1}")

# Step 1: Sign the firmware at the factory
fw_hash = calculate_hash(firmware_v1)
fw_sig = sign_firmware(fw_hash)

# Case A: Success Scenario
print("\n--- Scenario A: Valid Update ---")
if verify_firmware(firmware_v1, fw_sig):
    print("Result: ✅ Signature Valid. Proceeding to flash firmware.")
else:
    print("Result: ❌ Signature Invalid. Rejecting update.")

# Case B: Hack Attempt (Modified content)
print("\n--- Scenario B: Tampered Firmware ---")
hacked_firmware = firmware_v1 + "_with_backdoor"
if verify_firmware(hacked_firmware, fw_sig):
    print("Result: ✅ Signature Valid (This should not happen!)")
else:
    print("Result: ❌ Signature Invalid! Tampering detected. Triggering Security Log.")