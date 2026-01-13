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