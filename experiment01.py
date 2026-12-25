whoami
pwd
bash --version
python3 --version
mkdir -p ~/os-lab/s1/1A
cd ~/os-lab/s1/1A
pwd
mkdir notes backup
cd notes
pwd
cd ..
ls
cd /
pwd
cd ~/os-lab/s1/1A
touch notes/a.txt
printf "Linux\nShell\nOS\n" > notes/a.txt
cp notes/a.txt backup/a.txt
mv notes/a.txt notes/report.txt
ls -l notes backup
cat notes/report.txt
mkdir empty
rmdir empty
rm -i backup/a.txt
more notes/report.txt
head -n 2 notes/report.txt
tail -n 1 notes/report.txt
date
cal
who
whoami
echo "Hello OS"
wc -l notes/report.txt
sort notes/report.txt
grep -n Shell notes/report.txt
find . -name "*.txt"

date > log.txt
echo "Session 1 Completed" >> log.txt
cat log.txt
wc -l < log.txt
grep -n Shell notes/report.txt | wc -l
ls missing-file.txt 2> error.txt
cat error.txt