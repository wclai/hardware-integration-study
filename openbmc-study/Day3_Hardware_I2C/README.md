# 🚀 Day 3: Southbound & I2C (The Physical Layer)

## 📌 1. Conceptual Overview: What is I2C/SMBus?

The **Southbound Interface** is how the BMC collects raw data. The most common "language" spoken here is **I2C (Inter-Integrated Circuit)** or its variant, **SMBus**.

Imagine the motherboard as a city:

- **The BMC** is the Post Office (The Master).
    
- **The Sensors** (Temp, Voltage, Fan controllers) are the houses (The Slaves).
    
- **The I2C Bus** is the road connecting them.
    

### **The PM's Role in Southbound**

As a PM, you are responsible for the **Hardware Topology**. You must ensure that the "As-Built" hardware matches the "As-Programmed" firmware. If the electrical engineer puts a temperature sensor on **Bus 3**, but the firmware engineer looks on **Bus 1**, your product's "Overheat Protection" will fail.

---

## 🏗️ 2. The Hardware-Software Handshake

For a sensor to appear in the Redfish API (Day 1), it must pass through this chain:

1. **Physical Chip:** A hardware component (e.g., TMP75) sits at a specific **I2C Address** (e.g., `0x48`).
    
2. **Kernel Driver:** The Linux kernel recognizes the chip and creates a "Hwmon" (Hardware Monitor) file.
    
3. **Sensor Daemon:** An OpenBMC service reads that file and pushes it to **D-Bus** (Day 2).
    

---

## 🛠️ 3. Hands-on Verification (The PM Toolkit)

When the dashboard shows "N/A" for a sensor, a PM uses `i2c-tools` to find out if the hardware is actually alive.

### **A. Identifying the "Roads" (Buses)**

List all available I2C buses on the system:

Bash

```
i2cdetect -l
```

_PM Insight: You might see 10+ buses. Knowing which bus corresponds to which physical area (e.g., CPU, PSU, or Storage Backplane) is vital._

### **B. Scanning for "Houses" (Devices)**

Scan **Bus 1** to see which chips are responding to the BMC:

Bash

```
sudo i2cdetect -y 1
```

- **A Number (e.g., 48, 5c):** A chip is there but has no driver attached.
    
- **UU:** A driver is successfully controlling this chip (This is what you want to see!).
    
- **--:** Nothing is responding at this address.
    

### **C. Reading Raw Reality**

If you suspect the software is calculating the temperature wrong, you can read the raw hex value directly from the chip:

Bash

```
# Get the value from Bus 1, Device 0x48, Register 0x00
sudo i2cget -y 1 0x48 0x00
```

---

## 📝 4. PM Summary: Lessons Learned

- **The Source of Truth:** Software can lie, but `i2cdetect` rarely does. If the chip doesn't show up here, it's a hardware/power issue.
    
- **Address Conflicts:** As a PM, you must ensure no two chips on the same bus have the same address (e.g., two sensors both set to `0x48`), or they will "collide" and crash the bus.
    
- **Inventory Accuracy:** The **Entity Manager** configuration in OpenBMC must match the physical wiring. Day 3 is about verifying that map.
    

---

## 🏁 Success Criteria

- [ ] Identified the physical I2C buses available in the Ubuntu environment.
    
- [ ] Performed a bus scan to verify device presence.
    
- [ ] Understood the "UU" status as a sign of a successful Kernel-to-Hardware handshake.
    

---

**Next Step:** Now that we have verified the data from the wire to the web, we need to talk about **Security and Reliability**.

**Are you ready for Day 4: Security, Logging & Trust?** We will learn how the BMC records failures and how we ensure only "Safe" firmware is allowed to run.