2A. Inspect and Modify Permissions
mkdir -p ~/os-lab/s2/2A
cd ~/os-lab/s2/2A
printf "Permission demo\n" > access.txt
ls -l access.txt
chmod u=rw,g=r,o= access.txt
ls -l access.txt
chmod 640 access.txt
ls -l access.txt
2A. Symbolic vs Octal, Ownership (chown), and umask
chmod u+x access.txt
ls -l access.txt
chmod go-w access.txt
ls -l access.txt
chmod 600 access.txt
ls -l access.txt

id
ls -l access.txt
chown "$(id -un):$(id -gn)" access.txt
ls -l access.txt

(umask 022; mkdir -p mask022; touch mask022/new.txt; ls -ld mask022; ls -l mask022/new.txt)
(umask 077; mkdir -p mask077; touch mask077/new.txt; ls -ld mask077; ls -l mask077/new.txt)
2B. Process Monitoring and Job Control
ps
ps -f
top

sleep 120 &
jobpid=$!
ps -p "$jobpid"
jobs -l
fg
# Press Ctrl+Z to suspend
jobs
bg
jobs
kill "$jobpid"
wait "$jobpid"
jobs
2B. Automatic File Backup Script (script-lab/backup.sh)
#!/usr/bin/env bash
set -u
mkdir -p backup || exit 1
count=0
for file in *.txt; do
    [ -f "$file" ] || continue
    if [ -e "backup/$file" ]; then
        printf 'Skipped: %s (exists)\n' "$file"
    elif cp -- "$file" backup/; then
        printf 'Copied: %s\n' "$file"
        count=$((count + 1))
    else
        printf 'Copy failed: %s\n' "$file" >&2
        exit 1
    fi
done
printf 'Files copied: %d\n' "$count"
2B. Running backup.sh
mkdir -p ~/os-lab/s2/2B/script-lab
cd ~/os-lab/s2/2B/script-lab
touch a.txt b.txt
chmod u+x backup.sh
./backup.sh
ls backup
./backup.sh