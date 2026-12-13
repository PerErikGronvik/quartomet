# Quarto Project Audit

## Setup Status

| Tool / workflow | Status | Evidence / notes |
| --- | --- | --- |
| Quarto CLI | Installed and verified | Version `1.10.18` on 2026-10-11. |
| TinyTeX / LuaLaTeX | Installed and verified | `quarto list tools` reports TinyTeX `v2026.10`; render log reports LuaHBTeX `1.24.0` (TeX Live 2026). |
| Zotero, Connector, Better BibTeX | User-marked done | Better BibTeX comparison export exists. A sample export shows `langid` and `urldate`; verify source metadata and existing citekeys before replacing `mybib.bib`. |
| Biber | Not needed | The project uses Pandoc citeproc/CSL, visible in generated TeX as `CSLReferences`; Biber is for BibLaTeX workflows. |
| SVG converter (`rsvg-convert`) | Not installed; not currently needed | The starter figure now uses PNG, which rendered in PDF and Word without an SVG conversion dependency. |

## Test Results

| Test | Result | Notes |
| --- | --- | --- |
| Main PDF: `quarto render main.qmd --to pdf` | Passed with PNG | `main.pdf` created with the renamed report class and cover; `main.tex` is retained by `keep-tex: true`. |
| Main Word: `quarto render main.qmd --to docx` | Passed with PNG | `main.docx` created without the previous SVG warning. Word output does not inherit the LaTeX class or cover layout. |
| Example HTML, `real_apa7` | Passed | HTML output is in `examples/rendered/real_apa7/`. |
| Example HTML, `apa7_oslomet_norsk` | Passed | HTML output is in `examples/rendered/apa7_oslomet_norsk/`. |
| Example HTML, `ap7_oslomet_english` | Passed | HTML output is in `examples/rendered/ap7_oslomet_english/`. |
| Access-date formatting | Confirmed in example output | The no-author webpage with `urldate` rendered as “Retrieved 11 October 2026” in English and “Hentet 11. oktober 2026” in Norwegian. This verifies CSL formatting for the example, not the current main reference list. |
| Example PDF, `real_apa7` | Passed with temporary path setup | Render succeeded after temporarily adding the project root to TeX's `TEXINPUTS`, so TeX could locate `oslomet-report.cls` and `oslomet-cover.sty`. The normal subfolder render still needs a durable class/package path solution if example PDFs are required. |

The PDF example fix also changed `latex/title.tex` to run the mandatory cover at document start rather than during the preamble. That render passed with the temporary `TEXINPUTS` setting.

## Next Steps

| Priority | Action | Status |
| --- | --- | --- |
| 1 | Inspect the generated PDF front page, figure, and retained `.tex`. | Render passed; visual inspection pending |
| 2 | Decide whether DOCX needs a reference template and format-specific content for a usable cover and table of contents. | Review `main.docx`; raw LaTeX cover/TOC commands do not transfer to Word |
| 3 | Decide whether example PDFs are required; if yes, make class/package paths work without a temporary `TEXINPUTS` setting. | Pending |
| 4 | Keep the README output commands and tool-version baseline current. | Updated after successful PDF/DOCX renders |
