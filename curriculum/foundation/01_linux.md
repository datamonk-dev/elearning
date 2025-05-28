# Why Linux ?
If you are like me, you may have used windows in your school classroom, for personal projects, entertainment and even for your coding assignments. You may have had no problem with it so far. So, why suddenly throw away what is working and move to linux, you may ask!

The answer is very simple. We are engineers, not a casual user of the operating system. As an engineer resposnsible for architecting complex distributed systems like google's search engine, facebook's feed server, we need to know all bout the machine, that is running the code. More we know about the machine and operating system, better we can use it to solve our problem effeciently and effectively. Linux is one of the very few free and open-source operating systems available today. 

``` Note
What is FOSS(Free and Open-source software)?

Foss software is a software that is 
- Open-source: Source code is available for anyone to look at and inspect. windows and macos are not open-source 
- Free (as in libre): User is free to modify as they wish. If you want to change the code of software, you can. There is no legal consequences for doing so.
- Free (No cost): You don't have to pay anything to use the software. As a user, you don't even have to buy the license.

```
And, because of this unique nature of linux, It is 
- Used in android operating sysetem.
- Used in most non-apple consumer devices (e.g. routers, setup box etc,.)
- 98 % of all servers use linux operating system. 

So, as a developer, it becomes very important to be intimately familiar with linux operating system. You never know, when you will have to fix a software running on a linux server. (Hopefully, very soon :) )

Linux in 100 seconds: https://www.youtube.com/watch?v=rrB13utjYV4


# Linux and Bash Fundamentals
With that, Let's dive into some useful commands and utilities we will be using on a daily basis when using linux.

## 1. Command-Line Navigation

Linux follows convention for storing different kinds of files (such as system binary, logs, configuration, user files ) in different places. The diagram below outlines some of the folders used by linux for these purposes.

![Linux Directories](./img/linux_directories.png)

Watch the full video here: https://www.youtube.com/watch?v=42iQKuQodW4


In this chapter, we will dig into commands related to folder structure and   file navigation in a linux operating system. 

### Command Explanations:

* `pwd`: Prints the current working directory.
* `ls`: Lists files and directories.
* `cd`: Changes the directory.
* `mkdir`: Creates new directories.
* `cp`: Copies files or directories.
* `mv`: Moves or renames files or directories.
* `rm`: Removes files or directories.
* `cat`: Concatenates and displays file content.
* `less`: Views file content one screen at a time.
* `head`: Displays the beginning of a file.
* `tail`: Displays the end of a file.
* `*`: Wildcard for multiple characters.
* `?`: Wildcard for a single character.

### Examples

```bash
pwd
ls
ls -l
ls -a
cd /etc
cd ..
mkdir notes
cp file1.txt backup/
mv old.txt archive/
rm temp.txt
rm -r temp_folder/
cat file.txt
less file.txt
head -n 10 file.txt
tail -n 10 file.txt
ls *.txt
ls doc?.md
```

### Exercises

1. Create a directory and navigate into it:

```bash
mkdir practice
cd practice
pwd
```

Expected output: `/home/username/practice`

2. Create and copy files:

```bash
touch file1.txt file2.txt
mkdir backup
cp file1.txt backup/
```

Expected output: `file1.txt` exists inside `backup/`

3. View permissions:

```bash
ls -la
```

Expected output includes permissions like `-rw-r--r--`

4. View file with cat and less:

```bash
cat file1.txt
less file1.txt
```

Expected output: file contents displayed

5. Try wildcard matches:

```bash
ls *.txt
ls file?.txt
```

Expected output: matched files listed

## 2. Process Management & Environment
Every program running on the linux machine spawns a process. Sometime a program will spawn multiple procesees. Each chrome tab you open, will create a new process with its own allocated RAM and CPU threads. Each extension running will have its own process(es). Optimizing resource allocation requires a good understanding of these processes. 

In the section below, we will look into some coomands that allow us to view and manage process running on the system. Think of it as a linux alternative of windows Task manager.

### Command Explanations:

* `top`: Displays real-time process activity.
* `htop`: Enhanced interactive process viewer.
* `ps aux`: Displays running processes.
* `kill`: Terminates processes by PID.
* `echo $PATH`: Displays current PATH environment variable.
* `export`: Sets environment variables.
* `history`: Shows command history.
* `neofetch`: Displays system information.
* `df -h`: Shows disk space in human-readable form.
* `du -sh`: Displays size of a directory.
* `lscpu`: Displays CPU architecture.
* `.bashrc`: Bash shell configuration file for interactive shells.
* `.bash_profile`: Shell config file executed during login.

### Examples

```bash
top
htop
ps aux
grep bash
kill -9 1234
echo $PATH
export PATH=$PATH:~/bin
history
!100
neofetch
df -h
du -sh ~
lscpu
```

### Exercises

1. Find your terminal's PID:

```bash
top
```

Expected output: PID list with the terminal process

2. Check bash processes:

```bash
ps aux | grep bash
```

Expected output: list of bash processes

3. Add alias to .bashrc:

```bash
echo "alias ll='ls -la'" >> ~/.bashrc
source ~/.bashrc
ll
```

Expected output: directory listing in long format

4. Use history:

```bash
history
```

Expected output: command history

5. View disk and CPU:

```bash
df -h
lscpu
```

Expected output: disk usage and CPU information

## 3. File & Directory Management
In linux, an operating system can be used by multiple users with different roles and permissions. Certain system file can only be accessed by superadmin, while u 
ser file can be accessed by the user. These security features allows administrator to make the operating system secure and safe.

In this section, we will look at more utilities to find a file, finding a pattern in file etc.

### Command Explanations:

* `chmod`: Changes file permissions.
* `find`: Searches files and directories.
* `grep`: Searches file contents for matching patterns.
* `tree`: Displays directory structure in tree format.
* `ln -s`: Creates symbolic links.
* `which`: Shows path of executable.
* `ssh`: Connects to a remote server securely.

### Examples

```bash
chmod 755 script.sh
chmod u+x script.sh
ln -s ~/main.py shortcut.py
find . -type f -name "*.txt"
find / -size +100M
grep "error" logs.txt
grep -r "TODO" ~/projects/
tree -L 2
tree -d
which python3
ssh user@ip_address
```

### Exercises

1. Change file permissions:

```bash
touch secret.txt
chmod 700 secret.txt
ls -l secret.txt
```

Expected output: `-rwx------`

2. Find `.sh` files:

```bash
find ~ -type f -name "*.sh"
```

Expected output: list of `.sh` files in home directory

3. Search in `.log` files:

```bash
grep "error" *.log
```

Expected output: lines containing "error"

4. View tree structure:

```bash
tree
```

Expected output: directory tree

5. Connect using ssh:

```bash
ssh user@remote_host
```

Expected output: remote login (if host available)

## 4. Text Editors: Vim & Nano
Linux comes pre-installed with command line editor such as nano and vi. They are 
very useful in managing the system files. You maybe using some GUI based editors such as VS Code, Notepad, or sublime. Knowing a command line editor is very useful. Some use it for productivity boost, while others have no choice. often on servers GUI based editiors are not availble. While debugging on development/testing servers, you cann't install any tools.


### Command Explanations:

* `vim`: A powerful modal text editor.
* `nano`: A user-friendly text editor for beginners.
* `vimtutor`: Interactive Vim tutorial.

### Examples

```bash
nano notes.txt
vim readme.md
vimtutor
```

### Exercises

1. Use nano:

```bash
nano myfile.txt
```

Expected output: creates file, saves content

2. Use vim:

```bash
vim test.md
```

Expected output: file saved after editing with `:wq`

3. Run vimtutor:

```bash
vimtutor
```

Expected output: guided vim tutorial

## 5. Redirection & Piping
As per the [Unix/Linux philosphy](https://en.wikipedia.org/wiki/Unix_philosophy), there are a lot of small programs written and they were expected to work well with each other. To solve a somplex problem, the user is expected to combine these tasks with each other through redirection and piping. 

for example to find unique names in file of name, you will need to combine `sort` and `uniq` commands.

### Command Explanations:

* `>`: Redirects output to a file (overwrite).
* `>>`: Redirects output to a file (append).
* `<`: Redirects input from a file.
* `|`: Pipes output of one command into another.
* `wc`: Word, line, and byte count.
* `sort`: Sorts lines of text.
* `uniq`: Filters duplicate lines.
* `grep`: Searches text using patterns.

### Examples

```bash
ls > files.txt
echo "line" >> files.txt
wc -l < files.txt
ps aux | grep ssh
cat file.txt | sort | uniq
wc -l file.txt
sort data.txt | uniq -c
```

### Exercises

1. Redirect output:

```bash
ls > list.txt
cat list.txt
```

Expected output: list of files written in `list.txt`

2. Append text:

```bash
echo "another line" >> list.txt
cat list.txt
```

Expected output: `another line` at the bottom

3. Count lines:

```bash
wc -l < list.txt
```

Expected output: number of lines

4. Remove duplicates:

```bash
echo -e "a\nb\na" > dupes.txt
sort dupes.txt | uniq
```

Expected output:

```
a
b
```

## 6. Help & Docs
Linux was created in 1990s, before internet was mainstream. A user was expected to use the system by itself. So, The operating shipped a manual with itself. So, you  could ideally develop a sofwtare and navigate througj the operating system without an internet connection. 

The section below will talk about `man` and `help` command that you can use on any command to pull up the manual.

### Command Explanations:

* `man`: Displays manual for commands.
* `help`: Displays help for shell builtins.
* `--help`: display help for third party tools like python, sqlite3 etc.

### Examples

```bash
man ls
help cd
help export
help
```

### Exercises

1. Read `man` for a command:

```bash
man grep
```

Expected output: grep manual with options

2. Try help:

```bash
help history
```

Expected output: history usage info


3. Try `--help`
```bash
python3 --help 
sqlite3 --help
```

## Resources

- [Bash Shell Cheat Sheet (PDF)](https://hpc.ua.edu/wp-content/uploads/2022/02/Linux_bash_cheat_sheet.pdf)
- [Linux File Hierarchy](https://www.geeksforgeeks.org/linux-file-hierarchy-structure/)
- [Understanding .bashrc vs .bash_profile](https://linuxize.com/post/bashrc-vs-bash-profile/)
- [Add to PATH Guide (PhoenixNAP)](https://phoenixnap.com/kb/linux-add-to-path)
- [Neofetch Overview](https://ioflood.com/blog/neofetch-linux-command/)
- [Using lscpu Command](https://www.geeksforgeeks.org/how-to-use-linux-lscpu-command/)
- [df and du Usage Examples](https://www.geeksforgeeks.org/du-command-linux-examples/)
- [Linux File Permissions Explained](https://www.redhat.com/en/blog/linux-file-permissions-explained)
- [Grep Command Tutorial](https://www.geeksforgeeks.org/grep-command-in-unixlinux/)
- [Find Command Tutorial](https://www.geeksforgeeks.org/find-command-in-linux-with-examples/)
- [Tree Command Examples](https://www.tecmint.com/linux-tree-command-examples/)
- [SSH Command Basics](https://www.ssh.com/academy/ssh/command)
- [Vim Cheat Sheet](https://vim.rtorr.com/)
- [Nano Cheat Sheet](https://www.nano-editor.org/dist/latest/cheatsheet.html)
- [Redirection in Shell](https://www.redhat.com/en/blog/redirect-shell-command-script-output)
- [Piping in Linux](https://www.geeksforgeeks.org/piping-in-unix-or-linux/)
- [Using man Pages](https://www.geeksforgeeks.org/man-command-in-linux-with-examples/)
- [Bash Built-ins Documentation](https://www.gnu.org/software/bash/manual/html_node/Bash-Builtins.html)

