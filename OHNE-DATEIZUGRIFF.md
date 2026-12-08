# Ohne Dateizugriff: ChatGPT oder Claude im Browser

Im Browser kann die KI keine Dateien auf Ihrem Computer lesen oder schreiben. Sie geben ihr die Dateien als Upload und speichern, was sie ausgibt.

## 1. Der einfachste Weg

Laden Sie `kit-in-einer-datei.md` in einen neuen Chat hoch und schreiben Sie dazu:

```
Das ist ein Starter-Kit. Geh es mit mir durch.
```

## 2. Besser auf Dauer: ein Projekt

ChatGPT und Claude bieten „Projekte“ an: einen Bereich mit eigenen Dateien und einer festen Anweisung, die in jedem Chat darin gilt. Was genau möglich ist, hängt von Ihrem Tarif ab; sehen Sie in der Hilfe nach:

- ChatGPT: https://help.openai.com/de-de/articles/10169521-projects-in-chatgpt
- Claude: https://support.claude.com/de/articles/9517075-was-sind-projekte

Legen Sie im Projekt drei Dateien ab: `kit-in-einer-datei.md`, Ihre `PROJEKT.md` und Ihre `BESCHLUESSE.md`. Tragen Sie als Projektanweisung ein:

```
Lies zu Beginn jedes Chats PROJEKT.md und BESCHLUESSE.md und halte dich daran.
Arbeite nach den Regeln aus kit-in-einer-datei.md: einfache Sprache, eine
Frage pro Nachricht, nichts erfinden, Unbekanntes benennen, kleine Schritte,
vor Unumkehrbarem anhalten und fragen. Entscheidungen trifft nur der Mensch.
Gib am Ende jeder Sitzung PROJEKT.md und, falls geändert, BESCHLUESSE.md
vollständig zum Kopieren aus, mit aktuellem Stand und Datum.
```

## 3. Die Pflege

Nach jeder Sitzung gibt die KI die aktualisierte `PROJEKT.md` aus. Speichern Sie den Text als Datei und ersetzen Sie damit die alte im Projekt. Mit `BESCHLUESSE.md` genauso.

## 4. Ohne Projektfunktion

Laden Sie `kit-in-einer-datei.md` und Ihre eigenen Dateien zu Beginn jedes neuen Chats hoch.
