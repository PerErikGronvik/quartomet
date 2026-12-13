"""Regression checks for the rendered thesis PDF.

Run `quarto render main.qmd --to pdf` before
`python -m unittest discover -s tests -v`.
"""

from pathlib import Path
import re
import unittest

from pypdf import PdfReader


ROOT = Path(__file__).resolve().parents[1]
PDF_PATH = ROOT / "main.pdf"
QMD_PATH = ROOT / "main.qmd"
A4_SIZE_PT = (595.276, 841.89)
MAX_HEADING_TOP_PT = 175
MAX_HEADING_TOP_SPREAD_PT = 8


def normalize(text):
    return re.sub(r"\s+", " ", text).strip()


def headings_from_qmd():
    lines = QMD_PATH.read_text(encoding="utf-8").splitlines()
    headings = []
    fence = None
    chapter_number = 0
    appendix_number = 0
    in_appendix = False

    for line in lines:
        fence_match = re.match(r"^\s*(`{3,}|~{3,})", line)
        if fence_match:
            marker = fence_match.group(1)
            if fence is None:
                fence = (marker[0], len(marker))
            elif marker[0] == fence[0] and len(marker) >= fence[1]:
                fence = None
            continue
        if fence is not None:
            if re.fullmatch(r"\\appendix", line.strip()):
                in_appendix = True
            continue

        match = re.match(r"^(#{1,2})\s+(.+?)\s*$", line)
        if not match:
            continue

        level, raw_title = match.groups()
        title = re.sub(r"\s*\{[^{}]*\}\s*$", "", raw_title).strip()
        if len(level) == 1:
            numbered = not bool(
                re.search(r"\{[^{}]*\.unnumbered\b[^{}]*\}", raw_title)
            )
            if numbered:
                if in_appendix:
                    appendix_number += 1
                    number = chr(ord("A") + appendix_number - 1)
                else:
                    chapter_number += 1
                    number = str(chapter_number)
            else:
                number = None
            headings.append(
                {
                    "title": title,
                    "numbered": numbered,
                    "number": number,
                    "first_section": None,
                }
            )
        elif headings and headings[-1]["first_section"] is None:
            headings[-1]["first_section"] = title

    return headings


def page_lines(page):
    chunks = []

    def collect(text, current_matrix, text_matrix, font_dictionary, font_size):
        if text.strip():
            chunks.append(
                (
                    float(text_matrix[4]),
                    float(text_matrix[5]),
                    float(font_size),
                    text,
                )
            )

    page.extract_text(visitor_text=collect)
    baselines = {}
    for x, y, font_size, text in chunks:
        baseline = round(y, 1)
        baselines.setdefault(baseline, []).append((x, font_size, text))

    page_height = float(page.mediabox.height)
    lines = []
    for baseline, parts in baselines.items():
        parts.sort(key=lambda part: part[0])
        text = normalize("".join(part[2] for part in parts))
        top = page_height - baseline - max(part[1] for part in parts)
        lines.append((top, text, max(part[1] for part in parts)))
    return sorted(lines)


def locate_heading(reader, heading):
    first_word = normalize(heading["title"]).split()[0].casefold()
    matches = []

    for page_index, page in enumerate(reader.pages):
        lines = [line for line in page_lines(page) if line[0] < 330]
        for start in range(min(3, len(lines))):
            if lines[start][2] < 20:
                continue
            candidate = lines[start][1].casefold()
            if heading["numbered"]:
                starts_correctly = candidate.startswith(
                    f"{heading['number'].casefold()} "
                )
                contains_title = first_word in candidate
                matches_heading = starts_correctly and contains_title
            else:
                matches_heading = candidate.startswith(first_word)
            if matches_heading:
                matches.append((page_index, lines[start][0], lines[start][1]))
                break

    return matches


class PdfRegressionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not PDF_PATH.is_file():
            raise FileNotFoundError(f"{PDF_PATH} missing; render the PDF first")
        cls.reader = PdfReader(str(PDF_PATH))
        cls.headings = headings_from_qmd()

    def test_all_pages_are_a4(self):
        for page_number, page in enumerate(self.reader.pages, start=1):
            with self.subTest(page=page_number):
                self.assertAlmostEqual(
                    float(page.mediabox.width), A4_SIZE_PT[0], delta=1
                )
                self.assertAlmostEqual(
                    float(page.mediabox.height), A4_SIZE_PT[1], delta=1
                )

    def test_every_qmd_top_level_heading_is_found_once(self):
        for heading in self.headings:
            with self.subTest(heading=heading["title"]):
                self.assertEqual(len(locate_heading(self.reader, heading)), 1)

    def test_top_level_headings_start_near_the_top(self):
        positions = []
        for heading in self.headings:
            with self.subTest(heading=heading["title"]):
                matches = locate_heading(self.reader, heading)
                self.assertEqual(len(matches), 1)
                top = matches[0][1]
                positions.append(top)
                self.assertLessEqual(top, MAX_HEADING_TOP_PT)

        self.assertLessEqual(
            max(positions) - min(positions), MAX_HEADING_TOP_SPREAD_PT
        )

    def test_heading_numbering_matches_qmd(self):
        for heading in self.headings:
            with self.subTest(heading=heading["title"]):
                matches = locate_heading(self.reader, heading)
                self.assertEqual(len(matches), 1)
                first_line = matches[0][2]
                self.assertNotRegex(first_line, r"(?i)^chapter\b")
                if heading["numbered"]:
                    expected_number = re.escape(heading["number"])
                    number_and_title = re.match(
                        rf"^{expected_number}\s+(.+)$", first_line
                    )
                    self.assertIsNotNone(number_and_title)
                    first_word = normalize(heading["title"]).split()[0].casefold()
                    self.assertTrue(
                        number_and_title.group(1).casefold().startswith(first_word),
                        f"Unexpected text between number and title: {first_line!r}",
                    )
                else:
                    self.assertEqual(first_line.casefold(), heading["title"].casefold())

    def test_first_section_stays_on_the_heading_page(self):
        for heading in self.headings:
            section = heading["first_section"]
            if not section:
                continue
            with self.subTest(heading=heading["title"], section=section):
                matches = locate_heading(self.reader, heading)
                self.assertEqual(len(matches), 1)
                page_text = normalize(
                    self.reader.pages[matches[0][0]].extract_text() or ""
                )
                self.assertIn(normalize(section).casefold(), page_text.casefold())


if __name__ == "__main__":
    unittest.main()
