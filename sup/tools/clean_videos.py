#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Nettoyage du manuel : suppression de toutes les videos (YouTube / Vimeo),
des conteneurs responsives devenus vides et des sections de cours
qui ne contenaient qu'une video. Les sections restantes sont renumerotees.

Usage :  python3 tools/clean_videos.py [--dry-run]
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

from bs4 import BeautifulSoup, NavigableString

ROOT = Path(__file__).resolve().parent.parent
LECONS = ROOT / "lecons"

# une section dont le texte utile est plus court que ce seuil est
# consideree comme "vide" (elle ne portait qu'une video)
MIN_TEXT = 200

VIDEO_HOSTS = ("youtube.com", "youtu.be", "vimeo.com", "dailymotion", "player.vimeo")


def is_video(tag) -> bool:
    if tag.name in ("iframe", "video", "embed", "object"):
        src = " ".join(
            str(tag.get(a, "")) for a in ("src", "data-src", "data", "href")
        )
        return (not src) or any(h in src for h in VIDEO_HOSTS) or tag.name == "video"
    return False


def is_blank(tag) -> bool:
    """Un conteneur ne portant plus ni texte ni media."""
    if tag.name in ("br", "hr", "img", "svg", "input", "table", "pre"):
        return False
    if tag.find(["img", "svg", "table", "pre", "code", "canvas", "a"]):
        return False
    return not tag.get_text(strip=True)


def clean_file(path: Path, dry: bool = False) -> dict:
    html = path.read_text(encoding="utf-8")
    soup = BeautifulSoup(html, "html.parser")

    report = {"file": path.name, "videos": 0, "sections_removed": [], "kept": 0}

    # --- 1. suppression des lecteurs video -------------------------------
    for tag in soup.find_all(["iframe", "video", "embed", "object"]):
        if is_video(tag):
            tag.decompose()
            report["videos"] += 1

    # --- 2. suppression des conteneurs responsives devenus vides ---------
    for _ in range(6):  # plusieurs passes : les wrappers sont imbriques
        removed = False
        for tag in soup.find_all(["div", "p", "span", "section", "figure", "center"]):
            if getattr(tag, "decomposed", False) or tag.parent is None:
                continue
            if "lesson-page" in (tag.get("class") or []):
                continue
            if is_blank(tag):
                tag.decompose()
                removed = True
        if not removed:
            break

    # --- 3. suppression des sections de cours videes ---------------------
    for section in soup.find_all("section", class_="lesson-page"):
        title_tag = section.find("h2", class_="lesson-page-title")
        title = ""
        if title_tag:
            spans = title_tag.find_all("span")
            title = spans[-1].get_text(strip=True) if spans else ""
        body_len = len(section.get_text(" ", strip=True)) - len(title)
        if body_len < MIN_TEXT:
            report["sections_removed"].append(title)
            section.decompose()

    # --- 4. renumerotation des sections restantes ------------------------
    sections = soup.find_all("section", class_="lesson-page")
    for i, section in enumerate(sections, start=1):
        num = section.select_one(".lesson-page-title .num")
        if num:
            num.string = str(i)
    report["kept"] = len(sections)

    # --- 5. mise a jour du sous-titre du hero ----------------------------
    sub = soup.select_one(".lesson-hero .lesson-sub")
    if sub:
        n = len(sections)
        sub.string = f"{n} section{'s' if n > 1 else ''} de cours"

    # --- 6. la liste "ressources associees" listait surtout des videos ---
    for oa in soup.select(".other-activities"):
        oa.decompose()

    if not dry:
        path.write_text(str(soup), encoding="utf-8")
    return report


def main() -> None:
    dry = "--dry-run" in sys.argv
    total_v = 0
    for path in sorted(LECONS.glob("*.html")):
        r = clean_file(path, dry)
        total_v += r["videos"]
        flag = "  " if not r["sections_removed"] else "->"
        print(f"{flag} {r['file']:<58} {r['videos']:>2} video(s), "
              f"{r['kept']} section(s) conservee(s)")
        for t in r["sections_removed"]:
            print(f"     supprimee (vide) : {t}")
    print(f"\nTotal : {total_v} lecteur(s) video supprime(s)"
          f"{' [dry-run]' if dry else ''}")


if __name__ == "__main__":
    main()
