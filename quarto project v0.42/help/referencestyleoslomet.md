# Reference styles for an OsloMet thesis

This project has one editable thesis source (`main.qmd`) and one Zotero-exported bibliography (`mybib.bib`). Quarto profiles select citation formatting; they do not create separate writing pipelines or change the thesis layout.

## Choose a profile

| Profile | Citation style | Language setting | Use it when |
| --- | --- | --- | --- |
| `real_apa7` | APA 7 CSL from the Citation Style Language (CSL) repository | `en-GB` | The programme asks for APA 7 and you want the general English-language APA 7 implementation. |
| `apa7_oslomet_norsk` | Norsk APA-manual CSL | `nb-NO` | You are writing in Norwegian and your programme asks for the Norwegian APA-manual conventions. |
| `ap7_oslomet_english` | The same Norsk APA-manual CSL | `en-GB` | You are writing in English but it's reasonable to assume you have to follow the Norwegian APA-manual conventions(but noone really knows). The CSL language localization is English; this is not a separately published official OsloMet English style. |

The profile names are intentionally kept exactly as configured, including `ap7_oslomet_english`.

The English profile does **not** mean that Norwegian-specific source rules become generic APA 7. It applies the Norwegian manual's CSL with English locale terms where the style supports them. If the programme instead requires ordinary APA 7, use `real_apa7`.

## Switch styles

From this folder, render the thesis with one profile at a time:

```sh
quarto render main.qmd --profile real_apa7
quarto render main.qmd --profile apa7_oslomet_norsk
quarto render main.qmd --profile ap7_oslomet_english
```

With no `--profile` argument, Quarto uses the first profile in the configured group, `real_apa7`. Do not activate multiple citation profiles together: their `csl` and `lang` settings conflict. The output remains `main.pdf`; rendering a different style replaces the previous PDF.

## What the styles do, and do not, settle

OsloMet says APA is its most-used reference style but directs students to ask their lecturer when the required style is unclear. Its English guidance links to Kildekompasset APA 7 and the APA Style website. The Norwegian APA-manual is Norway's national APA-based reference standard; it is not a universal OsloMet thesis-layout template. A programme or assignment brief takes precedence over this starter configuration.

Citation styles format in-text citations and reference-list entries. They do not decide the thesis structure, title page, margins, font, or all source-use questions. Those are governed by programme instructions and academic-integrity requirements.

Automated references are only as accurate as the Zotero metadata. Check author or organization names, publication dates, titles, edition, source type, publisher, DOI/URL, and language in Zotero. Keep each source's title and publication metadata in its original language; do not translate bibliographic titles just to match the thesis language. After exporting to `mybib.bib`, inspect rendered examples for the source types used in the thesis.

Pay particular attention to legal sources, standards, translated works, organizational authors, missing dates, webpages that change over time, personal communications, and unusual or unpublished material. These can require rules that differ between APA and Norwegian practice or may not be represented completely by a CSL style. Do not treat a successful render as proof that every reference complies.

The Norwegian CSL is pinned to a repository revision from March 2024. It predates the current Norsk APA-manual v1.13, so verify important and unusual references against the current manual. The general APA CSL is also a community-maintained implementation, not software published or certified by the American Psychological Association. These profiles make output reproducible against their pinned CSL revisions; they cannot guarantee full compliance with later manual revisions.

## Zotero workflow

Use Zotero as the source of truth for reference records. Better BibTeX can keep a stable-key BibTeX export synchronized as `mybib.bib`. Cite those keys in `main.qmd`, for example `[@smith2024]` for a parenthetical citation and `@smith2024` for an author-in-text citation. Do not hand-edit the exported bibliography; fix records in Zotero and export again. Switching a Quarto profile does not require changing citation keys or the bibliography.

## Guidance and style sources

- [OsloMet: APA and referencing (English)](https://www.oslomet.no/en/ul/apa-referencing)
- [OsloMet: APA og referering (Norwegian)](https://www.oslomet.no/ub/apa-referering)
- [Kildekompasset: APA 7th (English)](https://kildekompasset.no/en/referencing-styles/apa-7th/)
- [APA Style: References](https://apastyle.apa.org/style-grammar-guidelines/references)
- [Sikt: Norsk APA-referansestil and current manual](https://www.sikt.no/norsk-apa-referansestil)
- [CSL repository: APA 7 style revision](https://github.com/citation-style-language/styles/tree/3c6698d791a83016d699f50cbbea857f6ee3d2f8)
- [CSL repository: Norsk APA-manual style revision](https://github.com/citation-style-language/styles/tree/140a6571d48b6f915c3d22a3cef325d6c1d7966a)