from dataclasses import FrozenInstanceError

import unittest

from parse_mw import (
    Bold, Document, Heading, InternalLink, Paragraph, RendererContext, Text,
)


class NestedBuildersAreDeterministicAndImmutableTests(unittest.TestCase):
    def test_nested_builders_are_deterministic_and_immutable(self) -> None:
        document = Document(Heading(2, "Example"), Paragraph("A ", Bold("bold"), " value."),
                            InternalLink("Target", "label"))
        assert document.to_mediawiki() == "== Example ==\n\nA '''bold''' value.\n\n[[Target|label]]"
        assert "<strong>bold</strong>" in document.to_html()
        assert document.to_html() == document.to_html()
        with self.assertRaises(FrozenInstanceError):
            document.children = ()


class TextAndInvalidRendererContextAreSafeTests(unittest.TestCase):
    def test_text_and_invalid_renderer_context_are_safe(self) -> None:
        document = Document(Paragraph("<script>x</script> '''safe'''"))
        assert "<script>" not in document.to_html()
        assert "&lt;script&gt;" in document.to_html()
        assert isinstance(Text("x"), Text)
        with self.assertRaises(ValueError):
            RendererContext(trust="other")
