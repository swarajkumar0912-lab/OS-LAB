pro@DESKTOP-GB4JHSC:~$ whoami
pro
pro@DESKTOP-GB4JHSC:~$ pwd
/home/pro
pro@DESKTOP-GB4JHSC:~$ bash --version
GNU bash, version 5.3.9(1)-release (x86_64-pc-linux-gnu)
Copyright (C) 2025 Free Software Foundation, Inc.
License GPLv3+: GNU GPL version 3 or later <http://gnu.org/licenses/gpl.html>

This is free software; you are free to change and redistribute it.
There is NO WARRANTY, to the extent permitted by law.
pro@DESKTOP-GB4JHSC:~$ python3 --version
Python 3.14.4
pro@DESKTOP-GB4JHSC:~$ mkdir -p ~/os-lab/s1/1A
pro@DESKTOP-GB4JHSC:~$ cd ~/os-lab/s1/1A
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$ pwd
/home/pro/os-lab/s1/1A
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$ mkdir notes backup
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$ cd notes
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A/notes$ pwd
/home/pro/os-lab/s1/1A/notes
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A/notes$ cd ..
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$ ls
backup  notes
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$ cd /
pro@DESKTOP-GB4JHSC:/$ pwd
/
pro@DESKTOP-GB4JHSC:/$ cd ~/os-lab/s1/1A
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$ touch notes/a.txt
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$ printf "Linux\nShell\nOS\n" > notes/a.txt
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$ cp notes/a.txt backup/a.txt
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$ ls -l notes backup
backup:
total 4
-rw-r--r-- 1 pro pro 15 Dec 25 07:18 a.txt

notes:
total 4
-rw-r--r-- 1 pro pro 15 Dec 25 07:17 a.txt
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$ mv notes/a.txt notes/report.txt
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$ ls -l notes backup
backup:
total 4
-rw-r--r-- 1 pro pro 15 Dec 25 07:18 a.txt

notes:
total 4
-rw-r--r-- 1 pro pro 15 Dec 25 07:17 report.txt
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$ cat notes/report.txt
Linux
Shell
OS
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$ mkdir empty
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$ rmdir empty
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$ rm -i backup/a.txt
rm: remove regular file 'backup/a.txt'?
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$ more notes/report.txt
Linux
Shell
OS
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$ head -n 2 notes/report.txt
Linux
Shell
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$ tail -n 1 notes/report.txt
OS
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$ date
Fri Dec 25 07:20:27 UTC 2026
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$ cal
Command 'cal' not found, but can be installed with:
sudo apt install ncal
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$ who
pro      pts/1        2026-12-25 06:58
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$ whoami
pro
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$ echo "Hello OS"
Hello OS
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$ wc -l notes/report.txt
3 notes/report.txt
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$ sort notes/report.txt
Linux
OS
Shell
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$ grep -n Shell notes/report.txt
2:Shell
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$ find . -name "*.txt"
./notes/report.txt
./backup/a.txt
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$ date > log.txt
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$ echo "Session 1 Completed" >> log.txt
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$ cat log.tx
cat: log.tx: No such file or directory
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$ wc -l < log.tx
-bash: log.tx: No such file or directory
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$ grep -n Shell notes/report.txt | wc -l
1
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$ ls missing-file.txt 2> error.txt
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$ cat error.txt
ls: cannot access 'missing-file.txt': No such file or directory
pro@DESKTOP-GB4JHSC:~/os-lab/s1/1A$
