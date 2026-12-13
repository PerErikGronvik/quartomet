# Thesis starter

Edit `main.qmd`, keep references in `references.bib`, and put images in `figures/`.

Render from this directory with:

```powershell
quarto render main.qmd --to pdf
```

This project uses Quarto, LuaLaTeX, and the standard `report` class. Body text uses Arial, 12 pt, 1.5 line spacing, and left alignment to match the report-format guidance. References use the Norwegian APA manual in English locale; the local CSL prints recorded access dates before DOI or URL links. No Python environment or test suite is required.

The PDF uses A4 paper and American English and targets PDF/UA-2 accessibility. The `report` class keeps the table of contents and lists of figures and tables clickable in tagged PDF output. The title page includes the OsloMet logo and metadata from the YAML header in `main.qmd`. Update the candidate number, course, credits, department, faculty, and institution there. Figure, table, and code captions are bold; code captions use the `Code` label.