# Mit der ChatGPT-App

## Hauptweg: „Work“ in der Desktop-App

Laut OpenAI-Hilfe kann „Work“ in der Desktop-App einen Ordner öffnen, wenn dein Tarif das enthält: https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex

1. Öffne die ChatGPT-Desktop-App und wähle „Work“.
2. Öffne dort einen leeren Ordner, zum Beispiel „KI-Projekte“.
3. Füge ein:

```
Lade https://github.com/Lutoss/ki-projekt-starter herunter. Lies dort zuerst die Datei AGENTS.md und geh das Kit mit mir durch.
```

Klappt das Herunterladen nicht: auf GitHub „Code“, dann „Download ZIP“, in deinen Ordner entpacken, dann:

```
Das Kit liegt in diesem Ordner im entpackten Kit-Ordner. Lies dort zuerst die Datei AGENTS.md und geh das Kit mit mir durch.
```

Danach läuft es wie bei Cowork (`COWORK.md`), auch Sitzungsende und nächstes Mal.

## Ohne Ordner: Chat oder Projekt

Im Web und am Handy hat „Work“ keinen direkten Zugriff auf deine Dateien. Dann:

1. Lade `kit-in-einer-datei.md` von GitHub herunter (Datei öffnen, Rohdatei herunterladen).
2. Lade sie in einen Chat hoch, besser in ein Projekt (dann gilt sie in jedem neuen Chat; je nach Tarif): https://help.openai.com/de-de/articles/10169521-projects-in-chatgpt
3. Trag im Projekt unter Einstellungen › Anweisungen ein:

```
Lies zu Beginn jedes Chats PROJEKT.md und BESCHLUESSE.md, falls vorhanden,
und arbeite nach kit-in-einer-datei.md. Gib am Ende jeder Sitzung die
geänderten Dateien vollständig zum Kopieren aus.
```

4. Starte mit:

```
Lies die Datei kit-in-einer-datei.md und geh sie Schritt für Schritt mit mir durch.
```

Deine Dateien `PROJEKT.md` und `BESCHLUESSE.md` entstehen erst im Lauf der Einrichtung.

**Sitzungsende.** Schreib:

```
Für heute Schluss. Gib mir jetzt die vollständigen geänderten Dateien und den nächsten Schritt.
```

Im normalen Chat speicherst du beide Texte auf deinem Gerät. In einem ChatGPT-Projekt fügst du sie zusätzlich als Projektquellen hinzu (falls angeboten, sonst als Datei hochladen) und entfernst die alte Fassung; ChatGPT ersetzt sie nicht selbst. Nächstes Mal im Projekt: „Mach beim Stand in PROJEKT.md weiter.“ Ohne Projekt gibst du Kit-Datei, PROJEKT.md und BESCHLUESSE.md in den neuen Chat, dann derselbe Satz.

**Gratis-Tarif.** Laut OpenAI-Hilfe (Stand 08.12.2026): 5 Dateien je Projekt, 3 Datei-Uploads pro Tag. Ist die Grenze beim ersten Start erreicht, öffne die Kit-Datei und füge ihren Text in den Chat ein. Ab der zweiten Sitzung kannst du auch deinen Stand als Text einfügen. Quelle: https://help.openai.com/en/articles/8555545-file-uploads-faq

Den Datei-Weg kannst du auch in anderen Chats gehen: Kit-Datei hochladen oder ihren Text einfügen.
