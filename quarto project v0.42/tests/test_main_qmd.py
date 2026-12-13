"""Source checks for main.qmd; these do not require rendering the PDF.

Run from the thesis directory with:
python -m unittest discover -s tests -p "test_main_qmd.py" -v
"""

from collections import Counter
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
QMD_PATH = ROOT / "main.qmd"
BIB_PATH = ROOT / "mybib.bib"
FENCE_PATTERN = re.compile(r"^\s*(`{3,}|~{3,})")
INLINE_CODE_PATTERN = re.compile(r"(?<!`)`+[^`]*`+(?!`)")
IMAGE_PATTERN = re.compile(r"!\[([^\]]*)\]\([^)]*\)(?:\{([^}]*)\})?")
LABEL_PATTERN = re.compile(r"\{#((?:fig|tbl|lst)-[\w-]+)(?=\s|})")
CROSS_REFERENCE_PATTERN = re.compile(r"(?<![\w])@((?:fig|tbl|lst)-[\w-]+)")
CITATION_PATTERN = re.compile(r"(?<![\w])@([A-Za-z][\w-]*)")
BIB_KEY_PATTERN = re.compile(r"(?m)^\s*@\w+\s*\{\s*([^,\s]+)\s*,")


def markdown_lines(source):
    lines = []
    fence = None

    for line_number, line in enumerate(source.splitlines(), start=1):
        match = FENCE_PATTERN.match(line)
        if match:
            marker = match.group(1)
            if fence is None:
                fence = (marker[0], len(marker))
            elif marker[0] == fence[0] and len(marker) >= fence[1]:
                fence = None
            continue
        if fence is not None:
            continue

        line = INLINE_CODE_PATTERN.sub("", line)
        lines.append((line_number, line))

    return lines


class MainQmdSourceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = QMD_PATH.read_text(encoding="utf-8")
        cls.lines = markdown_lines(cls.source)
        cls.markdown = "\n".join(line for _, line in cls.lines)

    def test_display_math_uses_project_delimiters(self):
        matches = []
        pattern = re.compile(r"(?<!\\)\\[\[\]]")
        for line_number, line in self.lines:
            matches.extend(
                (line_number, match.group()) for match in pattern.finditer(line)
            )

        details = ", ".join(f"line {line}: {token}" for line, token in matches)
        self.assertFalse(
            matches,
            f"Found {details}. Use $$...$$ for display math in this project.",
        )

    def test_inline_math_uses_project_delimiters(self):
        matches = []
        pattern = re.compile(r"(?<!\\)\\[()]")
        for line_number, line in self.lines:
            matches.extend(
                (line_number, match.group()) for match in pattern.finditer(line)
            )

        details = ", ".join(f"line {line}: {token}" for line, token in matches)
        self.assertFalse(
            matches,
            f"Found {details}. Use $...$ for inline math in this project.",
        )

    def test_dollar_math_delimiters_are_balanced(self):
        display_delimiters = re.findall(r"(?<!\\)\$\$", self.markdown)
        inline_text = re.sub(r"(?<!\\)\$\$", "", self.markdown)
        inline_delimiters = re.findall(r"(?<!\\)\$", inline_text)

        self.assertEqual(
            len(display_delimiters) % 2,
            0,
            "Unmatched $$ delimiter; pair display math with $$...$$.",
        )
        self.assertEqual(
            len(inline_delimiters) % 2,
            0,
            "Unmatched $ delimiter; pair inline math with $...$.",
        )

    def test_quarto_references_resolve_and_labels_are_unique(self):
        labels = LABEL_PATTERN.findall(self.source)
        duplicates = sorted(
            label for label, count in Counter(labels).items() if count > 1
        )
        references = {
            reference
            for _, line in self.lines
            for reference in CROSS_REFERENCE_PATTERN.findall(line)
        }
        missing = sorted(references - set(labels))

        self.assertFalse(duplicates, f"Duplicate Quarto labels: {duplicates}")
        self.assertFalse(missing, f"Unresolved Quarto references: {missing}")

    def test_bibliography_citations_have_entries(self):
        bib_text = BIB_PATH.read_text(encoding="utf-8")
        bib_keys = set(BIB_KEY_PATTERN.findall(bib_text))
        cited_keys = {
            citation
            for _, line in self.lines
            for citation in CITATION_PATTERN.findall(line)
        }
        label_keys = {
            reference
            for _, line in self.lines
            for reference in CROSS_REFERENCE_PATTERN.findall(line)
        }
        missing = sorted(cited_keys - label_keys - bib_keys)

        self.assertFalse(missing, f"Citations missing from references.bib: {missing}")

    def test_images_have_explicit_alt_text(self):
        missing_alt = []
        for line_number, line in self.lines:
            for match in IMAGE_PATTERN.finditer(line):
                alt_text, attributes = match.groups()
                has_alt_attribute = bool(
                    attributes and re.search(r"\bfig-alt\s*=", attributes)
                )
                if not alt_text.strip() and not has_alt_attribute:
                    missing_alt.append(line_number)

        self.assertFalse(
            missing_alt,
            "Add Markdown alt text or an explicit fig-alt attribute on lines "
            f"{missing_alt}.",
        )


if __name__ == "__main__":
    unittest.main()
