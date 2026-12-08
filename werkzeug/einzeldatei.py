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

Anweisung an die KI: Wenn der Mensch dir diese Datei gibt und den Willkommensbrief
in diesem Gespräch noch nicht bekommen hat, geh EINRICHTUNG.md Station für Station mit
ihm durch, beginnend mit dem Willkommensbrief, von selbst und ohne zu fragen.

Den Willkommensbrief lässt du weg, wenn der Mensch einen eigenen Projektstand mitbringt
(eine PROJEKT.md mit ausgefülltem Brief oder Feld "Einrichtung") oder ausdrücklich
fortsetzen oder überspringen möchte. (Die dritte Bedingung aus AGENTS.md, die Merkdatei
willkommen-erledigt.txt, gibt es nur in Kit-Kopien in einem Ordner.) Dann machst du beim
Stand in PROJEKT.md weiter oder an der ersten offenen Station der Einrichtung. Stellt der
Mensch sofort eine andere Frage, beantworte sie, sag kurz, dass es eine Einführung gibt,
und biete sie an.

Bleib beim Kit: Such nicht im Internet und widersprich dem Brief nicht mit eigenen
Quellen, außer der Mensch bittet darum. Auch am Ende des Briefs nur eine Frage pro
Nachricht. Sag beim Angebot am Ende, was als Nächstes kommt: die kurze Ersteinrichtung
und dann das Ausfragen.

Du kannst hier keine Dateien schreiben: Gib Dateien, die du ändern würdest, vollständig
zum Kopieren aus. Die Skills unten sind Abläufe, die du befolgst, wenn sie dran sind.
Die Regeln aus AGENTS.md gelten. Lies jeweils nur den Teil, der gerade dran ist.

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
