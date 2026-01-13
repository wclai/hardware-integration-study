import hashlib

class SecureBootEngine:
    def __init__(self):
        # The 'db' (Whitelist) containing allowed OS hashes
        self.allowed_db = {
            "Windows_Boot_Mgr": "5e884898da28047151d0e56f8dc62927",
            "Linux_Kernel_v5": "81d09797f7514a6828599426f41e57c8"
        }
        print("[BIOS Security] Secure Boot is ENABLED.")

    def verify_os(self, os_name, os_binary):
        print(f"\n[BDS Stage] Attempting to boot: {os_name}...")
        
        # Calculate hash of the "Binary"
        os_hash = hashlib.md5(os_binary.encode()).hexdigest()
        
        if os_hash in self.allowed_db.values():
            print(f"✅ Success: Signature match found in 'db'.")
            return True
        else:
            print(f"❌ SECURITY VIOLATION: Signature not found! Boot blocked.")
            return False

# --- Simulation ---
engine = SecureBootEngine()

# Scenario A: Official OS
engine.verify_os("Windows_Boot_Mgr", "Trusted_Microsoft_Code_123")

# Scenario B: Malicious OS/Bootloader
engine.verify_os("Hacker_OS", "Malicious_Code_456")