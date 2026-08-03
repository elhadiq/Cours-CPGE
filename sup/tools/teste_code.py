#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Extrait les blocs de code Python des corriges et les execute pour verifier
qu'ils tournent reellement (et que les assertions passent).

Les blocs d'un meme corrige sont concatenes et executes ensemble, dans un
repertoire temporaire. Sont ignores :
  * les blocs qui produisent volontairement une erreur (marques par un
    commentaire d'erreur attendu) ;
  * les blocs d'affichage graphique (matplotlib) et ceux qui dependent de
    bibliotheques non installees.

Usage :  python3 tools/teste_code.py [NN ...]
"""
from __future__ import annotations

import html as htmllib
import io
import os
import re
import sys
import tempfile
import traceback
from contextlib import redirect_stdout, redirect_stderr
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
EXOS = ROOT / "exercices"

# motifs indiquant qu'un bloc n'est pas destine a etre execute tel quel
IGNORER = (
    "matplotlib", "plt.", "pyplot", "mpl_toolkits",
    "scipy", "apsw", "input(",
    "TypeError", "ValueError:", "SyntaxError", "NameError",
    "RecursionError", "ZeroDivisionError", "IndexError", "KeyError",
    "MemoryError", "IndentationError", "AssertionError",
    "NE JAMAIS", "PIEGE", "MAUVAIS", "BUG", "A EVITER", "A PROSCRIRE",
    "boucle infinie", "NE PAS", "n'affiche", "  # ...",
    "&gt;&gt;&gt;", "def f(x):\n    return x + ",
)

# blocs de sortie attendue (pas du code) : on les reconnait a l'absence
# de mots-cles Python
MOTS_PYTHON = ("def ", "import ", "for ", "while ", "if ", "print(",
               "assert ", "return ", "class ", "=", "lambda")


def est_code(txt: str) -> bool:
    return any(m in txt for m in MOTS_PYTHON)


def a_ignorer(txt: str) -> bool:
    return any(m in txt for m in IGNORER)


# un bloc « a) valeur  b) valeur ... » est une liste de reponses, pas du code
LISTE_REPONSES = re.compile(r"^\s*[a-l]\)\s", re.M)


def blocs_python(conteneur) -> list[str]:
    """Blocs explicitement marques language-python, hors listes de reponses."""
    res = []
    for pre in conteneur.find_all("pre"):
        code = pre.find("code")
        if code is None:
            continue
        if "language-python" not in (code.get("class") or []):
            continue                      # blocs de sortie attendue : ignores
        txt = htmllib.unescape(code.get_text())
        if LISTE_REPONSES.search(txt) or not est_code(txt):
            continue
        res.append(txt)
    return res


def teste_fichier(path: Path, verbeux: bool = False) -> tuple[int, int, int, list]:
    soup = BeautifulSoup(path.read_text(encoding="utf-8"), "html.parser")
    ok = ignores = echecs = 0
    details_echecs = []

    for i, exo in enumerate(soup.find_all("div", class_="exo"), start=1):
        sol = exo.find("details", class_="sol")
        if sol is None:
            continue
        # le corrige prolonge souvent l'enonce : on execute les deux
        enonce = [p for p in exo.find_all("pre") if p.find_parent("details") is None]
        blocs = []
        for p in enonce:
            c = p.find("code")
            if c is not None and "language-python" in (c.get("class") or []):
                t = htmllib.unescape(c.get_text())
                if est_code(t) and not LISTE_REPONSES.search(t):
                    blocs.append(t)
        blocs += blocs_python(sol)
        if not blocs:
            ignores += 1
            continue
        source = "\n\n".join(blocs)
        if a_ignorer(source):
            ignores += 1
            continue

        env = {"__name__": "__main__"}
        tampon = io.StringIO()
        with tempfile.TemporaryDirectory() as tmp:
            precedent = os.getcwd()
            try:
                os.chdir(tmp)
                with redirect_stdout(tampon), redirect_stderr(tampon):
                    exec(compile(source, f"{path.name}#exo{i}", "exec"), env)
                ok += 1
            except Exception as e:
                echecs += 1
                details_echecs.append(
                    (path.name, i, type(e).__name__, str(e)[:110])
                )
            finally:
                os.chdir(precedent)

    return ok, ignores, echecs, details_echecs


def main() -> None:
    voulus = sys.argv[1:]
    fichiers = sorted(EXOS.glob("*.html"))
    if voulus:
        fichiers = [f for f in fichiers
                    if any(f.name.startswith(f"{int(v):02d}-") for v in voulus)]

    total_ok = total_ig = total_ec = 0
    tous_echecs = []

    print(f"{'FICHE':<52}{'executes':>10}{'ignores':>9}{'echecs':>8}")
    print("-" * 79)
    for f in fichiers:
        ok, ig, ec, det = teste_fichier(f)
        total_ok += ok; total_ig += ig; total_ec += ec
        tous_echecs.extend(det)
        marque = " " if ec == 0 else "X"
        print(f"{marque} {f.name:<50}{ok:>10}{ig:>9}{ec:>8}")

    print("-" * 79)
    print(f"{'TOTAL':<52}{total_ok:>10}{total_ig:>9}{total_ec:>8}")
    print()
    print(f"  {total_ok} corriges executes sans erreur")
    print(f"  {total_ig} ignores (graphiques, erreurs volontaires, dependances)")
    print(f"  {total_ec} en echec")

    if tous_echecs:
        print("\n--- detail des echecs ---")
        for nom, i, typ, msg in tous_echecs:
            print(f"  {nom} exercice {i} : {typ} : {msg}")
        sys.exit(1)

    print("\nTout le code Python teste s'execute correctement.")


if __name__ == "__main__":
    main()
