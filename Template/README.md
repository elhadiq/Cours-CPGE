# LaTeX Course Template

This repository provides a clean template for creating beamer-based course slides.

## Usage

1. Edit `main.tex` to set your course title, author, and institute.
2. Add your content in the provided sections or create new `.tex` files in the `Tex/` directory.
3. Compile using the script:
   ```bash
   ./compile.sh
   ```
   This will generate `main.pdf` and move intermediate files to the `log/` directory.

## Customization
- Update `packs.tex` for theme, colors, and packages.
- Add or remove images in the `pic/` directory.
- Use `chktex main.tex` to check for LaTeX issues.

## Requirements
- TeX Live (with beamer, babel, lmodern, and French language support)
- Bash (for the compile script)

## License
Feel free to use and modify for your own courses.
