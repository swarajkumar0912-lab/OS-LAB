pro@DESKTOP-GB4JHSC:~$ mkdir -p ~/os-lab/s2/2A
pro@DESKTOP-GB4JHSC:~$ ^C
pro@DESKTOP-GB4JHSC:~$ cd ~/os-lab/s2/2A
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ printf "Permission demo\n" > access.txt
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ ls -l access.txt
-rw-r--r-- 1 pro pro 16 Dec 25 07:42 access.txt
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ chmod u=rw,g=r,o= access.txt
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ ls -l access.txt
-rw-r----- 1 pro pro 16 Dec 25 07:42 access.txt
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ chmod 640 access.txt
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ ls -l access.txt
-rw-r----- 1 pro pro 16 Dec 25 07:42 access.txt
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ chmod u+x access.txt
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ ls -l access.txt
-rwxr----- 1 pro pro 16 Dec 25 07:42 access.txt
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ chmod go-w access.txt
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ ls -l access.txt
-rwxr----- 1 pro pro 16 Dec 25 07:42 access.txt
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ chmod 600 access.txt
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ ls -l access.txt
-rw------- 1 pro pro 16 Dec 25 07:42 access.txt
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ id
uid=1000(pro) gid=1000(pro) groups=1000(pro),4(adm),24(cdrom),27(sudo),30(dip),46(plugdev),100(users)
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ ls -l access.txt
-rw------- 1 pro pro 16 Dec 25 07:42 access.txt
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ chown "$(id -un):$(id -gn)" access.txt
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ ls -l access.txt
-rw------- 1 pro pro 16 Dec 25 07:42 access.txt
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ (umask 022; mkdir -p mask022; touch mask022/new.txt; ls -ld mask022; ls -l mask022/new.txt)
drwxr-xr-x 2 pro pro 4096 Dec 25 07:47 mask022
-rw-r--r-- 1 pro pro 0 Dec 25 07:47 mask022/new.txt
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ (umask 077; mkdir -p mask077; touch mask
077/new.txt; ls -ld mask077; ls -l mask077/new.txt)
drwx------ 2 pro pro 4096 Dec 25 07:48 mask077
-rw------- 1 pro pro 0 Dec 25 07:48 mask077/new.txt
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ ps
    PID TTY          TIME CMD
    310 pts/0    00:00:00 bash
    637 pts/0    00:00:00 ps
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ ps -f
UID          PID    PPID  C STIME TTY          TIME CMD
pro          310     307  0 07:42 pts/0    00:00:00 -bash
pro          641     310  0 07:48 pts/0    00:00:00 ps -f
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ top
top - 07:49:42 up 7 min,  1 user,  load average: 0.14, 0.08, 0.02
Tasks:  26 total,   1 running,  25 sleeping,   0 stopped,   0 zombie
%Cpu(s):  0.0 us,  0.0 sy,  0.0 ni,100.0 id,  0.0 wa,  0.0 hi,  0.0 si,  0.
MiB Mem :   3760.8 total,   3137.9 free,    434.8 used,    260.5 buff/cache
MiB Swap:   1024.0 total,   1024.0 free,      0.0 used.   3326.0 avail Mem

    PID USER      PR  NI    VIRT    RES    SHR S  %CPU  %MEM     TIME+
      1 root      20   0   24592  15452  11540 S   0.0   0.4   0:01.28
      2 root      20   0    3820   2520   2392 S   0.0   0.1   0:00.02
      3 root      20   0    3680   2220   2120 S   0.0   0.1   0:00.00
      8 root      20   0    3820   2296   2184 S   0.0   0.1   0:00.00
     48 root      19  -1   58856  23832  22548 S   0.0   0.6   0:00.25
     84 systemd+  20   0   22448  14508  12016 S   0.0   0.4   0:00.10
     95 root      20   0   35100  12104   9296 S   0.0   0.3   0:00.47
    125 root      20   0    2888   2012   1884 S   0.0   0.1   0:00.20
    135 root      20   0    4472   3076   2836 S   0.0   0.1   0:00.02
    139 message+  20   0    8808   5452   4768 S   0.0   0.1   0:00.12
    152 root      20   0   44116  29824  14688 S   0.0   0.8   0:00.57
    160 root      20   0   18464   9572   8320 S   0.0   0.2   0:00.17
    164 root      20   0 1866288  13752  10808 S   0.0   0.4   0:00.21
    172 syslog    20   0  220552   6004   4724 S   0.0   0.2   0:00.12
    249 root      20   0  123484  32640  18036 S   0.0   0.8   0:00.39
    267 root      20   0    5492   2836   2648 S   0.0   0.1   0:00.01
    269 _chrony   20   0   20424   6356   5576 S   0.0   0.2   0:00.06
    273 _chrony   20   0   12096   2340   1696 S   0.0   0.1   0:00.01
    305 root      20   0    3828   1488   1364 S   0.0   0.0   0:00.00
    307 root      20   0    3896   1556   1364 S   0.0   0.0   0:00.03
    310 pro       20   0    6268   5592   3916 S   0.0   0.1   0:00.12
    312 root      20   0    8652   5616   4768 S   0.0   0.1   0:00.03
    375 pro       20   0   22380  13348  11052 S   0.0   0.3   0:00.17
    377 pro       20   0   22944   4116   2112 S   0.0   0.1   0:00.00
    407 pro       20   0    6136   5476   3928 S   0.0   0.1   0:00.02
    645 pro       20   0    8176   6012   3900 R   0.0   0.2   0:00.02










pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ ^C
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ sleep 120 &
[1] 657
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ jobpid=$!
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ ps -p "$jobpid"
    PID TTY          TIME CMD
    657 pts/0    00:00:00 sleep
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ jobs -l
[1]+   657 Running                    sleep 120 &
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ fg
sleep 120

# Press Ctrl+Z to suspend
^Z
[1]+  Stopped                    sleep 120
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ jobs
[1]+  Stopped                    sleep 120
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ bg
[1]+ sleep 120 &
[1]+  Done                       sleep 120
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ jobs
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ kill "$jobpid"
-bash: kill: (657) - No such process
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ wait "$jobpid"
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ jobs
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ #!/usr/bin/env bash
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ cat backup.sh
cat: backup.sh: No such file or directory
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ set -u
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ mkdir -p backup || exit 1
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ count=0
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ chmod u+x bachup.sh
chmod: cannot access 'bachup.sh': No such file or directory
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ mkdir -p ~/os-lab/s2/2B/script-lab
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2A$ cd ~/os-lab/s2/2B/script-lab
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2B/script-lab$ t
t: command not found
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2B/script-lab$ touch a.txt b.txt
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2B/script-lab$ chmod u+x backup.sh
chmod: cannot access 'backup.sh': No such file or directory
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2B/script-lab$ ./backup.sh
-bash: ./backup.sh: No such file or directory
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2B/script-lab$
pro@DESKTOP-GB4JHSC:~/os-lab/s2/2B/script-lab$ ./backup.sh
-bash: ./backup.sh: No such file or directory