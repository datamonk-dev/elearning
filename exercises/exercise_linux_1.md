
#  Linux Fundamentals - Exercises & Projects

---

## **Unit 1: Linux in Everyday Life**

### Exercises:

---

### **Identify Linux Everywhere**

- On your own computer (or a virtual machine), run:

  ```bash
  uname -a
  ```

  and note the distribution.

- On a friend’s device (smart TV, Raspberry Pi, Android phone), find a way to identify if Linux is running under the hood.  
  > *Hint:* Android’s “About phone” → “Kernel version” will spill the beans.

---

### **Basic Command Scavenger Hunt**

- Create a text file called `my_first_commands.txt`. Inside it, write at least five commands (`ls`, `pwd`, `date`, `cal`, `whoami`, etc.) and **show their output** in the file.

- Introduce a deliberate typo (e.g., run `lss` instead of `ls`) and capture the resulting error message.

- Explain why Linux is so snarky about typos.

---

### **Command-Line “Daily To-Do”**

- Using `echo` and output redirection, create a file `daily_todo.txt` with at least five tasks (e.g., “Finish assignment,” “Water plants”).

- Use:

  ```bash
  cat
  grep
  wc
  ```

  to:

  - Count how many lines are in your to-do.
  - Search for a specific word (e.g., “assignment”).
  - Append one more task to the file.

---

## **Unit 2: Finding Files**

### Exercises:

---

### **Basic `find` Magic**

- In your home directory, use:

  ```bash
  find . -name "*.txt"
  ```

  Redirect the results into `found_txt_files.txt`.

- Modify the command to find files larger than 1 MB:

  ```bash
  find . -size +1M
  ```

  How many such files do you have?

---

### **`locate` vs. `find` Showdown**

- Run:

  ```bash
  locate passwd
  ```

  Note the output paths.

- Then:

  ```bash
  sudo updatedb
  locate passwd
  ```

  Explain any differences.

- Use:

  ```bash
  find /etc -type f -mtime -7
  ```

  to list all files in `/etc` modified in the last 7 days.  
  What did you change in `/etc` recently?

---

### **Combining `find` and `grep`**

- Create a directory `project_logs/` and inside it, generate three dummy log files (`log1.txt`, `log2.txt`, `errors.log`) with random text (you can use `echo`). Ensure “ERROR” appears in at least one line in each log.

- Run:

  ```bash
  find project_logs/ -type f -exec grep -H "ERROR" {} \;
  ```

  Save the output to `error_report.txt`.

- Explain how `-H` changes the behavior of `grep`.

---

### **Non-trivial Filters**

- Find all files in `/usr/bin` owned by `root` that are writable by the owner:

  ```bash
  find /usr/bin -user root -perm -u=w
  ```

  Why might writable system binaries be a security risk?

- Compress log files older than 30 days:

  ```bash
  find /var/log -type f -name "*.log" -mtime +30 -exec gzip {} \;
  ```

  Verify one file got compressed.

---

### **Project: “Ultimate File Hunter” Shell Script**

**Objective:** Write a Bash script `file_hunter.sh` that:

- Accepts three command-line arguments:
  1. Directory to search (e.g., `/home/jdoe/`)
  2. File pattern (e.g., `"*.conf"`)
  3. A keyword (e.g., `"password"`)

- Finds all files matching the pattern under the specified directory.

- For each file found, searches for the keyword (case-insensitive).

- Outputs a summary report:
  - Total number of matching files.
  - Number of files containing the keyword.
  - For each “hit,” print:

    ```bash
    <filepath>:<line_number>:<matching line>
    ```

**Example usage:**

```bash
./file_hunter.sh /etc "*.conf" root
```

**Bonus Features (pick at least one):**

- `-t` option for “dry run” mode (no `grep`, just show what would be searched).
- Allow multiple keywords and highlight them in different colors.

**Deliverable:**

- The script file (with `chmod +x`).
- A sample run (`screenshot` or `terminal output`).
- A brief `README`.

---

## **Unit 3: Filesystem Utilities**

### Exercises:

---

### **Disk Usage Detective**

- Run:

  ```bash
  df -h
  ```

  Interpret the columns. Identify the root partition and how full it is.

- Run:

  ```bash
  du -sh ~/Downloads
  du -h ~/Downloads | sort -hr | head -n 3
  ```

  Identify top 3 largest subdirectories.

---

### **Inode Investigation**

- Check inode usage:

  ```bash
  df -i
  ```

  Why might inode exhaustion be bad?

- Create a script `inode_finder.sh` that warns when a mount point has <5% free inodes.

---

### **File Attributes & Permissions**

- For any file (e.g., `~/somefile.txt`), run:

  ```bash
  stat somefile.txt
  ```

  Interpret 3 pieces of info.

- Change permissions in 3 ways:

  ```bash
  chmod 640 somefile.txt
  chmod u+rwx,g+r,o-rwx somefile.txt
  chmod a-x somefile.txt && setfacl -m u:anotheruser:rx somefile.txt
  ```

- Explain when ACLs are necessary.

---

### **Mounting & Unmounting**

- Mount a USB or loopback:

  ```bash
  sudo mount /dev/sdb1 /mnt/usbdrive
  sudo umount /mnt/usbdrive
  ```

- Create dummy loopback:

  ```bash
  dd if=/dev/zero of=loopfile.img bs=1M count=10
  mkfs.ext4 loopfile.img
  ```

  Edit `/etc/fstab` to auto-mount at `/mnt/looptest`.  
  Use comments for clarity.

---

### **Project: “Disk Mastery Dashboard” Mini-App**

**Objective:** Create a script `disk_dashboard.sh` (or `.py`) that outputs:

- Filesystem (mount point)
- Total Size, Used, Available, Use%
- Inodes Used/Free (% used)
- Top 3 largest directories under each mount

**Hints:**

- Use:

  ```bash
  df -h
  df -i
  du
  ```

- Format output using `printf` or columns.

**Deliverable:**

- Script file with executable permissions.
- Sample output in `dashboard_sample.txt`.
- Reflection (3–4 lines) on importance of disk/inode monitoring.

---

## **Unit 4: Installation (Applications) + Maintenance**

### Exercises:

---

### **Package Manager Showdown**

On Ubuntu/Debian:

```bash
sudo apt update
sudo apt install cowsay
```

---

### **Version and Vulnerability Check**

- Check version of a package (e.g., `openssl`):

  ```bash
  openssl version
  apt list --upgradable | grep openssl
  ```

- Show repository info:

  ```bash
  apt show openssh-server
  ```

---

### **Remove & Purge**

Install and remove:

```bash
sudo apt install sl
sudo apt remove sl
sudo apt purge sl
```

Compare what configs remain after `remove` vs `purge`.

---

## **Unit 6: Editor**

### Exercises:

---

### **Vim Basics**

- Open/create `notes.txt`. Do:

  - Insert mode (`i`), type something.
  - Save and quit `:wq`.
  - Delete word `dw`, undo `u`, redo `Ctrl+R`.
  - Search `/Linux`, navigate with `n`.
  - Global replace: `:%s/Linux/FOSS/g`

---

### **Vim Intermediate**

- Vertical split:

  ```vim
  :vsplit notes.txt
  ```

- Navigate: `Ctrl+w + arrow`.

- Record macro:

  ```vim
  qa   " start recording
  gUU  " uppercase line
  q    " stop recording
  3@a  " apply macro to 3 lines
  ```

---

### **Nano/Micro/Other Editors**

- Create config:

  - `~/.nanorc`
  - `~/.config/micro/settings.json`

- Enable syntax highlighting.

- Remap `Ctrl+S` to save.

- Demonstrate search/replace: `Ctrl+\`

---

### **Configuring Your Favorite Editor**

**In Vim:**

- `set number`
- `syntax on`
- `colorscheme desert`

Ensure file exists: `/usr/share/vim/vim*/colors/desert.vim`

**In Nano:**

- Tab size = 4
- Show line numbers
- Enable smooth scrolling

> Explain one use case for Vim macros saving hours of work.

---

## **Unit 7: Desktop Optimization**

### Exercises:

---

### **Tweak Your Desktop Environment**

In GNOME “Tweaks”:

1. Move window title buttons.
2. Change cursor theme.
3. Enable/disable extensions like “Dash to Dock.”

---

### **Reduce Boot Time**

```bash
systemd-analyze blame
sudo systemctl disable bluetooth.service
```

Reboot and compare boot times.

---

### **Customize Panels & Widgets**

- Add widgets (e.g., “Caffeine”).
- Remove two unused ones (e.g., “Trash”).
- Add two helpful ones—justify your choices.

---

### **Performance Tuning**

- Install lightweight WM (e.g., Openbox/i3wm).

- Configure:

  ```bash
  .config/openbox/rc.xml
  ~/.config/i3/config
  ```

- Add:

  1. Keybinding to launch terminal (e.g., `Mod1+Enter`)
  2. Autostart `picom`

- Run:

  ```bash
  free -h
  ```

  Compare RAM usage after login.

---

> **Stress This:** “Google it, but understand it.” Don't just paste random Stack Overflow commands.

---

**Happy hacking — may your `ls` always be colorful, and your `rm` never be accidental.**
