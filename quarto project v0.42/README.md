# OsloMet Quarto report template

Write in `main.qmd`. The project uses Quarto's normal PDF renderer with the supplied OsloMet report class and cover-page package. Quarto keeps the generated `.tex` for inspection; edit the QMD and template sources, not the generated TeX.

Select one citation profile when rendering. The profiles change citation metadata only; they all render the same source and bibliography. See [the profile guide](help/referencestyleoslomet.md) for details and limitations. Separate citation demonstrations are in `examples/`.

For Windows Quarto and TeX installation and verification steps, see [toolchain setup](help/toolchain-setup.md).

Render the default profile (`real_apa7`) from this directory with:

```sh
quarto render main.qmd
```

To select another profile:

```sh
quarto render main.qmd --profile apa7_oslomet_norsk
quarto render main.qmd --profile ap7_oslomet_english
```

Requirements: Quarto and a TeX distribution with LuaLaTeX and the packages required by the university class. Citations use Quarto/Pandoc `citeproc` and CSL, so Biber is not required. The supplied class uses the `report` structure; top-level QMD headings are configured as chapters. The example figure uses PNG for compatibility with PDF and Word output.

## Output formats

The configured PDF render retains the generated LaTeX source (`keep-tex: true`):

```powershell
quarto render main.qmd --to pdf
```

This produces `main.pdf` and `main.tex` when rendering succeeds. To create a Word draft:

```powershell
quarto render main.qmd --to docx
```

The DOCX command produced `main.docx` with the PNG figure. Word output does not use the supplied LaTeX class or cover-page layout; assess whether a Word reference template and format-specific source content are needed before treating it as a submission-ready document.

## Verified tool versions

On 2026-10-11, Quarto reported version `1.10.18`; `quarto list tools` reported TinyTeX `v2026.10`. The PDF test log reported LuaHBTeX `1.24.0` (TeX Live 2026). Record these versions when updating the toolchain so later render changes can be compared against this baseline.

Put thesis images in `figures/`. Name each file after its content in lowercase kebab-case, such as `participant-flow.png` or `interview-setting.jpg`; do not put a figure number in the filename because Quarto numbers figures by document order. Use a descriptive Quarto label such as `fig-participant-flow` when you need to refer to a figure in the text. The example image is `figures/mixed-methods-overview.png`.

The cover uses the local `duoprojectforside` package and its generic `duoforside` layout. The required `OSLOMET-logo.png` is included in this directory. Department and programme details are in `latex/title.tex`; references go in `mybib.bib`.

The PDF defaults to A4 and tagged PDF/UA-2 output. The starter document places the table of contents and lists of figures and tables after the abstract and acknowledgements. The title page uses the `candidate`, `course`, `credits`, and `department` metadata in `main.qmd`. English profiles use American English; the Norwegian profile sets Norwegian language metadata.

## Tests

The test suite checks QMD source, bibliography references, image alt text, PDF page size and heading layout, and tagged chapter headings. Install its Python dependency and run the source checks with:

```powershell
python -m pip install -r tests\requirements.txt
python -m unittest discover -s tests -p "test_main_qmd.py" -v
```

After rendering the PDF, run the complete suite:

```powershell
python -m unittest discover -s tests -v
```

On 2026-10-11, the PDF and DOCX commands above rendered successfully with the PNG figure. The PDF configuration retains its generated `main.tex`. Regenerate outputs after changing template sources. The folder-local `.gitignore` excludes LaTeX auxiliary files, but intentionally does not ignore HTML, TeX, or Word documents.
