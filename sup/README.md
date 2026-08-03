# Informatique MPSI / PCSI / TSI

Manuel de cours et d'exercices d'informatique pour la CPGE, programme officiel.

**Site publie : <https://elhadiq.github.io/MPSI-TSI-PCSI/>**

23 chapitres de cours, 184 exercices corriges, 23 visualisations interactives.

## Ou modifier le contenu

**Une seule source de verite : `tools/contenu/chNN.py`.**

Les fichiers HTML sont *generes* : toute modification faite directement dans
`lecons/` ou `exercices/` sera ecrasee au prochain `build.py`.

| Ce que vous voulez changer | Fichier a modifier |
|---|---|
| Le cours d'un chapitre | `tools/contenu/chNN.py` → variables `S1`, `S2`, `S3` |
| Les exercices d'un chapitre | `tools/contenu/chNN.py` → `E1`/`C1`, `E2`/`C2`… puis la liste `EXOS` |
| L'ordre ou le titre des sections | `tools/contenu/chNN.py` → liste `SECTIONS` |
| Les couleurs, le theme sombre | `assets/style.css` |
| Le bouton clair/sombre | `assets/theme.js` |
| La page d'accueil | `index.html` (edition directe) |
| Le gabarit des pages generees | `tools/build.py` |

## Cycle de travail

```bash
pip install beautifulsoup4          # une seule fois

python tools/build.py              # regenere les pages depuis tools/contenu/
python tools/finalise_web.py       # descriptions, favicon, sitemap
python tools/verifie.py            # HTML, liens, structure

git add -A && git commit -m "..." && git push
```

`build.py 12` ne regenere que le chapitre 12. **Toujours lancer
`finalise_web.py` apres `build.py`** : le generateur ne pose pas les
metadonnees propres a chaque page.

Voir [PUBLIER.md](PUBLIER.md) pour la mise en ligne.

## Structure

| Chemin | Role | Publie ? |
|---|---|---|
| `index.html`, `404.html` | accueil et page d'erreur | oui |
| `lecons/` | 23 chapitres de cours *(genere)* | oui |
| `exercices/` | 23 fiches corrigees *(genere)* | oui |
| `assets/` | style, theme clair/sombre, favicon | oui |
| `tools/contenu/` | **source du cours**, 23 modules Python | non |
| `tools/` | generateur et scripts de verification | non |
| `latex/`, `pdf/` | archive de la version anterieure | non |

## Scripts

| Script | Role |
|---|---|
| `build.py` | genere lecons et fiches d'exercices depuis `tools/contenu/` |
| `finalise_web.py` | favicon, descriptions, Open Graph, sitemap, robots |
| `verifie.py` | HTML bien forme, liens internes, structure, scripts JS |
| `teste_code.py` | execute le code Python des corriges |
| `maj_index.py` | met a jour les cartes de la page d'accueil |
| `renomme.py` | retouches editoriales globales sur toutes les pages |
| `clean_videos.py` | retire les lecteurs video (deja applique) |
| `ajoute_theme.py` | insere `theme.js` dans les pages |

## Auteur

Pr. Zouhair El Hadiq — contenu pedagogique, tous droits reserves.
