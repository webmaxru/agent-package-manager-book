from __future__ import annotations

import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "site"))

import generate
import generate_pdf


class FrontendLayoutTests(unittest.TestCase):
    def test_table_wrapper_preserves_native_table_and_caption_markup(self):
        table = (
            '<table id="stable-table"><caption>A &amp; B</caption>'
            '<thead><tr><th scope="col">Key</th></tr></thead>'
            '<tbody><tr><td><code>long.path</code></td></tr></tbody></table>'
        )
        self.assertEqual(
            generate.present_fragment(table),
            '<div class="table-scroll" role="region" aria-label="Scrollable table" tabindex="0">'
            + table + "</div>",
        )

    def test_pre_is_keyboard_focusable_without_changing_code(self):
        source = '<pre class="sample"><code>&lt;table&gt;\n  preserve spaces</code></pre>'
        self.assertEqual(generate.present_fragment(source),
                         source.replace("<pre ", '<pre tabindex="0" ', 1))

    def test_existing_pre_tabindex_and_non_pre_tags_are_untouched(self):
        source = '<pre class="sample" tabindex="-1"><code>text</code></pre><prefix>text</prefix>'
        self.assertEqual(generate.present_fragment(source), source)

    def test_each_accepted_fragment_is_recoverable_without_prose_changes(self):
        chapters = generate.load_chapters()
        for chapter in chapters:
            for slot, source in generate.load_fragment(chapter["slug"]).items():
                with self.subTest(chapter=chapter["slug"], slot=slot):
                    presented = generate.present_fragment(source)
                    self.assertEqual(presented.count('class="table-scroll"'),
                                     len(re.findall(r"<table\b", source)))
                    self.assertEqual(presented.count('<pre tabindex="0"'),
                                     len(re.findall(r"<pre(?=[\s>])", source)))
                    recovered = re.sub(
                        r'<div class="table-scroll"[^>]*>(<table\b[\s\S]*?</table>)</div>',
                        lambda match: match[1], presented,
                    ).replace('<pre tabindex="0"', "<pre")
                    self.assertEqual(recovered, source)

    def test_web_presentation_is_not_injected_into_print(self):
        for chapter in generate.load_chapters():
            with self.subTest(chapter=chapter["slug"]):
                printed = generate_pdf._chapter_sections_html(chapter)
                self.assertNotIn('class="table-scroll"', printed)
                self.assertNotIn('<pre tabindex="0"', printed)
                for source in generate.load_fragment(chapter["slug"]).values():
                    self.assertIn(source, printed)

    def test_book_metadata_omits_false_pdf_page_count(self):
        chapters = generate.load_chapters()
        script = generate.index_jsonld(chapters)
        graph = json.loads(re.search(r"<script[^>]*>([\s\S]*?)</script>", script)[1])["@graph"]
        book = next(node for node in graph if node["@type"] == "Book")
        self.assertNotIn("numberOfPages", book)
        self.assertEqual(len(book["hasPart"]), len(chapters))
        self.assertEqual(book["version"], generate.CONTENT_VERSION)
        self.assertEqual(book["dateModified"], generate.CONTENT_DATE)
        self.assertEqual(book["isbn"], ["978-82-94368-05-1", "978-82-94368-04-4"])
        self.assertEqual([w["isbn"] for w in book["workExample"]], book["isbn"])
        self.assertIn(generate.ISBN_LINE, generate.render_index(chapters))
        self.assertIn(generate.ISBN_LINE, generate.render_chapter(chapters, 0))

    def test_web_and_print_use_the_production_domain(self):
        chapters = generate.load_chapters()
        origin = "https://apm.salnikov.no/"
        self.assertIn(f'<link rel="canonical" href="{origin}">', generate.render_index(chapters))
        self.assertIn(f"<loc>{origin}orchestration.html</loc>", generate.render_sitemap(chapters))
        orchestration = (ROOT / "site" / "orchestration.html").read_text(encoding="utf-8")
        self.assertIn(f'<link rel="canonical" href="{origin}orchestration.html">', orchestration)
        self.assertIn("apm.salnikov.no", generate_pdf._footer_template())

    def test_free_downloads_are_direct_and_verified(self):
        import hashlib

        chapters = generate.load_chapters()
        index = generate.render_index(chapters)
        # Visible homepage hero links, exact labels and targets.
        self.assertIn(
            f'href="{generate.DOWNLOAD_PDF_PATH}" download>Download free PDF (edition 1.3)</a>',
            index,
        )
        self.assertIn(
            f'href="{generate.DOWNLOAD_EPUB_PATH}" download>Download free EPUB</a>',
            index,
        )
        # Chapter footer links resolve relative to chapters/.
        chapter = generate.render_chapter(chapters, 0)
        self.assertIn(f'href="../{generate.DOWNLOAD_PDF_PATH}"', chapter)
        self.assertIn(f'href="../{generate.DOWNLOAD_EPUB_PATH}"', chapter)
        # llms.txt advertises the absolute download URLs; sitemap does not.
        llms = generate.render_llms(chapters)
        self.assertIn(f"https://apm.salnikov.no/{generate.DOWNLOAD_PDF_PATH}", llms)
        self.assertIn(f"https://apm.salnikov.no/{generate.DOWNLOAD_EPUB_PATH}", llms)
        sitemap = generate.render_sitemap(chapters)
        self.assertNotIn("downloads/", sitemap)
        for page in (index, chapter, llms):
            self.assertNotIn("apm-book.pdf", page)
        # Committed base64 payloads decode to the pinned edition 1.3 files.
        written = generate.write_downloads()
        self.assertEqual(
            written,
            [generate.DOWNLOAD_PDF_FILENAME, generate.DOWNLOAD_EPUB_FILENAME],
        )
        for filename, expected in generate.DOWNLOAD_SHA256.items():
            payload = (generate.DOWNLOADS_DIR / filename).read_bytes()
            self.assertEqual(hashlib.sha256(payload).hexdigest(), expected)
        pdf = (generate.DOWNLOADS_DIR / generate.DOWNLOAD_PDF_FILENAME).read_bytes()
        epub = (generate.DOWNLOADS_DIR / generate.DOWNLOAD_EPUB_FILENAME).read_bytes()
        self.assertTrue(pdf.startswith(b"%PDF-"))
        self.assertTrue(epub.startswith(bytes([0x50, 0x4B, 0x03, 0x04])))


if __name__ == "__main__":
    unittest.main()
