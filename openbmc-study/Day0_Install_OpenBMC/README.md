# OpenBMC Testing Environment Setup on Windows (WSL2)

This guide documents the steps to install and run an OpenBMC emulator using QEMU on Windows Subsystem for Linux (WSL2).

## 1. Prerequisites
Ensure WSL2 and Ubuntu are installed on Windows.
* **Command:** `wsl --install`
* **OS:** Ubuntu 22.04 LTS or 24.04 LTS recommended.

## 2. Install System Dependencies
Update your package list and install the necessary build tools and libraries. Note that `python3-distutils` is replaced by `python3-setuptools` in newer Ubuntu versions.

```bash
sudo apt update
sudo apt install -y git python3 python3-setuptools gcc g++ make file wget \
gawk diffstat bzip2 cpio chrpath zstd lz4 libssl-dev
````

### Fix Missing Shared Libraries

If QEMU fails to launch due to missing `.so` files, install the following:

Bash

```
sudo apt install -y libfdt1 libpixman-1-0 libglib2.0-0 libslirp0
```

## 3. Prepare Working Directory

Create a dedicated folder for your OpenBMC files:

Bash

```
mkdir -p ~/openbmc-test && cd ~/openbmc-test
```

## 4. Download OpenBMC Assets

Download the pre-compiled Romulus (IBM) machine image and the OpenBMC-specific QEMU binary.

Bash

```
# Download the MTD image (The virtual flash drive)
wget [https://jenkins.openbmc.org/job/latest-master/label=docker-builder,target=romulus/lastSuccessfulBuild/artifact/openbmc/build/tmp/deploy/images/romulus/obmc-phosphor-image-romulus.static.mtd](https://jenkins.openbmc.org/job/latest-master/label=docker-builder,target=romulus/lastSuccessfulBuild/artifact/openbmc/build/tmp/deploy/images/romulus/obmc-phosphor-image-romulus.static.mtd)

# Download the QEMU binary and make it executable
wget [https://jenkins.openbmc.org/job/latest-qemu-x86/lastSuccessfulBuild/artifact/qemu/build/qemu-system-arm](https://jenkins.openbmc.org/job/latest-qemu-x86/lastSuccessfulBuild/artifact/qemu/build/qemu-system-arm)
chmod +x qemu-system-arm
```

## 5. Launch the Emulator

Run the following command to start the BMC. This command maps the virtual ports to your local Windows machine.

Bash

```
./qemu-system-arm -m 256 -M romulus-bmc -nographic \
-drive file=./obmc-phosphor-image-romulus.static.mtd,format=raw,if=mtd \
-net nic -net user,hostfwd=:127.0.0.1:2222-:22,hostfwd=:127.0.0.1:2443-:443,hostname=qemu
```

|**Mapping**|**Internal BMC Port**|**Host (Windows) Port**|
|---|---|---|
|**SSH**|22|2222|
|**HTTPS (WebUI)**|443|2443|

## 6. Accessing the Environment

- **Wait Time:** 2–5 minutes for the first boot.
    
- **Console Login:** If the screen stops scrolling, press **Enter**.
    
    - **User:** `root`
        
    - **Password:** `0penBmc`
        
- **Web Interface:** Open `https://localhost:2443` in a Windows browser (ignore the SSL certificate warning).
    
- **SSH Access:** `ssh root@localhost -p 2222`
    

## 7. Useful Commands

- **Exit QEMU:** Press `Ctrl + A`, then release and press `X`.
    
- **Check Services (inside BMC):** `busctl tree`
    
- **Restart Web Server:** `systemctl restart bmcweb`