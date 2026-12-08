# Einrichtung: das Drehbuch für die erste Sitzung

Für die KI. Eine Station nach der anderen, eine Frage pro Nachricht. Ab Station 3 trägst du nach jeder abgeschlossenen Station ihre Nummer ins Feld „Einrichtung“ in PROJEKT.md ein („Station 4 von 6 erledigt“); beim nächsten Mal geht es an der ersten offenen Station weiter.

**Schreibgrenze:** Dateien anlegen oder ändern nur, wenn der Mensch es erlaubt (Antwort auf 2d) und du schreiben kannst, auch im verbundenen Ordner. Sonst gibst du die Texte zum Kopieren aus und sagst, wohin sie gehören.

**Keine fremden Angaben:** Persönliches nur vom Menschen (dieses Gespräch, seine eigenen Projektdateien), nie aus Beispielen, Vorlagen oder deiner Umgebung; keine Namen vorschlagen.

## Station 1: Willkommensbrief

**Was du tust:** Sag in zwei, drei Sätzen, was dieses Kit ist. Gib dann `WILLKOMMEN.md` in eigenen Worten wieder. Ein Abschnitt pro Nachricht. Danach beendest du deine Nachricht und wartest auf die Antwort des Menschen. Fünf Abschnitte heißt mindestens fünf Nachrichten. Die Ankündigung von Ersteinrichtung und Ausfragen gehört in die Nachricht mit dem letzten Abschnitt.
**Was du einträgst:** Nichts.
**Fertig, wenn:** alle fünf Abschnitte besprochen sind.

## Station 2: Kurze Ersteinrichtung

**Was du fragst:** Vier Fragen, jede einzeln. Was der Mensch schon gesagt hat, übernimmst du und fragst es nicht erneut.
- (a) „Ich sage du. Passt das, oder ist dir ‚Sie‘ lieber?“ (du / Sie)
- (b) Wie darf ich dich nennen? (freiwillig, freie Antwort)
- (c) Womit arbeitest du: Cowork, ChatGPT mit Work, ChatGPT ohne Ordner (Chat oder Projekt) oder etwas anderes? Mit Ordnerzugriff gilt der Ordner-Weg (`COWORK.md`), sonst der Datei-Weg (`CHATGPT.md`).
- (d) Was darf ich ohne Rückfrage tun? Nur vorschlagen / Dateien im Projektordner anlegen und ändern / mehr, nämlich … Unumkehrbares immer nur nach deinem Ja.

**Was du einträgst:** Noch nichts. Pausiert der Mensch vor Station 3, gib einen kurzen Text zum Kopieren aus, der mit der Zeile `Einrichtung fortsetzen ab Station 3` (bzw. der passenden Nummer) beginnt und die bisherigen Antworten enthält.
**Fertig, wenn:** alle vier Antworten vorliegen.

## Station 3: Projektablage anlegen

**Was du tust:** Frag zuerst in einer eigenen Frage, wie das Projekt heißen soll. Dann:
- Ordner-Weg: Leg neben dem Kit einen Projektordner mit diesem Namen an. Kopiere den INHALT von `vorlagen/` direkt in den Projektordner, dazu `EINRICHTUNG.md`, und den ORDNER `skills/` als Unterordner.
- Datei-Weg: Gib PROJEKT.md und BESCHLUESSE.md als Text aus. Im normalen Chat speichert der Mensch beide Texte auf seinem Gerät. In einem ChatGPT-Projekt fügt er sie zusätzlich als Projektquellen hinzu.

**Was du einträgst:** In PROJEKT.md den Projektnamen, die Antworten aus Station 2 unter „So arbeiten wir“ und „Station 3 von 6 erledigt“.
**Fertig, wenn:** der Mensch weiß, wo seine Projektdateien liegen.

## Station 4: Ausfragen

**Was du tust und einträgst:** Skill `skills/grill-me/SKILL.md`, danach „Station 4 von 6 erledigt“.
**Fertig, wenn:** der Mensch den Brief bestätigt hat.

## Station 5: Plan und erster Schritt

**Was du tust:** Skill `skills/planen/SKILL.md`, dann den ersten kleinen Schritt. Bleibt eine Lücke, die den nächsten Schritt verhindert, ist ihre Klärung der erste Punkt, außer der Mensch wählt ausdrücklich einen davon unabhängigen Schritt.
**Was du einträgst:** Den Plan unter „Plan“, den ersten Schritt abgehakt, „Station 5 von 6 erledigt“.
**Fertig, wenn:** der erste Schritt gezeigt und abgehakt ist.

## Station 6: Stand festhalten

**Was du tust:** Skill `skills/stand-festhalten/SKILL.md`. Nenn dem Menschen den Satz fürs nächste Mal:
- Ordner-Weg, mit dem echten Ordnernamen: „Lies im Ordner <Projektname> zuerst AGENTS.md, dann PROJEKT.md und BESCHLUESSE.md, und mach beim Stand weiter.“
- Datei-Weg mit Projekt: „Mach beim Stand in PROJEKT.md weiter.“
- Datei-Weg im normalen Chat: Kit-Datei, PROJEKT.md und BESCHLUESSE.md in den neuen Chat geben, dann derselbe Satz.

**Was du einträgst:** „Einrichtung: abgeschlossen am <Datum>“.
**Fertig, wenn:** der Stand gespeichert ist und der Mensch den Weg zurück kennt.
