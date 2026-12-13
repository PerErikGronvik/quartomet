# Chapter and front-matter spacing attempt log

Updated: 2026-11-13

## Issue

The cover, contents and list pages, chapter-opening pages, and References appear too low on the page. The user-provided screenshot shows the Chapter 7 heading well below the top. Ordinary body pages are to remain unchanged.

## Verified baseline

- The active class is LaTeX `report`.
- The installed `report.cls` defines both `\@makechapterhead` and `\@makeschapterhead` with `\vspace*{50\p@}` at the start.
- The class also inserts `\vskip 20\p@` between the chapter label (for example, “Chapter 7”) and the chapter title. This is a separate gap from the space above the heading.
- In the rendered baseline PDF, using PyPDF text coordinates measured from the bottom of the 792 pt page, the headings for Table of contents, Lists of Figures and Tables, Chapters 1–7, and References were at y=562.1 pt. A normal body-text line on page 8 was at y=654.2 pt.
- The `OTHER thesis` reference heading was previously measured at y=620.76 pt. The current heading therefore needs to move up, while normal body pages should stay where they are.

An earlier response focused on the 20 pt gap within the chapter heading and on `\onehalfspacing`. The screenshot and page-position measurements clarify that the current complaint is primarily the heading's position on the page; those are distinct spacing effects and should not be conflated.

## Attempts and outcomes

| Attempt | Result |
|---|---|
| Switch from `report` to `scrreprt` to match `OTHER thesis` | Failed: LuaLaTeX reported `Fatal Class scrreprt Error: \DocumentMetadata not supported!` with the current PDF/UA-2 setup. |
| Earlier direct redefinitions/overrides of the `report` chapter-heading macros | Several variants were tried in earlier work; they did not change the rendered heading and were removed. The retained history does not preserve every variant or an exact attempt count. |
| Extract the cover into `latex/titlepage.tex` and rename the shared settings file to `latex/report-layout.tex` | This separated the cover but did not change chapter-heading positions. The build passed PDF/UA-2 validation. |
| Remove explicit `\vspace`/`\vfill` from the cover and use single spacing locally there | Changed only the cover. The chapter headings remained at y=562.1 pt; ordinary body pages remained unchanged. |
| Patch both chapter macros from 50 pt to 0 pt directly in the preamble | The render completed and passed PDF/UA-2, but measured heading coordinates remained y=562.1 pt. This attempt did not fix the issue. |
| Schedule the same patch at `begindocument/end` | A Quarto render passed PDF/UA-2. A direct diagnostic compile confirmed that `\@makechapterhead` and `\@makeschapterhead` contain `\vspace*{0\p@}` after the hook. Despite that, rendered headings remained at y=562.1 pt. The patch executes but does not change the PDF position, so another layout mechanism is involved. |
| Edit the tagged-PDF heading template instance | The loaded `latex-lab-testphase-sec-template.sty` defines `heading/chapter` with `after-penalty-vspace=60pt`. Changing that setting with `\EditInstance{heading}{chapter}{after-penalty-vspace=0pt}` moved the target headings to y=621.9 pt. The body-text baseline remains y=654.2 pt, and veraPDF passed PDF/UA-2. |

## Attempt count and current status

The available history confirms multiple earlier macro attempts, but does not contain a reliable count of 35 distinct solutions. No exact count is claimed here.

The heading-position issue is now fixed and verified. The direct class-macro patches were ineffective because PDF/UA sectioning uses its own heading template; the template instance controls the visible top skip.
