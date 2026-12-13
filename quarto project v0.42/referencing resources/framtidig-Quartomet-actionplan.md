# Quartomet: produktplan for Quarto-maler

**Status:** Plan og forslag, ikke dokumentasjon på ferdig implementering  
**Utgangspunkt:** Opprydding av handlingsplan datert 2026-11-13  
**Målplassering:** `Quarto templates/quartomet/`

## 1. Formål og avgrensning

Bygg en **gjenbrukbar Quarto-extension** for OsloMet-rapporter og masteroppgaver. Den skal kunne produsere en ferdig PDF fra én Quarto-bygging, med en egen, metadata-drevet forside integrert i samme dokument. Løsningen skal prioritere korrekt dokumentstruktur, tilgjengelighet, vedlikeholdbarhet og automatisk regresjonstesting.

Dette er **ikke** en plan for å ferdigstille, reparere eller videreføre én bestemt studentoppgave. Eksisterende rapportfiler og tidligere feil kan brukes som testgrunnlag og tekniske erfaringer, men er ikke produktkrav.

### Prinsipper

- Quarto håndterer innhold, metadata og bygging.
- Bruk støttede Quarto- og LaTeX-mekanismer før interne makropatcher.
- Skill innhold, layout, siteringsstil og validering.
- Minimer egendefinert LaTeX og unngå egen `.cls` uten dokumentert behov.
- Ikke slå sammen separate PDF-filer for å lage forsiden.
- En vellykket bygging er ikke tilstrekkelig: tilgjengelighet, semantikk og visuell utforming må testes hver for seg.

## 2. Leveranser

### 2.1 Formater

- Et format for **rapport**.
- Et format for **masteroppgave**.
- Delte stilregler der formatene faktisk har felles krav.
- Separate forsidevarianter og eventuelle innledende deler der formatene krever det.
- A4 som eksplisitt papirstørrelse, med faktisk PDF-størrelse verifisert etter bygging.
- PDF/UA-2 som ønsket valideringsmål for den valgte byggkjeden. Støtte og begrensninger må bekreftes med konkrete bygg og validator.

Arbeidsnavnene `oslomet-report` og `oslomet-thesis` er forslag, ikke eksisterende Quarto-formater.

### 2.2 Metadata-drevet forside

Forsiden skal være en separat maldel og hente variable felt fra dokumentmetadata. Relevante felt kan være tittel, dato, emne, prosjektkode og andre felt som kreves av den aktuelle dokumenttypen. Nøyaktige felt og obligatoriskhet må fastsettes mot gjeldende OsloMet-krav, ikke kopieres fra én oppgave.

**Akseptansekriterier:** Forsiden ligger først i den samme PDF-en som innholdet, metadata vises korrekt, og resultatet består både visuell kontroll og tilgjengelighetsvalidering.

### 2.3 Referanser og kilder

- Valider syntaks og referansenøkler i `references.bib` (navnet skal være konfigurerbart eller standardisert).
- Test at siteringer og litteraturliste følger den **valgte og dokumenterte** stilen.
- Undersøk hvilke krav Kildekompasset og OsloMet faktisk stiller for hver dokumenttype. Ikke anta at «APA» og «Kildekompasset» alene spesifiserer én entydig CSL-fil.
- Bruk `.csl` til siterings- og bibliografiformatering, ikke sideoppsett.

### 2.4 Figurer, tabeller og kode

- Figurer har beskrivende `fig-alt` i `.qmd` og korrekt figurtekst.
- Tabeller har semantisk tabellstruktur og overskriftsceller; de skal ikke erstattes med bilder.
- Figur- og tabelltekster følger valgte formatkrav og testes.
- Lange kodelinjer skal ikke havne utenfor siden. Valgt løsning må bevare korrekt kode og PDF-tagging.

### 2.5 Kvalitetsverktøy

- Ordtelling av `.qmd` etter en eksplisitt tolkning av relevante OsloMet-regler, inkludert dokumenterte unntak.
- Språksjekk, gjerne med en separat skill eller regelsett inspirert av NAVs klarspråk.
- Semantiske LLM-tester som supplement til deterministiske kontroller, ikke som erstatning for dem.
- Uttrekk og kontroll av PDF-ens tekst, struktur og leserekkefølge, inkludert evaluering av hvordan innhold presenteres for en PDF-leser/skjermleser.

## 3. Foreslått arkitektur

| Del | Ansvar |
| --- | --- |
| `.qmd` | Innhold, overskrifter, figurer, tabeller, kryssreferanser, metadata |
| `_quarto.yml` | Dokumentets valg av format og lokale innstillinger |
| `_extension.yml` | Definisjon og konfigurasjon av extensionens formater |
| `preamble.tex` | LaTeX-preamble og eventuell minimal integrasjonskode |
| `partials/titlepage.tex` | Forsidens innhold og formatering via støttet Quarto-template-integrasjon |
| `oslomet.sty` | Gjenbrukbare LaTeX-stilregler |
| `.csl` | Referanse- og siteringsstil |
| `tests/` | Kildekontroll, bygg, tilgjengelighet, struktur og visuell regresjon |

**Viktig teknisk avklaring:** At en fil heter `titlepage.tex`, gjør den ikke automatisk til en fungerende Quarto template-partial. Verifiser den konkrete Quarto-mekanismen, metadataoverføringen og rekkefølgen i generert `.tex` før integrasjonen regnes som ferdig. `include-in-header` er for preamble-innhold, ikke for å plassere en forside i dokumentkroppen.

### Målstruktur, ikke påstått eksisterende filstruktur

```text
Quarto templates/quartomet/
├── _extensions/
│   └── oslomet/
│       ├── _extension.yml
│       ├── oslomet.sty
│       ├── preamble.tex
│       ├── partials/
│       │   └── titlepage.tex
│       └── oslomet.csl
├── examples/
│   ├── report/
│   └── master-thesis/
└── tests/
    ├── source/
    ├── accessibility/
    ├── semantics/
    └── formatting/
```

Strukturen kan endres når det er avklart hvordan de to formatene og deres forsidevarianter best registreres i Quarto. Ingen filer skal antas å eksistere før de er kontrollert.

## 4. Teststrategi

Tester etableres tidlig, og utvides fortløpende. Unngå to separate, overlappende testfaser.

| Testnivå | Kontroller | Metode |
| --- | --- | --- |
| Kilde | Matteavgrensere, kryssreferanser, bibliografinøkler, `fig-alt` | Deterministiske tester før bygg |
| Metadata | Obligatoriske felt, korrekt forsideinnhold | Konfigurasjonskontroll og PDF-uttrekk |
| Bygg | Quarto/LuaLaTeX fullfører, forventede filer produseres | Integrasjonstest |
| Tilgjengelighet | PDF/UA-2, tagging, språk, overskrifter, tabeller, alt-tekst | veraPDF med relevant profil, samt målrettet inspeksjon |
| Dokumentsemantikk | Leserekkefølge, logisk struktur, tekstuttrekk | PDF-strukturverktøy og manuell/LLM-assistert kontroll |
| Visuelt | Forside, kapittelstart, figurer, tabeller, kodelinjer, marger | Sidebilder sammenlignet med godkjent baseline |
| Referanser | Bibliografi og siteringsformat | Fixture med kjente referansetyper og forventet output |
| Ordtelling | Hva som teller med og ikke | Representative `.qmd`-fixtures |
| Språk | Klarspråk, konsistens, uklare formuleringer | Egen skill og eventuelt LLM-vurdering |

### Testspesifikasjoner som må avklares

- **Matte:** Test støtte for `$...$` og `$$...$$`; vurder varsling ved `\(...\)` og `\[...\]` dersom dette er en valgt prosjektkonvensjon. Ikke gjør det til et universelt Quarto-krav uten begrunnelse. Ikke endre kildefiler automatisk.
- **Kapitteloverskrifter:** Test at nummer og tittel vises riktig, at uønsket «Chapter»-etikett og utilsiktet linjeskift ikke oppstår, og at første seksjon plasseres riktig. Eksakte forventninger kan være forskjellige for rapport og masteroppgave.
- **Skjermleser:** Undersøk om kapittelnummer leses på en meningsfull måte og om heading-strukturen er korrekt. XML/taggtre og faktisk leseropplevelse er forskjellige observasjoner.
- **LLM-evaluering:** Kontroller blant annet om PDF-teksten er fullstendig, forståelig og i logisk rekkefølge. Bruk faste testdokumenter og eksplisitte kriterier; ikke behandle modellens skjønn som en formell PDF/UA-validering.
- **Visuell baseline:** Definer et lite, representativt sett med eksempel-PDF-er. Sammenligning må tåle kontrollerte forskjeller fra verktøyversjoner og fontgjengivelse.
- **Reproduserbarhet:** Registrer Quarto-, TeX-/LuaLaTeX-, pakke- og validatorversjoner, samt testresultater.

**Godkjenningsregel:** En build må bestå relevante maskinelle tilgjengelighetstester og de avtalte visuelle og semantiske akseptansekriteriene. Ingen av disse alene er tilstrekkelig.

## 5. Gjennomføringsrekkefølge

### Fase A: Kartlegg krav og etabler testgrunnlag

1. Finn og dokumenter gjeldende OsloMet-krav for rapport og masteroppgave, inkludert forside, A4, referanser, ordtelling og dokumentstruktur.
2. Etabler små representative `.qmd`-eksempler for begge dokumenttyper.
3. Registrer et fungerende PDF/UA-2-byggmiljø og verifiser validatorens faktiske støtte.
4. Lag innledende kilde-, metadata- og PDF-tester.
5. Etabler visuelle baselines først etter at ønsket utforming er godkjent.

### Fase B: Bygg minimal extension

1. Opprett `_extension.yml` og ett minimalt PDF-format.
2. Legg til `preamble.tex` via støttet konfigurasjon.
3. Integrer `titlepage.tex` med Quarto sin støttede template-mekanisme.
4. Bekreft at forsiden genereres i samme PDF, og at preamble kommer før `\begin{document}`.
5. Test bygg, metadata, visuell utforming og PDF/UA-2.

### Fase C: Utvid til begge dokumenttyper

1. Legg til separate formatvalg for rapport og masteroppgave.
2. Skill dokumenttypespesifikke forsider og innledende deler.
3. Del bare stilregler som faktisk er felles.
4. Legg inn eksplisitt A4 og relevante layoutkrav.
5. Implementer og test siteringsstil, figurer, tabeller og kodelister.

### Fase D: Fullfør kvalitetssystemet

1. Utvid regresjonstestene med struktur, leserekkefølge og skjermleserrettet tekstuttrekk.
2. Implementer ordtelling og bibliografiske fixtures.
3. Legg til klarspråk-skill og semantiske LLM-tester.
4. Dokumenter hvordan nye eksempler og godkjente visuelle baselines vedlikeholdes.
5. Kjør full testpakke for begge formater ved hver relevant endring.

## 6. Tekniske erfaringer fra tidligere arbeid

Denne seksjonen er **feilsøkingskunnskap**, ikke krav om å gjenbruke tidligere kode.

### 6.1 Kapittelavstand ved PDF/UA-2-tagging

I en tidligere byggkjede ble `heading/chapter` påvirket av `latex-lab-testphase-sec-template.sty`. Endringer i `\@makechapterhead` og `\@makeschapterhead` ga ikke forventet synlig effekt. Følgende justering ble rapportert å fungere i det miljøet:

```tex
\EditInstance{heading}{chapter}{after-penalty-vspace=0pt}
```

Tidligere observasjon: en overskriftsposisjon ble flyttet fra y=562.1 pt til y=621.9 pt, mens brødtekst ble liggende ved y=654.2 pt. Den aktuelle PDF-en besto veraPDF PDF/UA-2. Dette beviser **ikke** at justeringen er riktig eller nødvendig i nye maler. Inspiser aktiv `latex-lab`-implementasjon, mål PDF-en og valider på nytt før eventuell bruk.

### 6.2 Lange kodelinjer og tagging

I et tidligere dokument ga automatisk linjebryting med `fvextra` feilen `Package tagpdf Error: there is no open structure on the stack` ved avslutning av `codelisting`. En mindre font i `Highlighting`-miljøet ble brukt som lokal løsning og PDF-en ble validert. Dette er et kjent kompatibilitetstilfelle, **ikke** en anbefaling om permanent mindre kodefont. Test alternativer på representative kodeeksempler.

### 6.3 Erfaringer som ikke skal bli produktavhengigheter

- Tidligere filer som `latex/report-layout.tex`, `latex/titlepage.tex` og `tests/test_main_qmd.py` tilhørte en konkret rapport. De kan studeres, men skal ikke forutsettes å finnes i extensionen.
- En tidligere PDF omtalt som `OTHER thesis` var en visuell referanse, ikke en autoritativ OsloMet-standard.
- Konflikten mellom `scrreprt` og `\DocumentMetadata` i et tidligere miljø er et undersøkelsespunkt, ikke et generelt forbud mot en dokumentklasse.
- Kursnavn, prosjektkoder, sensordetaljer, rapportspesifikke appendikser og tidligere sidetall skal ikke hardkodes i en generell mal.

## 7. Åpne beslutninger

Disse punktene er ikke avklart av den opprinnelige planen og skal ikke fylles inn ved gjetning:

1. Nøyaktige OsloMet-krav og forskjeller mellom rapport og masteroppgave.
2. Quarto-versjon, tilgjengelig template-API og korrekt struktur for to formatvarianter.
3. Valg av dokumentklasse og LaTeX-pakker som faktisk fungerer med PDF/UA-2.
4. Korrekt CSL-fil og testgrunnlag for Kildekompasset/APA.
5. Formell definisjon av ordtelling.
6. Hvilke deler av skjermlesertesting som kan automatiseres pålitelig.
7. Terskler og vedlikeholdsregler for visuell regresjon.

## 8. Definisjon av ferdig

Produktet er klart når **begge** formatene kan bygges fra dokumenterte eksempler med metadata-drevne forsider i én PDF per eksempel, når gjeldende formalkrav er dokumentert, og når kildekontroll, bygg, referanser, semantikk, PDF/UA-2 og visuell regresjon gir etterprøvbare resultater. Eventuelle kjente begrensninger skal være eksplisitt dokumentert.
