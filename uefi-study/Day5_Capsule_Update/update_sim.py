import time
import random

def update_bios(image_version, integrity_check=True):
    print(f"\n--- Initiating BIOS Update to {image_version} ---")
    print("[1/3] Verifying Capsule Signature...")
    time.sleep(1)
    
    if not integrity_check:
        print("❌ ERROR: Signature Mismatch! Aborting update.")
        return False

    print("[2/3] Erasing Flash Blocks and Writing...")
    # Simulate a power failure or flash error
    success = random.choice([True, True, False]) # 66% success rate for simulation
    
    for i in range(1, 5):
        time.sleep(0.5)
        print(f" Writing Block {i}0%...")
    
    if not success:
        print("🔥 CRITICAL ERROR: Flash Write Failed! System is corrupted.")
        return trigger_recovery()
    
    print("[3/3] Update Successful. Rebooting...")
    return True

def trigger_recovery():
    print("\n[Hardware Logic] Detecting Corrupt BIOS...")
    print("[Hardware Logic] Switching to 'Golden' Backup Image...")
    time.sleep(1)
    print("✅ System Restored to v1.0.0 (Recovery Mode).")
    return False

# --- Simulation ---
# Scenario A: Successful Update
update_bios("v2.0.1")

# Scenario B: Corrupted Update
update_bios("v2.0.2", integrity_check=True) 