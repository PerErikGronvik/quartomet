# Quarto and TeX Setup (Windows)

This project renders PDF with Quarto and LuaLaTeX. Quarto CLI and the TeX distribution are separate tools; neither is a Python or Node.js package. Install them on the computer, not inside the repository.

## 1. Install Quarto

Download and run the official Windows installer from [Quarto Get Started](https://quarto.org/docs/get-started/). Close and reopen the terminal after installation, then check:

```powershell
quarto --version
```

## 2. Install a TeX distribution

For the simplest Quarto setup, install Quarto-managed TinyTeX from a terminal:

```powershell
quarto install tinytex
```

This downloads a TeX distribution to the user toolchain, outside this project. It is a real download; run it only when you are ready to install the PDF toolchain. Quarto recommends TinyTeX and can install missing TeX packages automatically during PDF rendering. See [Quarto's PDF engine documentation](https://quarto.org/docs/output-formats/pdf-engine.html).

Check Quarto's tool inventory:

```powershell
quarto list tools
```

The project selects `lualatex` in `_quarto.yml`; a successful PDF render confirms Quarto can invoke it. This project uses Quarto/Pandoc `citeproc` with CSL styles, so Biber is not required. Biber is a bibliography backend used by BibLaTeX workflows; do not install it for this project unless the citation backend is deliberately changed.

### SVG support (if adding SVG figures)

The current thesis example uses PNG and does not require an SVG converter. If you later add SVG figures, Quarto needs `rsvg-convert` (provided by librsvg) on `PATH` to convert them for PDF output; Word output may omit SVGs when the converter is unavailable. Quarto's [PDF SVG guidance](https://quarto.org/docs/output-formats/pdf-basics.html#svg-images) lists Windows installation options:

```powershell
choco install rsvg-convert
```

or, with Scoop:

```powershell
scoop bucket add r-bucket https://github.com/cderv/r-bucket.git
scoop install rsvg-convert
```

These install a system utility; choose one only if you use that package manager. Alternatively, provide a compatible PNG figure and update the QMD image reference, as this project currently does.

## 3. Set up Zotero and the library-catalog browser workflow

Install the [Zotero desktop app](https://www.zotero.org/download/) and the [Zotero Connector](https://www.zotero.org/download/connectors) for the browser you use. They are separate: the Connector is a browser extension; Zotero is the reference library application.

To save a record from the OsloMet library catalog (Oria), open its record page in the browser and use the Zotero Connector button. Zotero selects a matching catalog translator when one is available; no separate BIBSYS browser plug-in is required for this workflow. Check the imported title, author, date, publisher, ISBN/DOI, and URL. If the Connector does not recognize a record, export it from the catalog as RIS or BibTeX and import that file into Zotero. Avoid retyping records when metadata can be imported.

## 4. Install Better BibTeX and export the project bibliography

Better BibTeX (BBT) is the Zotero plug-in that supplies stable citation keys and Better BibTeX export. It installs into Zotero, not into the browser:

1. Download the `.xpi` from the [Better BibTeX latest release](https://github.com/retorquere/zotero-better-bibtex/releases/latest).
2. In Zotero, open **Tools > Plugins**, open the gear menu, choose **Install Plugin From File...**, and select the downloaded `.xpi`. Restart Zotero if requested. See the [official BBT installation steps](https://retorque.re/zotero-better-bibtex/installation/).
3. Check the Better BibTeX citation-key preferences. Do not change the key pattern casually: keys already cited in `main.qmd` must continue to exist in the exported bibliography.
4. In your working thesis project, right-click the collection or library to export and choose **Export Collection...** or **Export Library...**. Select **Better BibTeX**, enable **Keep updated**, and save to that project's bibliography file (for example, `mybib.bib`). Use a focused collection if it contains all sources needed by the document; otherwise export the library.
5. Verify that the export contains every key cited in `main.qmd`. The template's `mybib.bib` is sample/template content, not a production export target: keep the distributable template intact and export your Zotero library into your own working copy. Make citation-key changes in Zotero/BBT, not by editing the exported `.bib` file by hand.

The ordinary **Keep updated** feature regenerates the local file when Zotero records change. Review and commit `mybib.bib` through Git as usual. Do not enable Better BibTeX's separate Git push integration for this project.

## 5. Run a render check

From the `quarto project` directory:

```powershell
quarto render main.qmd
```

Quarto may download missing TeX packages on the first render. Review the download prompts/output, and allow time for the initial setup. Profile-specific commands are in the [reference profile guide](referencestyleoslomet.md).

## Keep the repository small

Do not copy Quarto installers, TinyTeX/TeX Live, downloaded packages, or tool caches into this folder or commit them to Git. They are machine-level prerequisites. Keep generated HTML/TeX or Word files only when they are intended project artifacts; auxiliary LaTeX build files are covered by this folder's `.gitignore`.

This project currently has no Python dependency manifest or Python-based test tooling, so Poetry and a `.venv` are not required to render it. If Python automation is added later, use Poetry for those Python dependencies and configure an in-project `.venv`; that environment still does not replace Quarto or TeX.

## Official references

- [Quarto installation](https://quarto.org/docs/get-started/)
- [Quarto PDF engines and TinyTeX](https://quarto.org/docs/output-formats/pdf-engine.html)
- [Zotero download: desktop app and browser connectors](https://www.zotero.org/download/)
- [Zotero: adding items, browser Connector, and metadata checks](https://www.zotero.org/support/adding_items_to_zotero)
- [Better BibTeX installation](https://retorque.re/zotero-better-bibtex/installation/)
- [Better BibTeX automatic export](https://retorque.re/zotero-better-bibtex/exporting/auto/)
