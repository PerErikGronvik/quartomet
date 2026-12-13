# Buggrapport: Quarto/OsloMet-PDF

Dato: 2026-11-13

Denne rapporten skiller mellom feil som er reprodusert i gjeldende prosjekt, kjente formateringsavvik og eldre advarsler som må kontrolleres på nytt. Den er en teknisk statusrapport, ikke en normativ OsloMet-formatmal.

## Reproduserte feil og avvik

| Prioritet | Problem | Observasjon | Konsekvens |
|---|---|---|---|
| Høy | `scrreprt` kan ikke bygges med gjeldende PDF/UA-2-oppsett | Med `documentclass: scrreprt` feiler LuaLaTeX med `Fatal Class scrreprt Error: \DocumentMetadata not supported!`. | Klassen som brukes av `OTHER thesis` kan ikke velges direkte uten en kompatibel løsning for PDF/UA-2. |
| Lukket | Kapitteloppsettet avviker fra referansedokumentet | PDF/UA-seksjonsmalen la inn et eget 60 pt toppmellomrom, uavhengig av `report.cls`. Dette er nå satt til 0 pt via malens `heading/chapter`-instans. Overskriftene flyttet fra y=562.1 pt til y=621.9 pt; brødteksten forble på y=654.2 pt. Bygget besto veraPDF PDF/UA-2. | Kapittel-, innholds-, figur-/tabelliste- og referanseoverskrifter starter høyere uten å flytte vanlige brødtekstsider. Se [spacing-attempt-log.md](spacing-attempt-log.md) for forsøk og målinger. |
| Lukket | Kapitteloverskriften hadde overflødig «Chapter» og et eget linjeskift før tittelen | Den taggede heading-instansen er endret slik at kapittelnummer og tittel inngår i én overskrift, uten «Chapter» eller et hardt skille mellom nummer og tittel. Eksisterende skriftstørrelser er beholdt; lange titler brytes bare naturlig ved tekstbredden. | Regresjonstestene kontrollerer at kapittel 2 starter med `2 Software design and ...`, ikke får en separat nummer-/tittellinje, og at første seksjon ikke skyves til en ny side. |
| Lukket for gjeldende rapport | Forside og rapportoppsett var blandet i `latex/preamble.tex` | I gjeldende rapport ligger forsideutformingen i `latex/titlepage.tex`; `latex/report-layout.tex` inneholder rapportinnstillinger og kobler Quarto-kallet `\maketitle` til forsiden. | Forsiden kan endres som en egen sidekomponent uten å endre Quarto-dokumentstrukturen eller lage en separat PDF. Dette betyr ikke at den framtidige template-mappen allerede har en `titlepage.tex`; se kravene nedenfor. |
| Middels | Figurtekst er avhengig av interne taggingsgrensesnitt | `\@makecaption` overstyres, og `\UseTaggingSocket` brukes manuelt for å oppnå én venstrejustert linje med fet etikett og kursiv tittel. Den fungerer i siste validerte bygg, men er tett koblet til LaTeXs interne implementasjon. | Endringer i LaTeX/tagpdf kan påvirke utseende eller tilgjengelighet. En deklarativ løsning bør undersøkes, men må ikke svekke PDF/UA-2. |
| Visuell kontroll gjenstår | A4-kravet er implementert; sideskift og marger må kontrolleres | `_quarto.yml` angir nå `papersize: a4`. Den nybygde PDF-en er 595.276 × 841.89 pt (23 sider), og veraPDF PDF/UA-2-validering besto. | Kontroller at A4-formatet ikke gir uønskede sideskift, marger eller tabellbrudd før avviket lukkes helt. |

## Krav for framtidig Quarto-template

Referansematerialet skal flyttes av brukeren til `Quarto templates/quartomet`. Dette er målplasseringen, ikke en bekreftelse på at extension-filene allerede finnes der.

Template-arbeidet må bevare ansvarsdelingen:

- `preamble.tex` skal være LaTeX-preamble-inngangen som Quarto-formatet inkluderer. Den skal ikke inneholde selve forsideinnholdet eller fungere som en dokumentklasse.
- En separat `titlepage.tex`/Quarto template-partial for OsloMet-forsiden må opprettes når extensionen implementeres og kobles til Quarto-tittelseksjonen, slik at forsiden og rapporten bygges til én PDF.
- Gjenbrukbare stilregler hører hjemme i en `.sty`-fil; oppgavespesifikke forsideverdier bør komme fra dokumentmetadata.
- Kontroller den genererte `.tex`-rekkefølgen, den ferdige PDF-en visuelt og PDF/UA-2-valideringen. Ikke bruk PDF-sammenslåing som snarvei rundt template-integrasjonen.

## Status for tilgjengelighet og bygg

- Den sist fullførte Quarto-byggingen med `documentclass: report` og `pdf-standard: ua-2` ble godkjent av veraPDFs PDF/UA-2-validering.
- Den sist fullførte PDF-en har 20 A4-sider (595.276 × 841.89 pt). Den besto veraPDF PDF/UA-2-validering. Kontroll av strukturtreet fant to semantiske `/Table`-elementer med `/TH`- og `/TD`-celler, samt detaljert `/Alt`-tekst på arbeidsflytfiguren.
- PDF-regresjonstestene ligger i `tests/test_pdf_regression.py` og kontrollerer A4-sidestørrelse, at alle toppnivåoverskrifter finnes én gang og starter konsistent, at nummer og tittel deler overskriftslinje, og at første seksjon står på samme side.
- Kildekontrollene ligger i `tests/test_main_qmd.py`. De sjekker matteavgrensere med konkrete syntaksanbefalinger, balanserte `$`-avgrensere, kryssreferanser, bibliografiske nøkler og alternativ tekst. Begge testfilene kjøres med `python -m unittest discover -s tests -v`.
- Den nåværende énlinjede figurteksten er bekreftet i PDF-teksten. En tidligere utgave av den manuelle taggingskoden ga nestede `/P`-elementer og feilet validering; den utgaven ble rettet.
- Dette er ikke et argument for å fjerne tilgjengelighetstagger eller gå over til PDF-sammenslåing. Slutt-PDF-en må valideres etter enhver endring.

## Eldre advarsler som må kontrolleres på nytt

En tidligere inspeksjon rapporterte følgende LaTeX-advarsler:

- `Destination 'figure.caption.5' has no related structure. /Ref not updated.`
- `Unused \captionsetup[codelisting]`

De er ikke bekreftet som feil i siste validerte bygg. Kontroller en ny, ren kompilering og avgjør deretter om de fortsatt forekommer og om de påvirker PDF/UA-2.

## Foreslåtte lukningskriterier

1. Forside og hovedrapport har tydelig atskilt ansvar, men leveres fortsatt som én Quarto-generert PDF.
2. Kapitteloverskrifter samsvarer visuelt med godkjent OsloMet-referanse uten å endre dokumentstrukturen eller gjøre kapittelnummerering feil.
3. Den ferdige PDF-en er A4 (595.28 × 841.89 pt), med kontrollerte sideskift og bestått PDF/UA-2-validering.
4. `quarto render main.qmd --to pdf` fullføres uten uavklarte feil.
5. Den endelige PDF-en består veraPDF PDF/UA-2-validering, og figurens alternative tekst og tabellenes semantiske struktur består.
