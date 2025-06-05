# Dual Boot Ubuntu 24.04.2 LTS with Windows 10/11


> **Before You Start:**
>
> * Backup all your important data.
> * Ensure your device has at least 50GB free space.
> * Make sure BitLocker is **disabled**.
> * Disable RAID in BIOS (use AHCI instead).

## Step 1: Download Ubuntu ISO

* [Ubuntu Download Link](https://ubuntu.com/download/desktop)
* [Rufus Download link](https://rufus.ie/en/)

## Step 2: Create a Bootable USB (Using Rufus)

### What You Need:

* USB drive (at least 8GB)
* [Rufus](https://rufus.ie) utility (Download)

### Instructions:

1. Plug in your USB drive.
2. Download and open **Rufus**.
3. In Rufus:

   * **Device**: Select your USB drive.
   * **Boot selection**: Click and select the Ubuntu ISO.
   * **Partition scheme**: `GPT`
   * **Target system**: `UEFI (non-CSM)`
   * **File system**: `FAT32`
4. Click **Start**.
5. When prompted, choose **Write in ISO Image mode (Recommended)**.
6. Wait for it to finish. Eject USB when done.

## Step 3: Prepare Your System

### 1. Disable BitLocker:

* Go to **Control Panel > System and Security > BitLocker Drive Encryption**.
* Click **Turn off BitLocker** and let decryption complete.

### 2. Shrink Windows Partition:

* Press `Windows + X` > **Disk Management**.
* Right-click your main partition (usually C:) > **Shrink Volume**.
* Enter amount to shrink (at least 50,000 MB for 50GB) > **Shrink**.

### 3. Disable Fast Startup:

* Go to **Control Panel > Power Options > Choose what the power button does**.
* Click **Change settings that are currently unavailable**.
* Uncheck **Turn on fast startup** > Save changes.

### 4. Disable Secure Boot (Optional, depends on laptop):

* Reboot and enter BIOS/UEFI (usually `F2`, `DEL`, or `ESC` at startup).
* Go to **Boot** tab.
* Set **Secure Boot** to **Disabled**.
* Set SATA Mode to **AHCI** if RAID is enabled.
* Save and Exit.

## Step 4: Boot from USB

1. Insert bootable USB.
2. Reboot and enter boot menu (usually `F12`, `ESC`, or `F10`).
3. Select your USB device.
4. Choose **Try or Install Ubuntu**.

## Step 5: Install Ubuntu

1. On the desktop, click **Install Ubuntu**.
2. Choose Language > Continue.
3. **Keyboard layout** > Continue.
4. Choose **Normal installation** + check both download and install options > Continue.
5. On "Installation Type":

   * Select **Install Ubuntu alongside Windows Boot Manager**.
   * If not shown, choose **Something else**:

     * Select the free space you created earlier.
     * Click `+` to create:

       * **Root (/)**: ext4, 40GB or more
       * **Swap** (optional): size = RAM if needed
   * DO NOT format the Windows partition.
6. Confirm partitions and proceed.
7. Select your timezone > Continue.
8. Enter your name, computer name, username, password.
9. Click **Continue** and installation begins.

After installation:

* Click **Restart Now**.
* Remove the USB when prompted.

## Step 6: Boot Options

Upon restart, you’ll see **GRUB menu**:

* Select **Ubuntu** to use Linux.
* Select **Windows Boot Manager** to return to Windows.

## Common Issues & Fixes

### Issue: Ubuntu doesn’t detect Windows

* Ensure Windows was installed in **UEFI mode**.
* Ensure Ubuntu USB was created with **GPT partition scheme**.
* Use **Boot Repair** from Ubuntu live session.

### Issue: BitLocker prevents booting Ubuntu

* Always disable BitLocker **before** partitioning.
* If encrypted drives are present, Windows bootloader may fail.

### Issue: No bootable device found

* Re-check BIOS: USB boot enabled, Secure Boot disabled, SATA set to AHCI.

### Issue: Black screen after boot

* Try booting with `nomodeset`:

  * At GRUB menu, press `e`.
  * Replace `quiet splash` with `nomodeset`.
  * Press `F10` to boot.

### Issue: Wi-Fi or drivers not working

* Connect via Ethernet or USB tether.
* Run:

  ```bash
  sudo apt update && sudo apt upgrade
  sudo ubuntu-drivers autoinstall
  ```

---
### Documentation
* [Official Documentation](https://ubuntu.com/tutorials/install-ubuntu-desktop#1-overview)
### Videos
* [How to Dual Boot Ubuntu 24.04 LTS and Windows 10 / 11](https://youtu.be/qq-7X8zLP7g)
* [How to Install Ubuntu 24.04 Latest Version on Windows 10 [Dual Boot Ubuntu & Windows 10]](https://youtu.be/m9G_koazXvE)