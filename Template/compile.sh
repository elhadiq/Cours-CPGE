#!/bin/bash
# Compile main.tex and move intermediate files to 'log' directory, keeping only main.pdf

pdflatex main.tex
pdflatex main.tex

mkdir -p log
for ext in aux log nav out snm toc; do
    if [ -f "main.$ext" ]; then
        mv "main.$ext" log/
    fi
done

echo "Compilation complete. Intermediate files moved to ./log. Only main.pdf remains in the main folder."
