import json

class BIOSSettings:
    def __init__(self):
        # Simulated NVRAM Storage
        self.nvram = {
            "SecureBoot": "Enabled",
            "CsmSupport": "Disabled",
            "BootOrder": ["NVMe", "USB", "PXE"]
        }

    def change_setting(self, key, value):
        print(f"\n[User Setup] Changing {key} to {value}...")
        
        # PM Logic: Dependency Check
        if key == "SecureBoot" and value == "Enabled":
            if self.nvram["CsmSupport"] == "Enabled":
                print("⚠️  Conflict: Secure Boot requires CSM to be Disabled!")
                self.nvram["CsmSupport"] = "Disabled"
                print("🔄 Auto-updated: CSM Support is now Disabled.")
        
        self.nvram[key] = value
        self.save_to_flash()

    def save_to_flash(self):
        print("💾 Saving to SPI Flash (NVRAM)... Done.")

    def show_summary(self):
        print("\n--- Current BIOS Configuration ---")
        print(json.dumps(self.nvram, indent=2))

# --- Simulation ---
my_bios = BIOSSettings()
my_bios.show_summary()

# User tries to enable a legacy feature while Secure Boot is on
my_bios.change_setting("CsmSupport", "Enabled") 
my_bios.change_setting("SecureBoot", "Enabled")

my_bios.show_summary()