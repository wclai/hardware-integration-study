import time

def bios_stage(stage_name, duration, port_80_code):
    print(f"[Port 80h: {port_80_code}] Entering {stage_name}...")
    time.sleep(duration)
    print(f"✅ {stage_name} Completed.")

def simulate_boot():
    print("--- BIOS POWER ON SELF TEST (POST) ---")
    bios_stage("SEC (Security/Reset)", 1, "0x00")
    bios_stage("PEI (Memory Init)", 2, "0x20")
    
    # Simulate a PM "Critical Error" - No Memory Found
    # print("❌ ERROR: No Memory Detected at PEI!")
    
    bios_stage("DXE (Driver Execution)", 3, "0x60")
    bios_stage("BDS (Boot Selection)", 1, "0x99")
    print("\n--- Handing over to OS (Windows/Linux) ---")

if __name__ == "__main__":
    simulate_boot()