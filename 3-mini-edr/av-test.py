import platform
import hashlib
import tempfile
import os
import time

system = platform.system()

if system == "Windows":
    print("Windows upptäckt. Skriptet fortsätter...")
elif system == "Linux":
    print("Linux upptäckt. Detta skript är avsett för Windows.")
    exit()
elif system == "Darwin":
    print("macOS upptäckt. Detta skript är avsett för Windows.")
    exit()
else:
    print(f"Okänt operativsystem ({system}). Detta skript är avsett för Windows.")
    exit()

# EICAR-testsignatur för antiviruskontroll
eicar_str = r"X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*"
sha256_hash = hashlib.sha256(eicar_str.encode("utf-8")).hexdigest()
print(f"[*] EICAR SHA-256 : {sha256_hash}")
print(f"[*] VirusTotal    : https://www.virustotal.com/gui/file/{sha256_hash}")

# Filnamn för antivirus-testet
filnamn = "AV-TEST-NOT-DANGEROUS.txt"
filnamn = os.path.join(tempfile.gettempdir(), filnamn)

# Skapa EICAR-testfilen
try:
    with open(filnamn, "w", encoding="utf-8") as f:
        f.write(eicar_str)
except OSError as e:
    print(f"[!!!] Testfilen kunde inte skapas: {e}")
    print("[*] Antivirus eller filsystemet kan ha blockerat skrivningen.")
    exit()
# Vänta på antivirusprogrammets respons
time.sleep(3)
# Kontrollera om EICAR-testfilen fortfarande kan läsas
try:
    with open(filnamn, "r", encoding="utf-8") as f:
        fil_innehall = f.read()
    if fil_innehall == eicar_str:
        print("[!] EICAR-testfilen finns kvar och innehållet är oförändrat.")
    else:
        print("[!] Testfilen finns kvar men innehållet har ändrats.")
except Exception as e:
    print("[!!!] EICAR-testfilen kunde inte läsas!")
    print(f"[!!!] Felmeddelande: {e}")
    print("[*] Filen kan ha tagits bort eller satts i karantän av antivirusprogrammet.")



