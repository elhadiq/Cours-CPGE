#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Retouches editoriales sur toutes les pages du manuel :

  1. « Informatique MPSI/PCSI »  ->  « Informatique MPSI/PCSI/TSI »
  2. suppression de la mention « AP1 » (badge d'en-tete et pied de page)
  3. suppression du sous-titre « Enseignant - Co-auteur »
  4. suppression des puces decoratives « [*] » des titres de section
  5. suppression de « Manuel HTML » dans le pied de page

Le script est IDEMPOTENT : le relancer ne double pas les suffixes et ne
casse rien.

Usage :  python3 tools/renomme.py [--dry-run]
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# 1. le (?!/TSI) empeche de produire « /TSI/TSI » si on relance le script
NOM = (re.compile(r"Informatique MPSI/PCSI(?!/TSI)"), "Informatique MPSI/PCSI/TSI")

# 2. « AP1 &middot; Programme officiel » -> « Programme officiel »
#    et « &middot; AP1 &middot; » -> « &middot; » dans le pied de page
AP1 = [
    (re.compile(r"AP1\s*(?:&middot;|·)\s*"), ""),
    (re.compile(r"\s*(?:&middot;|·)\s*AP1\b"), ""),
    (re.compile(r"\bAP1\b\s*"), ""),
]

# 5. « Manuel HTML &middot; Edition » -> « Edition »
MANUEL = [
    (re.compile(r"Manuel HTML\s*(?:&middot;|·)\s*"), ""),
    (re.compile(r"\bManuel HTML\b\s*"), ""),
]

# 4. puces decoratives des titres de section
ICONE = re.compile(r'<span class="icon">\[\*\]</span>\s*')

# 3. sous-titre de l'auteur
AUTEUR = re.compile(r"<span>Enseignant\s*-\s*Co-auteur</span>\s*")


def traite(html: str) -> tuple[str, dict]:
    compte = {"nom": 0, "ap1": 0, "manuel": 0, "icone": 0, "auteur": 0}

    html, n = NOM[0].subn(NOM[1], html)
    compte["nom"] = n

    for motif, remplacement in AP1:
        html, n = motif.subn(remplacement, html)
        compte["ap1"] += n

    for motif, remplacement in MANUEL:
        html, n = motif.subn(remplacement, html)
        compte["manuel"] += n

    html, n = ICONE.subn("", html)
    compte["icone"] = n

    html, n = AUTEUR.subn("", html)
    compte["auteur"] = n

    # menage : separateurs orphelins laisses par les suppressions
    html = re.sub(r"(?:&middot;|·)\s*(</span>|</footer>)", r"\1", html)
    html = re.sub(r"(<span class=\"course-code\">)\s*(?:&middot;|·)\s*", r"\1", html)

    return html, compte


def main() -> None:
    dry = "--dry-run" in sys.argv
    pages = ([ROOT / "index.html"]
             + sorted((ROOT / "lecons").glob("*.html"))
             + sorted((ROOT / "exercices").glob("*.html")))

    totaux = {"nom": 0, "ap1": 0, "manuel": 0, "icone": 0, "auteur": 0}
    modifiees = 0

    for p in pages:
        if not p.exists():
            continue
        avant = p.read_text(encoding="utf-8")
        apres, compte = traite(avant)
        for k, v in compte.items():
            totaux[k] += v
        if apres != avant:
            modifiees += 1
            if not dry:
                p.write_text(apres, encoding="utf-8")

    print(f"  {modifiees} page(s) modifiee(s)" + (" [dry-run]" if dry else ""))
    print(f"  {totaux['nom']:>4} occurrence(s) : MPSI/PCSI -> MPSI/PCSI/TSI")
    print(f"  {totaux['ap1']:>4} occurrence(s) : mention AP1 supprimee")
    print(f"  {totaux['manuel']:>4} occurrence(s) : mention « Manuel HTML » supprimee")
    print(f"  {totaux['icone']:>4} occurrence(s) : puce [*] supprimee")
    print(f"  {totaux['auteur']:>4} occurrence(s) : « Enseignant - Co-auteur » supprime")


if __name__ == "__main__":
    main()
