# Mit Claude Cowork

## Was Sie brauchen

Einen bezahlten Claude-Tarif und die Claude-Desktop-App für macOS oder Windows (Stand 08.12.2026). Hilfe: https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork

## Einrichten

1. Legen Sie einen leeren Ordner an, zum Beispiel „KI-Projekte“.
2. Wählen Sie ihn in Cowork beim Start einer Aufgabe aus oder verbinden Sie ihn unter Projekte. Claude liest und schreibt nur in verbundenen Ordnern. Laut Anthropic-Hilfe fragt Claude vor endgültigem Löschen; unabhängig davon gilt die Stoppregel des Kits.
3. Fügen Sie den Startsatz ein; das Kit landet in diesem Ordner:

```
Lade https://github.com/KONTO/ki-projekt-starter herunter. Lies dort zuerst die Datei AGENTS.md und geh das Kit mit mir durch.
```

## Wenn das Herunterladen scheitert

Erlauben Sie in den Einstellungen unter „Capabilities“ den Internetzugriff beim Erstellen von Dateien. Oder laden Sie das Kit selbst: auf GitHub die grüne Schaltfläche „Code“, dann „Download ZIP“. Entpacken Sie es in Ihren Ordner und schreiben Sie:

```
Das Kit liegt in diesem Ordner im entpackten Kit-Ordner. Lies dort zuerst die Datei AGENTS.md und geh das Kit mit mir durch.
```

## Wo Ihr Projekt liegt

In einem zweiten Unterordner neben dem Kit, mit Kopien der Vorlagen, von `EINRICHTUNG.md` und der Skills. Später genügt dieser Projektordner.

## Sitzungsende und nächstes Mal

Zum Schluss (darf Claude nur vorschlagen, nehmen Sie den Satz aus `CHATGPT.md`, Sitzungsende):

```
Für heute Schluss. Halte den Stand fest und sag mir den nächsten Schritt.
```

Beim nächsten Mal verbinden Sie denselben Ordner oder nur den Projektordner und schreiben (mit Ihrem Projektnamen):

```
Lies im Ordner <Projektname> zuerst AGENTS.md, dann PROJEKT.md und BESCHLUESSE.md, und mach beim Stand weiter.
```

## Ausbaustufe

Wer mag, lädt einen Skill-Ordner als ZIP unter Customize › Skills hoch: https://support.claude.com/en/articles/12512180-use-skills-in-claude
