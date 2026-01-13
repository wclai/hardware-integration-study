# 🚀 Day 1: Redfish API & Northbound Standards

As a PM, you must understand how the outside world (SaaS, Cloud Dashboards, or Data Center Managers) talks to the BMC. The industry standard for this is **Redfish**.

### 1. Conceptual Overview: What is Redfish?

Redfish is a RESTful API designed by the DMTF. It replaced the old, clunky IPMI-over-LAN because it uses **JSON** payloads and standard **HTTPS**, making it as easy to use as any modern web service. It allows a single data center management tool to talk to servers from Dell, HP, and OpenBMC-based systems using the exact same language.

In the BMC ecosystem, we refer to this as the **Northbound Interface**. It acts as the critical bridge between the "Metal" (physical hardware) and the "User" (cloud administrators).

---

### 2. The "Contract" (Mockups)

Before any code is written, a PM defines what the output should look like. These mockups serve as the "Source of Truth" for both firmware and frontend developers.

In your GitHub, we organized the mock API to follow the **Redfish URI Hierarchy**. Each folder represents a resource path, and the `index.json` contains the actual data payload.

**Key Directory Mapping:**

- `/redfish/v1/Chassis/rackmount1` -> Physical hardware view.
	`/redfish/v1/Chassis/rackmount1/sensors`
    `/redfish/v1/Chassis/rackmount1/thermal`
- `/redfish/v1/Systems/system1` -> Logical computing view.

#### 1. Logical View (`Systems`)

**Goal:** Provide the user with a summary of the server’s compute capability and its current power state.

- **Path:** `/redfish/v1/Systems/system`
- **Key Fields:** `PowerState`, `ProcessorSummary`, `MemorySummary`.
- [🔗 View system.json](.\mock-api\systems\system1\index.json)

#### 2. Physical View (`Chassis`)

**Goal:** Identify the physical asset and its health.

- **Path:** `/redfish/v1/Chassis/chassis`  
- **Key Fields:** `Manufacturer`, `SerialNumber`, `Health`.
- [🔗 View chassis.json](.\mock-api\chassis\rackmount1\index.json)

#### 3. Environmental View (`Thermal` & `Sensors`)

**Goal:** Expose real-time data from the hardware sensors (Temperatures, Fan RPMs).

- **Path:** `/redfish/v1/Chassis/chassis/Thermal`
- **Key Fields:** `ReadingCelsius`, `UpperThresholdCritical`.
- [🔗 View thermal.json](.\mock-api\chassis\rackmount1\thermal\index.json)
- [🔗 View sensors.json](.\mock-api\chassis\rackmount1\sensors\index.json)

---

### 3. Rapid Testing with REST Client (`test.http`)

Instead of writing full Python scripts every time, we use the `test.http` file (common in VS Code) to perform quick "One-Click" API testing.

**File: `test.http`**

HTTP

```
# ==========================================================
# Day 1: Redfish Northbound API Verification
# ==========================================================

# 1. Configuration
@rest-client.verifySSL = false
@baseUrl = https://127.0.0.1:2443
@auth = Basic root 0penBmc
@contentType = application/json

### 
# @name ServiceRoot
# 2. Entry Point (Service Root)
# Purpose: Verify the BMC is alive and discover available resources.
GET {{baseUrl}}/redfish/v1
Authorization: {{auth}}

---

###
# @name SystemView
# 3. Logical View (Systems)
# Purpose: Check CPU/RAM summary and Power State (On/Off).
GET {{baseUrl}}/redfish/v1/Systems/system
Authorization: {{auth}}

---

###
# @name PhysicalView
# 4. Physical View (Chassis)
# Purpose: Check Serial Number, Manufacturer, and Model.
GET {{baseUrl}}/redfish/v1/Chassis/chassis
Authorization: {{auth}}

---

###
# @name ThermalView
# 5. Environmental View (Thermal)
# Purpose: Verify Fan Speeds (RPM) and Temperature readings.
GET {{baseUrl}}/redfish/v1/Chassis/chassis/Thermal
Authorization: {{auth}}

---

###
# @name SensorList
# 6. Detailed Sensor List
# Purpose: Get the list of every individual sensor on the I2C bus.
GET {{baseUrl}}/redfish/v1/Chassis/chassis/Sensors
Authorization: {{auth}}

---

###
# @name BMCManager
# 7. Manager View (The BMC Hardware)
# Purpose: Verify Firmware Version and Management Status.
GET {{baseUrl}}/redfish/v1/Managers/bmc
Authorization: {{auth}}
```

### 🖱️ How to use this for your Study

1. Ensure your **Ubuntu OpenBMC** (http://127.0.0.1:2443) is running.
    
2. **Install Extension**: Go to the VS Code Extensions view and search for **"REST Client"** by Huachao Mao.
    
3. **Open the file** `test.http` in VS Code. 
    
4. Click the small blue **"Send Request"** text above any of the `GET` or `POST` commands.
    
5. **Compare**: A new pane will open on the right showing the **HTTP Response**. Look at the response on the right side of the screen.
    
    - Does the `SerialNumber` match what you put in your `chassis.json` mockup?
        
    - Does the `FirmwareVersion` match your expectations?

---

### 4. Automated Retrieval (`get_sensor.py`)

This Python script automates the data extraction, which is useful for PMs to verify that the "Reading" values match the Hardware Spec.

**File: `get_sensor.py`**

Python

```
import requests
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def verify_bmc_identity():
    # Target the Manager (The BMC itself) - this always exists!
    URL = "https://127.0.0.1:2443/redfish/v1/Managers/bmc"
    AUTH = ('root', '0penBmc')

    print(f"--- Connecting to BMC Manager at {URL} ---")
    
    try:
        response = requests.get(URL, auth=AUTH, verify=False, timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            print("✅ Day 1 Success: Northbound API is LIVE.")
            print(f"BMC Model: {data.get('Model')}")
            print(f"Firmware:  {data.get('FirmwareVersion')}")
            print(f"Status:    {data.get('Status', {}).get('Health')}")
        else:
            print(f"FAILED: BMC found, but returned {response.status_code}")
            
    except Exception as e:
        print(f"ERROR: Connection refused. Is the BMC running? {e}")

if __name__ == "__main__":
    verify_bmc_identity()
```

---

### 📦 Summary for GitHub

By including these folders and the `test.http` file, your GitHub will show that:

1. You understand the **standardized URI paths** for both Systems and Chassis.
    
2. You know how to use **professional developer tools** (REST Client) for quick verification.
    
3. You can differentiate between **Physical (Chassis)** and **Logical (System)** resource management.
    

---

**Ready to move to Day 2: Hardware Abstraction?** We will see how the **Device Tree** connects these logical JSON fields to the real physical pins on the ARM chip.