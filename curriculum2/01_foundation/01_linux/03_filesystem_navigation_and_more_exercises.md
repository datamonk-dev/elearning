## Reflect on This
Here are some reflection questions to consider after completing the exercises in each section.

### After Section 1: Command-Line Navigation

- Why is the `rm -r` command considered dangerous? What simple precaution can you take before running it to avoid deleting the wrong directory?
- Think of a real-world scenario where you would need to view a very large log file on a server. Would you use `cat` or `less`? Why?
- How can using wildcards (`*` and `?`) significantly speed up your workflow when you need to move, copy, or delete a specific subset of files in a directory with hundreds of items?
- What is the difference between an absolute path (e.g., `/home/user/project`) and a relative path (e.g., `../project`)? When is it better to use one over the other?

### After Section 2: Process Management & Environment

- When a graphical application freezes, which command would you use first to try and stop it (`kill` or `pkill`)? Why? What would be your last resort signal if the first attempt doesn't work?
- Why is it a bad idea to add a directory like `/tmp` to your `$PATH`? - What are the potential security implications of modifying your `$PATH` carelessly?
- An `alias` can save you a lot of typing. Think of three repetitive commands you might use often and write the alias commands you would add to your `.bashrc` file.
- What is the fundamental difference between `du -sh` and `df -h`? When would you use one over the other to diagnose a "disk full" error?


### Final Project: Setting Up a Development Workflow

This is the output of an ls command from the root of a full-stack project folder. 

```
Permissions Size User   Date Modified Name
drwxrwxr-x     - rgupta 30 May 22:03   app
drwxrwxr-x     - rgupta 30 May 22:03   bin
drwxrwxr-x     - rgupta 30 May 22:03   config
drwxrwxr-x     - rgupta 30 May 22:03   db
drwxrwxr-x     - rgupta 30 May 22:03   lib
drwxrwxr-x     - rgupta 30 May 22:03   log
drwxrwxr-x     - rgupta 30 May 22:03   public
drwxrwxr-x     - rgupta 30 May 22:03   spec
drwxrwxr-x     - rgupta 30 May 22:03   tmp
drwxrwxr-x     - rgupta 30 May 22:03   vendor
.rw-rw-r--   712 rgupta 30 May 22:03   app.json
.rw-rw-r--   160 rgupta 30 May 22:03   config.ru
.rw-rw-r--  2.5k rgupta 30 May 22:03   CONTRIBUTING.md
.rw-rw-r--   294 rgupta 30 May 22:03   env.sample
.rw-rw-r--  3.5k rgupta 30 May 22:03   esbuild.config.mjs
.rw-rw-r--  2.5k rgupta 30 May 22:03   Gemfile
.rw-rw-r--   17k rgupta 30 May 22:03   Gemfile.lock
.rw-rw-r--  1.1k rgupta 30 May 22:03   license.txt
.rw-rw-r--  1.4k rgupta 30 May 22:03   package.json
.rw-rw-r--   111 rgupta 30 May 22:03   postcss.config.js
.rw-rw-r--   107 rgupta 30 May 22:03   Procfile
.rw-rw-r--   139 rgupta 30 May 22:03   Procfile.dev
.rwxrwxr-x   227 rgupta 30 May 22:03   Rakefile
.rw-rw-r--  1.4k rgupta 30 May 22:03   README.md
.rw-rw-r--  2.4k rgupta 30 May 22:03   tailwind.config.js
.rw-rw-r--  254k rgupta 30 May 22:03   yarn.lock
```


While working on a big project you will be creating a similar kind of project structure for your project each folder having different kind of files such as source code, logs, environment variables, tests, dependencies.

The Task is to 
- Recreate the above project structure in a new folder. 
- Make sure to differentiate between files and directories. 
- Can you make a guess which directory is intended for what ? Which file is used for what purpose ?
- (Investigate) Some files use extensions while other not. Why ?

