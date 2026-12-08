# Mit der ChatGPT-App

## Hauptweg: „Work“ in der Desktop-App

Laut OpenAI-Hilfe kann „Work“ in der Desktop-App einen Ordner öffnen, wenn Ihr Tarif das enthält: https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex

1. Öffnen Sie die ChatGPT-Desktop-App und wählen Sie „Work“.
2. Öffnen Sie dort einen leeren Ordner, zum Beispiel „KI-Projekte“.
3. Fügen Sie ein:

```
Lade https://github.com/KONTO/ki-projekt-starter herunter. Lies dort zuerst die Datei AGENTS.md und geh das Kit mit mir durch.
```

Klappt das Herunterladen nicht, laden Sie das Kit selbst: auf GitHub die grüne Schaltfläche „Code“, dann „Download ZIP“. Entpacken Sie es in Ihren Ordner und schreiben Sie:

```
Das Kit liegt in diesem Ordner im entpackten Kit-Ordner. Lies dort zuerst die Datei AGENTS.md und geh das Kit mit mir durch.
```

Danach läuft es wie bei Cowork (`COWORK.md`), auch Sitzungsende und nächstes Mal.

## Ohne Ordner: Chat oder Projekt

Im Web und am Handy hat „Work“ keinen direkten Zugriff auf Ihre Dateien. Dann:

1. Laden Sie `kit-in-einer-datei.md` von GitHub herunter (Datei öffnen, Rohdatei herunterladen).
2. Laden Sie sie in einen Chat hoch, besser in ein Projekt; dort hat die KI die Regeln in jedem neuen Chat. Projekte gibt es je nach Tarif: https://help.openai.com/de-de/articles/10169521-projects-in-chatgpt
3. Tragen Sie im Projekt unter Einstellungen › Anweisungen ein:

```
Lies zu Beginn jedes Chats PROJEKT.md und BESCHLUESSE.md, falls vorhanden,
und arbeite nach kit-in-einer-datei.md. Gib am Ende jeder Sitzung die
geänderten Dateien vollständig zum Kopieren aus.
```

4. Starten Sie mit:

```
Lies die Datei kit-in-einer-datei.md und geh sie Schritt für Schritt mit mir durch.
```

Ihre Dateien `PROJEKT.md` und `BESCHLUESSE.md` entstehen erst im Lauf der Einrichtung.

**Sitzungsende.** Schreiben Sie:

```
Für heute Schluss. Gib mir jetzt die vollständigen geänderten Dateien und den nächsten Schritt.
```

ChatGPT ersetzt Projektdateien nicht selbst: Antwort den Projektquellen hinzufügen, falls angeboten, sonst als Datei speichern und hochladen, alte Fassung entfernen. Nächstes Mal im Projekt: „Mach beim Stand in PROJEKT.md weiter.“ Ohne Projekt geben Sie Kit-Datei, PROJEKT.md und BESCHLUESSE.md in den neuen Chat, dann derselbe Satz.

**Gratis-Tarif.** Laut OpenAI-Hilfe (Stand 08.12.2026): 5 Dateien je Projekt, 3 Datei-Uploads pro Tag. Ist die Grenze beim ersten Start erreicht, öffnen Sie die Kit-Datei und fügen ihren Text in den Chat ein. Ab der zweiten Sitzung können Sie auch Ihren Stand als Text einfügen. Quelle: https://help.openai.com/en/articles/8555545-file-uploads-faq

Den Datei-Weg können Sie auch in anderen Chats gehen: Kit-Datei hochladen oder ihren Text einfügen.
