# Ein sauberes Projekt starten

Fünf Schritte zum Nachlesen. In der ersten Sitzung führt Sie die KI mit dem Drehbuch `EINRICHTUNG.md` hindurch.

**Mit Ordner (Cowork oder ChatGPT mit „Work“)** legt die KI einen Unterordner für Ihr Projekt an, kopiert den Inhalt von `vorlagen/` und den Ordner `skills/` hinein und schreibt die Dateien selbst, sofern Sie ihr das erlauben (`COWORK.md`). Nur dort braucht es `vorlagen/AGENTS.md` und `vorlagen/CLAUDE.md`.
**Ohne Ordner** gibt die KI die Dateien als Text aus, und Sie speichern sie (`CHATGPT.md`).

## 1. Ausfragen lassen

Sie erzählen kurz, was Sie vorhaben. Die KI fragt nach, eine Frage nach der anderen, und schreibt am Ende den Brief.

```
Ich möchte ein Projekt starten. Frag mich mit dem Skill grill-me aus, bevor du irgendetwas planst.
```

Fertig, wenn Sie die Zusammenfassung bestätigt haben und der Brief in `PROJEKT.md` steht.

## 2. Brief lesen, korrigieren, speichern

Lesen Sie den Brief aus Schritt 1 selbst. Klingt er nicht nach Ihnen, sagen Sie der KI, was anders sein soll.

```
Im Brief stimmt noch nicht: … Ändere nur das und zeig mir den Brief noch einmal.
```

Fertig, wenn der Brief nach Ihnen klingt und gespeichert ist. Ein Beispiel finden Sie in `beispiel/PROJEKT.md`.

## 3. Plan in kleinen Schritten

Die KI schlägt drei bis sieben kleine Schritte vor, jeder mit einem klaren Ende.

```
Mach mit dem Skill planen einen Plan in kleinen Schritten. Zeig ihn mir, bevor du anfängst.
```

Fertig, wenn Sie den Plan bestätigt haben und er unter „Plan“ in `PROJEKT.md` steht.

## 4. Schritt für Schritt arbeiten

Immer nur ein Schritt. Danach sehen Sie sich an, was entstanden ist. Zum Schluss jeder Sitzung schreiben Sie mit Ordner, wenn die KI dort schreiben darf:

```
Für heute Schluss. Halte den Stand fest und sag mir den nächsten Schritt.
```

Ohne Ordner oder wenn die KI nur vorschlagen darf:

```
Für heute Schluss. Gib mir jetzt die vollständigen geänderten Dateien und den nächsten Schritt.
```

Fertig, wenn `PROJEKT.md` den neuen Stand zeigt und jede neue Entscheidung in `BESCHLUESSE.md` steht, mit Grund oder mit offener Nachfrage nach dem Grund.

## 5. Ergebnis prüfen

Prüfen heißt: das echte Ergebnis ansehen oder ausprobieren und mit „Gute Arbeit“ aus dem Brief vergleichen.

```
Prüf das Ergebnis mit dem Skill pruefen gegen „Gute Arbeit“ aus dem Brief.
```

Fertig, wenn jedes Merkmal aus „Gute Arbeit“ als erfüllt, nicht erfüllt oder ungeprüft benannt ist.
