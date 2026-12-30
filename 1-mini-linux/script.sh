#!/bin/bash
echo "==========================================" 
echo " SYSTEMINFO - LINUX" 
echo "==========================================" 
echo "" 

echo "[*] --- Användare med aktivt shell---" 
cat /etc/passwd | grep "sh$" 
w -c

echo ""
echo "=== SYSTEMINFORMATION ==="

echo "1. Aktuell användare:"
whoami

echo "2. Operativsystem:"
uname -a

echo "3. Systemets drifttid:"
uptime

echo "4. Diskutrymme:"
df -h

echo "5. Minnesanvändning:"
free -h

echo "6. Nätverksinformation:"
ip a

echo "7. Aktiva processer:"
ps aux

echo "8. Systemets datum och tid:"
date

echo "9. Datornamn:"
hostname

echo "10. Inloggade användare:"
who

