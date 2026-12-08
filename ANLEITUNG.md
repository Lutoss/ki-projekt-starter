# Ein sauberes Projekt starten

Fünf Schritte. Nehmen Sie sich für die ersten beiden etwa eine halbe Stunde.

**Mit Dateizugriff** legt die KI einen eigenen Ordner für Ihr Projekt an, kopiert die Vorlagen aus `vorlagen/` hinein und schreibt die Dateien selbst. Nur solche KIs brauchen `vorlagen/AGENTS.md` und `vorlagen/CLAUDE.md`; sie sorgen dafür, dass die KI Ihre Projektdatei von selbst liest.
**Im Browser-Chat** gibt die KI die Dateien als Text aus. Sie speichern ihn und laden ihn beim nächsten Mal wieder hoch (siehe `OHNE-DATEIZUGRIFF.md`).

## 1. Ausfragen lassen

Sie erzählen kurz, was Sie vorhaben. Die KI fragt nach, eine Frage nach der anderen, jeweils mit einem Vorschlag.

```
Ich möchte ein Projekt starten. Frag mich mit dem Skill grill-me aus, bevor du irgendetwas planst.
```

Fertig, wenn die KI Ihr Vorhaben in Ihren Worten zusammenfasst und Sie sagen können: Ja, genau so.

## 2. Projektdatei füllen

Die KI schreibt den Brief in `PROJEKT.md`: Wofür, Gründe, Ziel, Für wen, Gute Arbeit. Dazu ein paar Regeln für die KI und den Stand. Lesen Sie den Brief selbst. Klingt er nicht nach Ihnen, ändern Sie ihn.

```
Schreib jetzt den Brief in PROJEKT.md, in meinen Worten. Wo etwas fehlt, frag nach.
```

Fertig, wenn jedes Feld gefüllt oder als offene Frage markiert ist. Ein Beispiel finden Sie in `beispiel/PROJEKT.md`.

## 3. Plan in kleinen Schritten

Die KI schlägt drei bis sieben kleine Schritte vor, jeder mit einem klaren Ende.

```
Mach mit dem Skill planen einen Plan in kleinen Schritten. Zeig ihn mir, bevor du anfängst.
```

Fertig, wenn Sie den Plan verstanden und mit Ja bestätigt haben.

## 4. Schritt für Schritt arbeiten

Immer nur ein Schritt. Danach sehen Sie sich an, was entstanden ist. Am Ende jeder Sitzung hält die KI Stand und Entscheidungen fest.

```
Mach den nächsten Schritt. Danach halte mit dem Skill stand-festhalten den Stand fest.
```

Fertig, wenn `PROJEKT.md` den neuen Stand zeigt und neue Entscheidungen mit Grund in `BESCHLUESSE.md` stehen.

## 5. Ergebnis prüfen

Prüfen heißt: das echte Ergebnis ansehen oder ausprobieren und mit „Gute Arbeit“ aus dem Brief vergleichen.

```
Prüf das Ergebnis mit dem Skill pruefen gegen „Gute Arbeit“ aus dem Brief.
```

Fertig, wenn jedes Merkmal aus „Gute Arbeit“ als erfüllt, nicht erfüllt oder ungeprüft benannt ist.
