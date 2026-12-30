# Övning 1 - Mini Linux

## Beskrivning

I denna övning har jag arbetat med grundläggande Bash-skriptning
och Linux-kommandon.

Syftet med övningen är att lära mig använda Bash för att
automatisera enklare uppgifter och hämta systeminformation.

## Filer

### slutprojekt.sh

Ett Bash-skript som visar information om Linux-systemet.

Skriptet använder följande kommandon:

- echo: Skriver ut text i terminalen.
- uname -a: Visar information om operativsystemet.
- uptime: Visar hur länge systemet har varit igång.
- df -h: Visar information om diskutrymme.
- ip a: Visar information om nätverksgränssnitt.
- $USER: Visar aktuell användare.

### script.sh

Ett Bash-skript som undersöker användare i Linux.

Skriptet läser information från /etc/passwd och använder
grep för att filtrera användare med ett shell som slutar på sh.

Det innehåller även kommandot w -c.

### data.txt och test_data

Textfiler som används som testdata i övningen.

## Användning

För att köra skripten, öppna terminalen i katalogen
1-mini-linux och skriv:

```bash
bash slutprojekt.sh
```

eller:

```bash
bash script.sh
```

## Sammanfattning

Övningen har gett mig grundläggande förståelse för
Bash-skriptning, Linux-kommandon och hur man kan
automatisera hämtning av systeminformation.

## Systemkrav

För att köra skripten behövs:

- En Linux-miljö, exempelvis Kali Linux.
- Bash.
- Tillgång till vanliga Linux-kommandon som grep, uname, uptime, df och ip.
- Läsbehörighet till /etc/passwd för script.sh.

Skripten är avsedda för Linux och har inte testats på Windows eller macOS.

## Förväntade resultat

När slutprojekt.sh körs visas information om:

- Aktuell användare.
- Operativsystem och systemversion.
- Hur länge datorn har varit igång.
- Diskutrymme.
- Nätverksgränssnitt och IP-adresser.

När script.sh körs visas information om användare
som har ett shell som slutar på sh, samt information
från kommandot w.

## Begränsningar

- Resultaten beror på vilken Linux-miljö skripten körs i.
- Vissa kommandon kan saknas på andra Linux-distributioner.
- Skripten är enkla utbildningsövningar och är inte avsedda
  som fullständiga säkerhetsverktyg.

## Skärmdump från testkörning

Följande bild visar script.sh vid körning i Kali Linux.
Skriptet hämtar systeminformation med tio olika Linux-kommandon.

![Testkörning av Mini Linux](dump.png)
