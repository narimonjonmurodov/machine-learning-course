import json
import subprocess
import sys
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links = []
        self.headings = 0
        self.heading_levels = []
        self.legends = []
        self._legend = None
        self._stack = []
        self.invalid_nested_list = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "h1":
            self.headings += 1
        if tag in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            self.heading_levels.append(int(tag[1]))
        for key in ("href", "src"):
            if attrs.get(key):
                self.links.append(attrs[key])
        if tag == "legend":
            self._legend = []
        if tag in {"ul", "ol"} and any(item in {"ul", "ol"} for item in self._stack):
            self.invalid_nested_list |= not self._stack or self._stack[-1] != "li"
        if tag not in {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}:
            self._stack.append(tag)

    def handle_endtag(self, tag):
        if tag == "legend" and self._legend is not None:
            self.legends.append("".join(self._legend).strip())
            self._legend = None
        if tag in self._stack:
            self._stack = self._stack[: len(self._stack) - 1 - self._stack[::-1].index(tag)]

    def handle_data(self, data):
        if self._legend is not None:
            self._legend.append(data)


class BuildSiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        subprocess.run(
            [sys.executable, "scripts/build_site.py"],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        )

    def test_every_quiz_stem_is_parsed_and_rendered(self):
        topics = json.loads((ROOT / "topic-data.json").read_text(encoding="utf-8"))
        self.assertEqual(len(topics), 34)
        self.assertEqual(sum(len(topic["quiz"]) for topic in topics), 67)
        for topic in topics:
            parser = PageParser()
            page = ROOT / "topics" / f'{topic["stem"]}.htm'
            parser.feed(page.read_text(encoding="utf-8"))
            stems = [question["question"] for question in topic["quiz"]]
            self.assertTrue(all(stem for stem in stems), topic["stem"])
            self.assertEqual(len(parser.legends), len(stems), topic["stem"])
            for stem, legend in zip(stems, parser.legends):
                visible_stem = stem.replace("**", "").replace("`", "")
                self.assertIn(visible_stem, legend, topic["stem"])
            self.assertNotIn("&amp;amp;", page.read_text(encoding="utf-8"), topic["stem"])

    def test_generated_pages_have_one_title_and_balanced_nested_lists(self):
        for page in [ROOT / "index.htm", *sorted((ROOT / "topics").glob("*.htm"))]:
            parser = PageParser()
            content = page.read_text(encoding="utf-8")
            parser.feed(content)
            self.assertEqual(parser.headings, 1, page.name)
            self.assertFalse(parser.invalid_nested_list, page.name)
            self.assertNotIn("&amp;amp;", content, page.name)

    def test_home_heading_order_and_accessible_control_styles(self):
        parser = PageParser()
        parser.feed((ROOT / "index.htm").read_text(encoding="utf-8"))
        self.assertEqual(parser.heading_levels[0], 1)
        self.assertTrue(all(current <= previous + 1 for previous, current in zip(parser.heading_levels, parser.heading_levels[1:])))

        styles = (ROOT / "styles.css").read_text(encoding="utf-8")
        self.assertIn(".quiz-options input:focus-visible+span", styles)
        self.assertIn(".theme-toggle,.nav-toggle{width:44px;height:44px}", styles)
        self.assertIn(".progress-toggle{width:44px;height:44px}", styles)

        home = (ROOT / "index.htm").read_text(encoding="utf-8")
        self.assertIn('id="progress-count" aria-live="polite" aria-atomic="true"', home)
        self.assertIn("<h2>A guided route</h2>", home)
        lesson = (ROOT / "topics/09-covariance-correlation.htm").read_text(encoding="utf-8")
        self.assertIn('<p class="quiz-result" role="status" aria-live="polite" aria-atomic="true">', lesson)

    def test_internal_links_resolve_and_pages_are_subpath_safe(self):
        pages = [ROOT / "index.htm", ROOT / "index.html", *sorted((ROOT / "topics").glob("*.htm"))]
        github_source_links = []
        for page in pages:
            parser = PageParser()
            parser.feed(page.read_text(encoding="utf-8"))
            for link in parser.links:
                parsed = urlsplit(link)
                if link.startswith("https://github.com/narimonjonmurodov/machine-learning-course/"):
                    github_source_links.append(link)
                if parsed.scheme or parsed.netloc or not parsed.path:
                    continue
                self.assertFalse(parsed.path.startswith("/"), (page.name, link))
                target = (page.parent / unquote(parsed.path)).resolve()
                self.assertTrue(target.is_relative_to(ROOT), (page.name, link))
                self.assertTrue(target.exists(), (page.name, link))
        self.assertTrue(github_source_links)
        self.assertTrue(
            all("/blob/main/" in link or "/tree/main/" in link for link in github_source_links)
        )
        self.assertIn("choose the `main` branch and `/(root)`", (ROOT / "README.md").read_text(encoding="utf-8"))

    def test_chapters_link_bundled_labs_and_report_withheld_material(self):
        covariance = (ROOT / "topics/09-covariance-correlation.htm").read_text(encoding="utf-8")
        self.assertIn("../MLCourse/CovarianceCorrelation.ipynb", covariance)
        self.assertIn("View on GitHub", covariance)
        excluded = (ROOT / "topics/11-bayes-theorem.htm").read_text(encoding="utf-8")
        self.assertIn("intentionally withheld", excluded)
        self.assertNotIn("MLCourse/emails", excluded)
        data_json = (ROOT / "topic-data.json").read_text(encoding="utf-8")
        self.assertNotIn("/workspaces/", data_json)

    def test_genai_corpus_and_dependent_notebooks_are_withheld(self):
        topics = json.loads((ROOT / "topic-data.json").read_text(encoding="utf-8"))
        resource_paths = {resource["path"] for topic in topics for resource in topic["resources"]}
        withheld_notebooks = {
            "MLCourse/GenAI/Data_Advanced_RAG.ipynb",
            "MLCourse/GenAI/Data_RAG.ipynb",
            "MLCourse/GenAI/Data_RAG_Metrics.ipynb",
            "MLCourse/GenAI/Data_Agent.ipynb",
            "MLCourse/GenAI/Data_Agent_SDK.ipynb",
        }
        self.assertTrue(withheld_notebooks.isdisjoint(resource_paths))
        for path in (
            "MLCourse/GenAI/data_lines.txt",
            "MLCourse/GenAI/extract-script.py",
            "MLCourse/GenAI/extract-script-new.py",
        ):
            self.assertFalse((ROOT / path).exists(), path)

        for name in (
            "Data_Advanced_RAG.ipynb",
            "Data_RAG.ipynb",
            "Data_RAG_Metrics.ipynb",
            "Data_Agent.ipynb",
        ):
            notebook = json.loads((ROOT / "MLCourse/GenAI" / name).read_text(encoding="utf-8"))
            self.assertTrue(
                all(not cell.get("outputs") for cell in notebook["cells"] if cell["cell_type"] == "code"),
                name,
            )

        rag_page = (ROOT / "topics/32-rag.htm").read_text(encoding="utf-8")
        self.assertIn("The dialogue corpus is intentionally withheld", rag_page)

    def test_answer_details_are_rendered_as_markup(self):
        page = (ROOT / "topics/01-getting-set-up.htm").read_text(encoding="utf-8")
        self.assertIn("<details><summary>Click to reveal the answer</summary><div><strong>Answer: C</strong>", page)


if __name__ == "__main__":
    unittest.main()
