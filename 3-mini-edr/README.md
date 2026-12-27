\# Övning 3 - AV/EDR Malware Test i Windows



\## Beskrivning



I denna övning har jag arbetat med att testa hur Microsoft Defender

reagerar på en känd antivirustestsignatur i Windows.



Jag har skapat ett Python-skript som kontrollerar operativsystemet,

beräknar SHA-256 för EICAR-testsignaturen och genererar en länk

till VirusTotal.



Skriptet skapar även en EICAR-testfil och kontrollerar om filen

fortfarande finns kvar efter att antivirusprogrammet fått tid

att reagera.



Jag har också skapat ett PowerShell-skript som hämtar säkerhetsloggar

från Microsoft Defender, särskilt Event ID 1116 och 1117.



Syftet med övningen är att förstå hur antivirusprogram upptäcker

kända signaturer, hur säkerhetshändelser loggas och hur resultaten

kan verifieras och dokumenteras.



EICAR är en ofarlig testsignatur och används endast i utbildningssyfte.



\## Användning



\### Förutsättningar



\- Windows 11

\- Python 3

\- Windows PowerShell

\- Microsoft Defender Antivirus



\### 1. Kör Python-skriptet



Öppna PowerShell i katalogen 3-mini-edr och kör:



```powershell

python av-test.py

```



Skriptet kontrollerar operativsystemet, beräknar SHA-256

för EICAR-testsignaturen och visar en VirusTotal-länk.



Därefter skapas testfilen AV-TEST-NOT-DANGEROUS.txt

i Windows tillfälliga katalog.



Skriptet väntar tre sekunder och försöker sedan läsa

filen för att kontrollera om den finns kvar.



\### 2. Kör PowerShell-skriptet



Öppna PowerShell i katalogen 3-mini-edr och kör:



```powershell

.\\get-telemetry.ps1

```



Skriptet hämtar de fyra senaste händelserna med

Event ID 1116 och 1117 från Microsoft Defenders

Operational-logg.



Resultatet visar tidpunkt, händelse-ID och loggmeddelande.



\### Säkerhet



Testet använder endast EICAR, som är en ofarlig testsignatur.



Testet ska utföras i en kontrollerad miljö med

antivirusprogrammet aktiverat.



\## Testresultat



Testdatum: 2026-12-27



\### EICAR och VirusTotal



Python-skriptet genererade följande SHA-256-hash:



275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f



VirusTotal identifierade EICAR-testsignaturen.



\- Filstorlek: 68 byte

\- Säkerhetsleverantörer som flaggade filen: 66 av 68

\- Testfil: AV-TEST-NOT-DANGEROUS.txt



\### Microsoft Defender



Vid den första körningen av Python-skriptet kunde

EICAR-testfilen fortfarande läsas efter tre sekunder.



Microsoft Defender rapporterade att antivirus och

realtidsskydd var aktiverade.



När jag genomförde en manuell genomsökning med

Microsoft Defender upptäcktes testfilen och

placerades i karantän.



Registrerat hotnamn: Virus:DOS/EICAR\_Test\_File



ThreatID: 2147519003



Åtgärd: Karantän



Åtgärdsstatus: No additional actions required



Felkod: 0x00000000



\### Windows Defender Telemetri



PowerShell-skriptet get-telemetry.ps1 hämtade följande

händelser från Windows Defender Operational-loggen:



\- Event ID 1116: Hot upptäckt 2026-12-27 kl. 14:13:50

\- Event ID 1117: Karantänåtgärd 2026-12-27 kl. 14:14:41



Detta bekräftar att Microsoft Defender registrerade

både upptäckten och åtgärden mot EICAR-testfilen.



\### Slutsats



Testet visar att Microsoft Defender kunde identifiera

och hantera EICAR-testsignaturen vid en manuell genomsökning.



Den första kontrollen visade däremot att filen fortfarande

kunde läsas trots att realtidsskyddet var aktiverat.



Det är därför viktigt att verifiera säkerhetsfunktioner

genom både praktiska tester och analys av säkerhetsloggar.



\## Bevisbild



Följande bild visar körningen av Python- och PowerShell-skripten,

VirusTotal-resultatet samt Microsoft Defenders karantänåtgärd.



!\[Bevis från AV/EDR-testet](dump.png)

