"""Checks of the website builder. Run with: python -m unittest discover -s site"""
import hashlib
import json
import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import build  # noqa: E402

KAB = '''-- Title: Israel rearranged
-- Passage: Genesis 32:23-33
-- The letters of ישראל spell "a head to me".

theorem israel_rearranged : permutation(ישראל, "לי ראש")
by witness([5, 1, 3, 4, 2], decide)
'''
MD = '''# The theorem: Israel rearranged

The letters of ישראל (Israel) rearrange into לי ראש.

*Why it was proposed.* Rashi reads the name as **rank**.

*Known or new.* A known teaching: Rashi on Genesis 32:29.

## Formal statement and proof

```
theorem : permutation(ישראל, "לי ראש")
```

## Exegesis

Jacob wrestles. <script>alert(1)</script> See [the verse](https://example.org/a?b=1&c=2) and [this](javascript:alert(1)).

### A closer look

- one
- two
  - nested
'''


def library(folder: pathlib.Path, with_exegesis: bool = True) -> dict:
    (folder / "theorems").mkdir()
    kab = folder / "theorems" / "0001-israel-rearranged.kab"
    kab.write_text(KAB, encoding="utf-8")
    second = folder / "theorems" / "0005-second.kab"
    second.write_text('-- Title: Second\n-- Passage: Exodus 3:14\n-- A second claim.\n\ntheorem second : hechrachi(חסד) = 72\nby decide\n',
                      encoding="utf-8")
    (folder / "theorems" / "0009-not-listed.kab").write_text("theorem stray : 1 = 2\nby decide\n", encoding="utf-8")
    first = {"number": 1, "id": "0001", "file": "theorems/0001-israel-rearranged.kab",
             "sha256": hashlib.sha256(kab.read_bytes()).hexdigest(), "title": "Israel rearranged",
             "passage": "Genesis 32:23-33", "exegesis": None, "imports": [],
             "theorems": [{"name": "israel_rearranged", "statement": 'permutation(ישראל, "לי ראש")',
                           "proof": "witness([5, 1, 3, 4, 2], decide)", "proved": True, "rests_on": [], "cites": []}]}
    if with_exegesis:
        md = folder / "theorems" / "0001-israel-rearranged.md"
        md.write_text(MD, encoding="utf-8")
        first["exegesis"] = {"file": "theorems/0001-israel-rearranged.md",
                             "sha256": hashlib.sha256(md.read_bytes()).hexdigest(), "checked": False}
    manifest = {"library": "masorah", "commit": "0123456789abcdef", "generated": "2026-12-10T21:06:49Z",
                "checked_by": {"remez": "0.6.0", "kernel": "3"},
                "contents": [
                    {"number": 5, "id": "0005", "file": "theorems/0005-second.kab",
                     "sha256": hashlib.sha256(second.read_bytes()).hexdigest(), "title": "Second",
                     "passage": "Exodus 3:14", "exegesis": None, "imports": ["0001-israel-rearranged"],
                     "theorems": [{"name": "second", "statement": 'hechrachi(חסד) = 72 and occurs(חסד, torah("Exodus 34:6"))',
                                   "proof": "decide", "proved": True, "cites": ["israel_rearranged.israel_rearranged"],
                                   "rests_on": [{"kind": "text", "name": "Exodus", "stated": None,
                                                 "value": "UXLC 2.6, build 27.7, sha256 e527"}]}]},
                    first]}
    (folder / "MANIFEST.json").write_text(json.dumps(manifest, ensure_ascii=False), encoding="utf-8")
    (folder / "MANIFEST.json.sig").write_text("signature", encoding="utf-8")
    (folder / "SIGNERS").write_text("masorah ssh-ed25519 AAAA", encoding="utf-8")
    return manifest


class Markdown(unittest.TestCase):
    def test_everything_an_author_writes_is_escaped(self):
        said = build.inline('<script>alert(1)</script> & <b onclick="x">bold</b>')
        self.assertNotIn("<script>", said)
        self.assertNotIn("<b ", said)
        self.assertIn("&lt;script&gt;", said)

    def test_links_keep_only_ordinary_addresses(self):
        self.assertEqual(build.inline("[a](https://example.org/x?y=1&z=2)"),
                         '<a href="https://example.org/x?y=1&amp;z=2">a</a>')
        self.assertEqual(build.inline("[a](other.html#S1)"), '<a href="other.html#S1">a</a>')
        for unsafe in ("javascript:void", "JaVaScRiPt:void", "data:text/html,x", "vbscript:x", " javascript:void"):
            said = build.inline(f"[a]({unsafe.strip()})")
            self.assertEqual(said, "a")
        self.assertNotIn("<a", build.inline("[a](javascript:alert(1))"))
        # a quotation mark in an address cannot end the attribute and start another
        self.assertNotIn('" onmouseover', build.inline('[a](https://x.org/"onmouseover="alert`1`)'))
        self.assertNotIn('onmouseover="', build.inline('[a](https://x.org/"onmouseover="alert`1`)'))

    def test_bold_italic_and_code(self):
        self.assertEqual(build.inline("**b** and *i* and `x * y * z`"),
                         '<strong>b</strong> and <em>i</em> and <code dir="ltr">x * y * z</code>')
        self.assertEqual(build.inline("2 * 3 * 4 and snake_case_name"), "2 * 3 * 4 and snake_case_name")
        self.assertEqual(build.plain("*Why.* **Bold** `code` [link](x.html)"), "Why. Bold code link")

    def test_hebrew_is_set_apart_so_formulas_keep_their_order(self):
        self.assertEqual(build.escape("permutation(תמים, מתים)"),
                         'permutation(<bdi lang="he">תמים</bdi>, <bdi lang="he">מתים</bdi>)')
        self.assertEqual(build.escape('"לי ראש": 5th'), '&quot;<bdi lang="he">לי ראש</bdi>&quot;: 5th')
        self.assertEqual(build.isolate('<a href="ישראל.html">x</a>'), '<a href="ישראל.html">x</a>')  # not inside a tag

    def test_blocks(self):
        found = build.blocks("# T\n\npara one\nstill one\n\n```\ncode *here*\n```\n\n- a\n- b\n  - c\n\n1. x\n2. y\n\n"
                             "> quoted\n\n| h1 | h2 |\n|---|---|\n| a | b |\n\n---\n")
        self.assertEqual([block[0] for block in found], ["heading", "para", "code", "list", "list", "quote", "table", "rule"])
        self.assertEqual(found[1][1], "para one still one")
        self.assertEqual(found[2][1], "code *here*")
        self.assertEqual((found[3][1], len(found[3][2])), (False, 2))
        self.assertEqual(found[3][2][1][1][0], "list")  # the nested list is inside the second item
        self.assertTrue(found[4][1])
        html = build.render(found)
        self.assertIn("<pre dir=\"ltr\"><code>code *here*</code></pre>", html)
        self.assertIn("<ul><li>a</li><li><p>b</p>\n<ul><li>c</li></ul></li></ul>", html)
        self.assertIn("<th>h1</th>", html)

    def test_a_hebrew_paragraph_reads_right_to_left(self):
        self.assertIn('<p dir="rtl" lang="he">', build.render([("para", "יברכך יהוה וישמרך")]))
        self.assertIn("<p>", build.render([("para", "The word ישראל means Israel")]))


class Pages(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self.folder.name) / "library"
        self.root.mkdir()
        self.out = pathlib.Path(self.folder.name) / "out"
        # Neither git nor GitHub is asked anything in these checks. Entry 1 first appeared in commit "aaa1111",
        # which "ada" submitted; entry 5 in commit "bbb5555", whose submitter is not known
        self.asked = []
        self.real = build.contributor, build.added
        build.added = lambda root, file: ("2026-12-10T21:00:00Z", "aaa1111" if "0001-" in file else "bbb5555")
        build.contributor = lambda repository, commit: self.asked.append((repository, commit)) or {"aaa1111": "ada"}.get(commit)

    def tearDown(self):
        build.contributor, build.added = self.real
        self.folder.cleanup()

    def test_the_site_is_built_from_the_manifest_alone(self):
        library(self.root)
        written = build.build(self.root, self.out, repository="someone/library")
        self.assertEqual(sorted(written), ["0001-israel-rearranged.html", "0005-second.html", "index.html"])
        for name in ("style.css", ".nojekyll", "theorems/0001-israel-rearranged.kab",
                     "theorems/0001-israel-rearranged.md", "theorems/0005-second.kab"):
            self.assertTrue((self.out / name).is_file(), name)
        for name in ("MANIFEST.json", "MANIFEST.json.sig", "SIGNERS"):  # read to build the site, not part of it
            self.assertFalse((self.out / name).exists(), name)
        self.assertFalse((self.out / "theorems/0009-not-listed.kab").exists())  # not in the manifest, not published
        # a link to any page previews with the library's card, at the address the site is served from
        self.assertTrue((self.out / "social-card.png").is_file())
        for icon in ("favicon.ico", "favicon.png", "apple-touch-icon.png"):
            self.assertTrue((self.out / icon).is_file(), icon)
        self.assertIn('<link rel="icon" href="favicon.ico"', (self.out / "0001-israel-rearranged.html").read_text(encoding="utf-8"))
        for name in ("index.html", "0001-israel-rearranged.html"):
            page = (self.out / name).read_text(encoding="utf-8")
            self.assertIn('<meta property="og:image" content="https://someone.github.io/library/social-card.png">', page)
            self.assertIn('<meta name="twitter:card" content="summary_large_image">', page)
            self.assertIn('<meta property="og:title" content="', page)
        build.build(self.root, self.out, repository="someone/library", address="https://example.org")
        self.assertIn('content="https://example.org/social-card.png"', (self.out / "index.html").read_text(encoding="utf-8"))
        build.build(self.root, self.out, repository="")
        self.assertNotIn("og:image", (self.out / "index.html").read_text(encoding="utf-8"))
        build.build(self.root, self.out, repository="someone/library")
        self.assertNotIn("stray", (self.out / "index.html").read_text(encoding="utf-8"))

    def test_an_entry_page_is_laid_out_as_a_paper(self):
        library(self.root)
        build.build(self.root, self.out, repository="someone/library")
        page = (self.out / "0001-israel-rearranged.html").read_text(encoding="utf-8")
        self.assertIn("<h1>Israel rearranged</h1>", page)  # "The theorem:" is the label, not the title
        self.assertRegex(page, r'<p class="meta">masorah:0001 <span>\[Genesis 32:23-33\]</span>[^<]*</p>')
        self.assertNotIn("signed by the library", page)
        self.assertIn('<p><strong>Theorem.</strong> The letters of <bdi lang="he">ישראל</bdi> (Israel)', page)
        self.assertIn("<p><em>Why it was proposed.</em> Rashi reads the name as <strong>rank</strong>.</p>", page)
        self.assertIn('<section id="S1">\n<h2><span class="tag">1</span>Formal statement and proof</h2>', page)
        self.assertIn('<h2><span class="tag">2</span>Exegesis</h2>', page)
        self.assertIn('<h3 id="S2.1"><span class="tag">2.1</span>A closer look</h3>', page)
        self.assertIn('<h2><span class="tag">3</span>In the library</h2>', page)
        for anchor, text in (("S1", "Formal statement and proof"), ("S2", "Exegesis"), ("S2.1", "A closer look"),
                             ("library", "In the library")):
            self.assertRegex(page, f'<a href="#{anchor}"><span class="tag">[\\d.]+</span>{text}</a>')
        self.assertNotIn("<script>alert", page)
        self.assertNotIn("javascript:", page)
        self.assertIn('<a href="https://example.org/a?b=1&amp;c=2">the verse</a>', page)
        # the library's own section: the theorem's name, the check, how to cite it, and the files
        section = page[page.index('<section id="library"'):page.index("</article>")]
        self.assertEqual(section.count("<dt>"), 5)  # those four, and who submitted it (there is no Record here)
        for expected in ('<dt>Theorem</dt><dd><code dir="ltr">israel_rearranged</code></dd>',
                         "<dt>Checked</dt><dd>Proved by the kernel of remez (kernel 3, remez 0.6.0) on 10 Dec 2026.</dd>",
                         '<dt>To cite it</dt><dd><code dir="ltr">import "masorah/0001-israel-rearranged"</code></dd>',
                         '<dt>Files</dt><dd><a href="theorems/0001-israel-rearranged.kab">0001-israel-rearranged.kab</a><br>'
                         '<a href="theorems/0001-israel-rearranged.md">0001-israel-rearranged.md</a></dd>'):
            self.assertIn(expected, section)
        # the bar carries the name alone, and the page ends with the way to the next entry
        self.assertNotIn("<nav>", page[page.index('<header class="bar">'):page.index("</header>")])
        self.assertNotIn("<footer", page)
        self.assertNotIn("MANIFEST", page)
        self.assertIn('rel="next" href="0005-second.html"', page)
        self.assertNotIn('rel="prev"', page)

    def test_whoever_submitted_an_entry_is_named_in_its_record(self):
        manifest = library(self.root)
        md = self.root / "theorems" / "0001-israel-rearranged.md"
        md.write_text(MD + "\n## Record\n\n- Passage: Genesis 32\n- Run: today\n", encoding="utf-8")
        manifest["contents"][1]["exegesis"]["sha256"] = hashlib.sha256(md.read_bytes()).hexdigest()
        (self.root / "MANIFEST.json").write_text(json.dumps(manifest, ensure_ascii=False), encoding="utf-8")
        build.build(self.root, self.out, repository="someone/library")
        self.assertEqual(sorted(self.asked), [("someone/library", "aaa1111"), ("someone/library", "bbb5555")])
        page = (self.out / "0001-israel-rearranged.html").read_text(encoding="utf-8")
        record = page[page.index("Record</h2>"):page.index('<section id="library"')]
        self.assertIn('<li>Run: today</li><li>Checked in by: <a href="https://github.com/ada">ada</a></li></ul>', record)
        self.assertNotIn("Checked in by", page[page.index('<section id="library"'):])  # said once
        # and beside the passage, under the title
        self.assertIn('<p class="passage">Genesis 32:23-33 · <a href="https://github.com/ada">ada</a></p>', page)
        self.assertIn('<p class="passage">Exodus 3:14</p>', (self.out / "0005-second.html").read_text(encoding="utf-8"))
        # an entry whose submitter cannot be told says nothing about it
        self.assertNotIn("Checked in by", (self.out / "0005-second.html").read_text(encoding="utf-8"))
        # the front page links the checker and the library's own repository
        front = (self.out / "index.html").read_text(encoding="utf-8")
        self.assertIn('Install <a href="https://github.com/timhwang/remez">remez</a>, download the '
                      '<a href="https://github.com/someone/library">signed library</a>, verify it', front)
        self.assertIn('<pre dir="ltr"><code>pip install remez\nremez library sync\n', front)
        self.assertNotIn("the signature says", front)

    def test_with_no_record_the_attribution_goes_in_the_librarys_section(self):
        library(self.root)
        build.build(self.root, self.out, repository="someone/library")
        page = (self.out / "0001-israel-rearranged.html").read_text(encoding="utf-8")
        section = page[page.index('<section id="library"'):page.index("</article>")]
        self.assertIn('<dt>Checked in by</dt><dd><a href="https://github.com/ada">ada</a></dd>', section)
        self.assertEqual(page.count("Checked in by"), 1)

    def test_the_repository_is_read_from_the_folder_when_not_given(self):
        saved = build.os.environ.pop("GITHUB_REPOSITORY", None)
        try:
            for written, means in [("https://github.com/someone/library.git", "someone/library"),
                                   ("git@github.com:someone/library.git", "someone/library"),
                                   ("someone/library", "someone/library"),
                                   ("https://example.org/elsewhere.git", "")]:
                build.os.environ["GITHUB_REPOSITORY"] = written
                self.assertEqual(build.repository_of(self.root), means, written)
            del build.os.environ["GITHUB_REPOSITORY"]
            self.assertEqual(build.repository_of(self.root), "")  # a folder with no git remote
        finally:
            build.os.environ.pop("GITHUB_REPOSITORY", None)
            if saved is not None:
                build.os.environ["GITHUB_REPOSITORY"] = saved
        contributor, added = self.real
        self.assertIsNone(contributor("", "aaa1111"))  # with no repository, nobody is asked
        self.assertIsNone(contributor("someone/library", None))  # nor when the commit is not known
        self.assertIsNone(contributor("someone/library", "main; rm -rf"))  # nor for anything that is not a commit
        self.assertEqual(added(self.root, "theorems/0001-israel-rearranged.kab"), (None, None))  # not a git folder

    def test_an_entry_is_traced_to_the_commit_that_first_added_it_even_after_renaming(self):
        import subprocess
        contributor, added = self.real

        def git(*arguments):
            subprocess.run(["git", "-C", str(self.root), "-c", "user.name=t", "-c", "user.email=t@example.org",
                            *arguments], check=True, capture_output=True)
        library(self.root)
        git("init", "-q", "-b", "main")
        git("add", "theorems/0005-second.kab")
        git("commit", "-q", "-m", "add the entry")
        first = subprocess.run(["git", "-C", str(self.root), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
        git("mv", "theorems/0005-second.kab", "theorems/0002-second.kab")
        git("commit", "-q", "-m", "renumber")
        stamp, commit = added(self.root, "theorems/0002-second.kab")
        self.assertEqual(commit, first)
        self.assertRegex(stamp, r"^\d{4}-\d\d-\d\dT")

    def test_an_entry_with_no_exegesis_still_has_a_page(self):
        library(self.root)
        build.build(self.root, self.out, repository="someone/library")
        page = (self.out / "0005-second.html").read_text(encoding="utf-8")
        self.assertIn("<h1>Second</h1>", page)
        self.assertIn("<p><strong>Theorem.</strong> A second claim.</p>", page)
        self.assertIn('<dt>Files</dt><dd><a href="theorems/0005-second.kab">0005-second.kab</a></dd>', page)
        self.assertNotIn(".md", page)
        self.assertIn('rel="prev" href="0001-israel-rearranged.html"', page)

    def test_the_index_lists_every_entry_with_what_is_known_of_it(self):
        library(self.root)
        build.build(self.root, self.out, repository="someone/library")
        page = (self.out / "index.html").read_text(encoding="utf-8")
        self.assertLess(page.index('data-number="5"'), page.index('data-number="1"'))  # newest first
        self.assertLess(page.index('<option value="newest">'), page.index('<option value="number">'))
        self.assertIn('<header class="masthead">\n<h1>A shared library of proved theorems about the letters of the Torah</h1>\n'
                      '<p class="meta">2 theorems · verified with remez 0.6.0</p>\n</header>', page)
        self.assertLess(page.index("</header>\n<main"), page.index('<div class="tools">'))
        # the one thing the foot of the page says: who may add to the library
        foot = page[page.index("<footer"):page.index("</footer>")]
        self.assertIn("Theorems are added only by its collaborators", foot)
        self.assertIn('<a href="https://github.com/someone/library">the repository</a>.', foot)
        self.assertNotIn("no one else", foot)
        self.assertIn('To become a collaborator, send a direct message to <a href="https://x.com/timhwang">@timhwang</a> '
                      'on Twitter.', foot)
        self.assertNotIn("MANIFEST", page)
        self.assertNotIn("<nav>", page)
        self.assertIn('data-order="00.0032.0023"', page)
        self.assertIn('data-order="01.0003.0014"', page)
        for expected in ('<span class="tag op">permutation</span>', '<span class="tag op">hechrachi</span>',
                         '<span class="tag op">occurs</span>', '<span class="tag">a known teaching</span>',
                         '<span class="tag">rests on the letters alone</span>', '<span class="tag">rests on Exodus</span>',
                         '<span class="tag">with exegesis</span>', '<span class="tag">theorem only</span>',
                         '<a href="0001-israel-rearranged.html">Israel rearranged</a>', "Genesis 32:23-33"):
            self.assertIn(expected, page)
        self.assertNotIn('<span class="tag op">torah</span>', page)

    def test_a_file_that_differs_from_the_manifest_stops_the_build(self):
        library(self.root)
        (self.root / "theorems" / "0001-israel-rearranged.md").write_text(MD + "\nAn addition.\n", encoding="utf-8")
        with self.assertRaisesRegex(build.BuildError, "0001-israel-rearranged.md is not the file the manifest lists"):
            build.build(self.root, self.out, repository="someone/library")
        library_again = pathlib.Path(self.folder.name) / "again"
        library_again.mkdir()
        library(library_again)
        (library_again / "theorems" / "0005-second.kab").write_text("theorem second : 1 = 1\nby decide\n", encoding="utf-8")
        with self.assertRaisesRegex(build.BuildError, "0005-second.kab is not the file the manifest lists"):
            build.build(library_again, self.out, repository="")
        (library_again / "MANIFEST.json").unlink()
        self.assertEqual(build.main([str(library_again), "--out", str(self.out)]), 1)

    def test_known_or_new_is_read_however_drash_has_worded_it(self):
        for line, means in [("*Known or new.* New: the model knows of no earlier source for it.", "new"),
                            ("*Known or new.* No earlier source known for this specific proposition.", "new"),
                            ("*Known or new.* A known teaching: Rashi on Genesis 1:1.", "known"),
                            ("*Known or new.* A known teaching, confirmed in [Rashi](https://x), which has the words: “…”", "known"),
                            ("*Known or new.* Said to be a known teaching, but not confirmed. The model names Rashi.", "unconfirmed"),
                            ("*Known or new.* Something else entirely.", ""), ("No such line.", "")]:
            self.assertEqual(build._standing({"paper": {"opening": [("para", line)]}}), means, line)
        self.assertEqual(build._standing({"paper": None}), "")

    def test_sorting_and_tags(self):
        self.assertLess(build.order("Genesis 32:23-33"), build.order("Exodus 3"))
        self.assertLess(build.order("Genesis 2:4"), build.order("Genesis 17:1-8"))
        self.assertLess(build.order("Deuteronomy 34"), build.order("the whole Torah"))
        self.assertEqual(build.order(None), build.order(""))
        self.assertEqual(build.operations(['mishkal(אברהם, ?x) and occurs(?x, torah("Numbers"))',
                                           'hechrachi(word(torah("Genesis 1:1"), 3)) = ?n and ?f(ענג) = 5']),
                         ["mishkal", "occurs", "hechrachi"])


if __name__ == "__main__":
    unittest.main()
