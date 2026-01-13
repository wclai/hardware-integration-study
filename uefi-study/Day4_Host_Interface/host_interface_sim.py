import time

class BMCSimulator:
    """Simulates the BMC receiving data from the BIOS"""
    def __init__(self):
        self.system_event_log = []
        self.boot_progress = "Power Off"

    def receive_ipmi_command(self, netfn, cmd, data):
        # NetFn 0x2C / Cmd 0x02 is often used for Boot Progress
        if netfn == 0x2C and cmd == 0x02:
            self.boot_progress = data
            self.system_event_log.append(f"LOG: Boot Progress - {data}")
            print(f"[BMC] Received Update: {data}")

class BIOSHost:
    """Simulates the BIOS sending data to the BMC"""
    def send_to_bmc(self, bmc, message):
        print(f"[BIOS] Sending KCS Command: {message}...")
        time.sleep(0.5)
        bmc.receive_ipmi_command(0x2C, 0x02, message)

# --- Simulation ---
bmc = BMCSimulator()
host = BIOSHost()

# The BIOS informs the BMC of its progress through the stages
host.send_to_bmc(bmc, "Starting PEI (Memory)")
host.send_to_bmc(bmc, "Starting DXE (PCIe Scan)")
host.send_to_bmc(bmc, "Handing over to OS")

print("\n--- BMC System Event Log (SEL) ---")
for entry in bmc.system_event_log:
    print(entry)