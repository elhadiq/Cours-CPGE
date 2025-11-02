#!/bin/bash

# Compilation du fichier LaTeX
pdflatex ds1.tex

# Deuxième passage pour les références
pdflatex ds1.tex

# Nettoyage des fichiers temporaires
rm -f *.aux *.log *.nav *.out *.snm *.toc *.vrb

echo "Compilation terminée !"