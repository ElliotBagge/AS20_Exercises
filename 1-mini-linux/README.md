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
