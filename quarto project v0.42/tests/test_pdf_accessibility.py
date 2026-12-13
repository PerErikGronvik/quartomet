"""Checks the tagged structure of the rendered thesis PDF."""

from pathlib import Path
import unittest

from pypdf import PdfReader


ROOT = Path(__file__).resolve().parents[1]
PDF_PATH = ROOT / "main.pdf"


def resolve(value):
    return value.get_object() if hasattr(value, "get_object") else value


def structure_elements(reader):
    root = resolve(reader.trailer["/Root"])["/StructTreeRoot"]
    elements = []

    def visit(value):
        value = resolve(value)
        if isinstance(value, list):
            for item in value:
                visit(item)
        elif hasattr(value, "get") and str(value.get("/Type")) == "/StructElem":
            elements.append(value)
            visit(value.get("/K"))

    visit(resolve(root).get("/K"))
    return elements


def direct_structure_children(element):
    children = resolve(element.get("/K"))
    if not isinstance(children, list):
        children = [children]
    return [
        child
        for child in (resolve(value) for value in children)
        if hasattr(child, "get") and str(child.get("/Type")) == "/StructElem"
    ]


def has_marked_content(value):
    value = resolve(value)
    if isinstance(value, list):
        return any(has_marked_content(item) for item in value)
    if not hasattr(value, "get"):
        return False
    if str(value.get("/Type")) == "/MCR":
        return value.get("/MCID") is not None
    if str(value.get("/Type")) == "/StructElem":
        return has_marked_content(value.get("/K"))
    return False


class PdfAccessibilityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not PDF_PATH.is_file():
            raise FileNotFoundError(f"{PDF_PATH} missing; render the PDF first")
        cls.reader = PdfReader(str(PDF_PATH))
        cls.elements = structure_elements(cls.reader)
        cls.role_map = resolve(cls.reader.trailer["/Root"])[
            "/StructTreeRoot"
        ].get_object().get("/RoleMap", {})

    def test_numbered_chapter_headings_are_tagged_as_headings_with_number_labels(
        self,
    ):
        self.assertEqual(str(self.role_map.get("/chapter-heading")), "/H1")
        self.assertEqual(str(self.role_map.get("/heading-number")), "/Lbl")

        chapter_headings = [
            element
            for element in self.elements
            if str(element.get("/S")) == "/chapter-heading"
        ]
        self.assertTrue(chapter_headings)

        numbered_chapters = []
        for heading in chapter_headings:
            number_labels = [
                child
                for child in direct_structure_children(heading)
                if str(child.get("/S")) == "/heading-number"
            ]
            if number_labels:
                numbered_chapters.append((heading, number_labels))

        self.assertTrue(numbered_chapters)
        for heading, number_labels in numbered_chapters:
            with self.subTest(title=heading.get("/T")):
                self.assertTrue(has_marked_content(heading.get("/K")))
                self.assertEqual(len(number_labels), 1)
                self.assertTrue(has_marked_content(number_labels[0].get("/K")))


if __name__ == "__main__":
    unittest.main()
