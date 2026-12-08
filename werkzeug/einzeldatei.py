"""Erzeugt kit-in-einer-datei.md aus den Kit-Dateien.

Aufruf:  python -X utf8 werkzeug/einzeldatei.py          (erzeugen)
         python -X utf8 werkzeug/einzeldatei.py --check  (Exit 1, wenn veraltet)
"""
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
ZIEL = WURZEL / "kit-in-einer-datei.md"

DATEIEN = [
    "AGENTS.md",
    "WILLKOMMEN.md",
    "ANLEITUNG.md",
    "ARBEITSWEISEN.md",
    "OHNE-DATEIZUGRIFF.md",
    "vorlagen/PROJEKT.md",
    "vorlagen/BESCHLUESSE.md",
    "beispiel/PROJEKT.md",
    "beispiel/BESCHLUESSE.md",
    "skills/grill-me/SKILL.md",
    "skills/planen/SKILL.md",
    "skills/stand-festhalten/SKILL.md",
    "skills/pruefen/SKILL.md",
    "LINKS.md",
]

KOPF = """# KI-Projekt-Starter in einer Datei

Anweisung an die KI: Wenn der Mensch dir diese Datei gibt und den Willkommensbrief
in diesem Gespräch noch nicht bekommen hat, geh ihn zuerst mit ihm durch, von selbst
und ohne zu fragen: Sag in zwei, drei Sätzen, was dieses Kit ist. Gib dann den Abschnitt
WILLKOMMEN.md Teil für Teil in eigenen Worten wieder, halte nach jedem Teil an und frag,
ob etwas unklar ist. Biete am Ende an, mit dem eigenen Vorhaben zu starten (Skill grill-me).
Du hast hier keinen Dateizugriff: Gib Dateien, die du ändern würdest, vollständig zum
Kopieren aus. Die Regeln aus AGENTS.md gelten. Lies jeweils nur den Teil, der gerade dran ist.

Die Teile stehen unten, jeweils nach einer Zeile "===== DATEI: <pfad> =====".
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
