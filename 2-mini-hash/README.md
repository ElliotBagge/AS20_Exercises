# Övning 2 - MD5 Hash Cracker med Hashcat

## Beskrivning

I denna övning har jag arbetat med lösenordsgenerering,
MD5-hashning och lösenordsknäckning.

Jag har använt Python för att generera slumpmässiga numeriska
lösenord och deras MD5-hashvärden.

Jag har sedan testat hashvärdena i CrackStation och använt
Hashcat i Kali Linux för att genomföra en brute-force-attack
med en numerisk mask.

Syftet med övningen är att förstå hur lösenordslängd påverkar
säkerheten och skillnaden mellan uppslagning av hashvärden
och brute-force-attacker.

## Password Policy

I denna övning använder jag följande lösenordspolicy:

- Lösenordslängd: 10 tecken
- Tillåtna tecken: Siffror 0-9
- Antal genererade lösenord: 10
- Slumpgenerering: Python secrets
- Hashalgoritm: MD5

Lösenorden genereras med secrets.choice() för att använda
kryptografiskt säker slumpgenerering.

MD5 används endast i utbildningssyfte eftersom algoritmen
inte är säker för lagring av riktiga lösenord.

## Användning

### 1. Generera MD5-hashar

Skriptet safe-hash.py genererar 10 slumpmässiga numeriska
lösenord med 10 siffror och beräknar deras MD5-hashar.

Kör skriptet med:

```bash
./safe-hash.py
```

För att spara hashvärdena i en textfil:

```bash
./safe-hash.py > my_passwords.txt
```

Observera att kommandot skriver över my_passwords.txt
med nya hashvärden om filen redan finns.

### 2. Knäck MD5-hashar med Hashcat

Skriptet crack-hash.sh använder Hashcat för att genomföra
en maskattack mot numeriska MD5-hashar.

Kör skriptet med:

```bash
./crack-hash.sh my_passwords.txt '?d?d?d?d?d?d?d?d?d?d'
```

Masken består av 10 stycken ?d, där varje ?d
representerar en siffra mellan 0 och 9.

Hashcat testar möjliga kombinationer och visar
vilka lösenord som har knäckts.

## Resultat från CrackStation

Jag testade numeriska lösenord med olika längder
för att undersöka när CrackStation inte längre
kunde hitta motsvarande MD5-hashar.

| Lösenordslängd | Resultat |
|---|---|
| 4 siffror | 3 av 3 hittades |
| 5 siffror | 3 av 3 hittades |
| 6 siffror | 3 av 3 hittades |
| 7 siffror | 3 av 3 hittades |
| 8 siffror | 3 av 3 hittades |
| 9 siffror | 0 av 3 hittades |
| 10 siffror | 0 av 10 hittades |

### Fråga 1: Vid vilken längd kunde CrackStation inte längre knäcka hashvärdena?

I mina tester kunde CrackStation hitta samtliga lösenord
med 4-8 siffror.

Vid 9 siffror kunde CrackStation inte hitta något av
de tre testade lösenorden.

Detta visar att gränsen i mina tester låg vid 9 siffror.

### Fråga 2: Hur påverkar lösenordets längd sannolikheten att det finns i en rainbow table?

Ju längre lösenordet är, desto fler möjliga kombinationer finns det.

Det gör att sannolikheten minskar att lösenordets hashvärde
finns i en förberäknad tabell.

Längre lösenord är därför generellt svårare att hitta
genom sådana uppslagningar.

## Resultat från Hashcat

Jag använde Hashcat för att genomföra en maskattack
mot 10 numeriska MD5-hashar.

Resultatet blev:

- Hashalgoritm: MD5
- Attackmetod: Maskattack
- Lösenordslängd: 10 siffror
- Status: Cracked
- Återskapade lösenord: 10/10 (100 %)
- Beräkningsenhet: CPU via OpenCL
- Körtid: Cirka 38 sekunder

Testet visar att lösenord som inte hittas i CrackStation
fortfarande kan knäckas genom brute-force om
lösenordens möjliga kombinationer är begränsade.

## Säkerhetsreflektion

Testerna visade att CrackStation inte kunde hitta mina
10-siffriga lösenord genom uppslagning i sin databas.

Hashcat kunde däremot knäcka samtliga 10 lösenord med
en brute-force-attack på cirka 38 sekunder.

Det visar att ett lösenord inte automatiskt är säkert
bara för att det saknas i en databas med kända hashvärden.

Python-modulen secrets gör lösenorden svårare att förutsäga
än random, men skyddar inte mot brute-force om lösenorden
har för få möjliga kombinationer.

Eftersom lösenorden endast innehåller 10 siffror finns
det 10 miljarder möjliga kombinationer.

MD5 är dessutom en snabb och osaltad hashfunktion i
denna övning, vilket gör det möjligt att testa många
lösenordskandidater på kort tid.

I riktiga system bör lösenord lagras med en modern,
saltad lösenordshashfunktion, exempelvis Argon2id
eller bcrypt.

---

## 🏴‍☠️ Pwned by Kim Källström

**10/10 passwords recovered.**

*"Dina lösenord höll ungefär lika länge som min motivation att plugga :P "*

![Pwned](pwned.png)
