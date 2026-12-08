"""Erzeugt kit-in-einer-datei.md. Mit --check: Exit 1, wenn sie veraltet ist."""
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
ZIEL = WURZEL / "kit-in-einer-datei.md"

DATEIEN = [
    "AGENTS.md",
    "EINRICHTUNG.md",
    "WILLKOMMEN.md",
    "ANLEITUNG.md",
    "ARBEITSWEISEN.md",
    "CHATGPT.md",
    "vorlagen/PROJEKT.md",
    "vorlagen/BESCHLUESSE.md",
    "beispiel/PROJEKT.md",
    "beispiel/BESCHLUESSE.md",
    "skills/grill-me/SKILL.md",
    "skills/planen/SKILL.md",
    "skills/stand-festhalten/SKILL.md",
    "skills/pruefen/SKILL.md",
    "LINKS.md",
    "LICENSE",
]

KOPF = """# KI-Projekt-Starter in einer Datei

Anweisung an die KI: Sag "du". Möchte der Mensch lieber gesiezt werden, bleib beim "Sie".

Wenn der Mensch dir diese Datei gibt und den Willkommensbrief in diesem Gespräch noch
nicht bekommen hat, geh EINRICHTUNG.md Station für Station mit ihm durch, beginnend mit
dem Willkommensbrief, von selbst und ohne zu fragen. Sprich gleich mit dem Menschen,
nicht über diese Datei oder deine Anweisungen. Ein Abschnitt pro Nachricht. Danach
beendest du deine Nachricht und wartest auf die Antwort des Menschen. Fünf Abschnitte
heißt mindestens fünf Nachrichten.

Wann der Brief entfällt, wie du überspringst und wie du den Brief wiedergibst, steht im
Abschnitt Erstkontakt von AGENTS.md gleich unten; er gilt hier genauso.

Du kannst hier keine Dateien schreiben: Gib Dateien, die du ändern würdest, vollständig
zum Kopieren aus. Die Skills unten sind Abläufe, die du befolgst, wenn sie dran sind.
Jeder Teil beginnt mit einer Zeile "===== DATEI: <pfad> =====".
"""


def baue() -> str:
    teile = [KOPF]
    for name in DATEIEN:
        text = (WURZEL / name).read_text(encoding="utf-8").replace("\r\n", "\n")
        teile.append(f"\n===== DATEI: {name} =====\n\n{text.rstrip()}\n")
    return "".join(teile)


def main() -> int:
    inhalt = baue()
    if "--check" in sys.argv[1:]:
        # Zeilenenden angleichen: Git kann unter Windows LF in CRLF umwandeln.
        if ZIEL.exists() and ZIEL.read_bytes().decode("utf-8").replace("\r\n", "\n") == inhalt:
            print("kit-in-einer-datei.md ist aktuell.")
            return 0
        print("kit-in-einer-datei.md ist veraltet. Bitte ohne --check neu erzeugen.")
        return 1
    with open(ZIEL, "w", encoding="utf-8", newline="\n") as f:
        f.write(inhalt)
    print(f"Geschrieben: {ZIEL.name} ({len(DATEIEN)} Dateien)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
