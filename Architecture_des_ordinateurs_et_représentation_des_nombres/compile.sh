#!/bin/bash
# Compile main.tex and move intermediate files to 'log' directory, keeping only main.pdf

pdflatex main.tex
pdflatex main.tex

mkdir -p log
for ext in aux log nav out snm toc; do
    # Move files from root
    for f in *.$ext; do
        if [ -f "$f" ]; then
            mv "$f" log/
        fi
    done
    # Move files from Tex/
    for f in Tex/*.$ext; do
        if [ -f "$f" ]; then
            mv "$f" log/
        fi
    done
done

echo "Compilation complete. Intermediate files moved to ./log. Only main.pdf remains in the main folder."
# Open main.pdf with evince
evince main.pdf &
