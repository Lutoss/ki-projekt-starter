# Ohne Dateizugriff: ChatGPT oder Claude im Browser

Im Browser kann die KI keine Dateien auf Ihrem Computer lesen oder schreiben. Sie geben ihr Dateien als Upload und speichern, was sie ausgibt.

## 1. Der einfachste Weg

Laden Sie `kit-in-einer-datei.md` in einen neuen Chat hoch. Geht kein Upload, öffnen Sie die Datei und fügen Sie ihren Text in den Chat ein. Schreiben Sie dazu:

```
Das ist ein Starter-Kit. Geh es mit mir durch.
```

Ihre eigenen Dateien `PROJEKT.md` und `BESCHLUESSE.md` entstehen erst im Lauf der Einrichtung. Die KI gibt sie als Text aus; Sie speichern sie unter diesen Namen.

## 2. Besser auf Dauer: ein Projekt

ChatGPT und Claude bieten „Projekte“ an: einen Bereich mit eigenen Dateien und einer festen Anweisung, die in jedem Chat darin gilt. Was genau möglich ist, hängt von Ihrem Tarif ab; sehen Sie in der Hilfe nach:

- ChatGPT: https://help.openai.com/de-de/articles/10169521-projects-in-chatgpt
- Claude: https://support.claude.com/de/articles/9517075-was-sind-projekte

Legen Sie zuerst `kit-in-einer-datei.md` im Projekt ab, sobald sie da sind auch Ihre `PROJEKT.md` und `BESCHLUESSE.md`. Tragen Sie als Projektanweisung ein:

```
Lies zu Beginn jedes Chats PROJEKT.md und BESCHLUESSE.md, falls vorhanden,
und halte dich daran. Arbeite nach den Regeln aus kit-in-einer-datei.md:
einfache Sprache, eine Frage pro Nachricht, nichts erfinden, Unbekanntes
benennen, kleine Schritte, vor Unumkehrbarem anhalten und fragen.
Entscheidungen trifft nur der Mensch. Gib am Ende jeder Sitzung PROJEKT.md
und, falls geändert, BESCHLUESSE.md vollständig zum Kopieren aus.
```

## 3. Die Pflege

Zum Schluss jeder Sitzung schreiben Sie:

```
Für heute Schluss. Gib mir jetzt die vollständigen geänderten Dateien und den nächsten Schritt.
```

Speichern Sie die ausgegebenen Dateien und ersetzen Sie damit die alten im Projekt.

## 4. Ohne Projektfunktion

Laden Sie `kit-in-einer-datei.md` und Ihre eigenen Dateien zu Beginn jedes neuen Chats hoch.
