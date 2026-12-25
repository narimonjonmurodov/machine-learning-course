#!/usr/bin/env python3
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOPICS = ROOT / "topics"
GITHUB_BRANCH = "main"
GITHUB_REPO = "https://github.com/narimonjonmurodov/machine-learning-course"
COURSE_PATH = re.compile(r"`((?:MLCourse|MLourse)/[^`\s]+)`")
EXCLUDED_PATHS = {
    "MLCourse/access_log.txt",
    "MLCourse/subset-small.tsv",
    "MLCourse/house-votes-84.names.txt",
    "MLCourse/mammographic_masses.names.txt",
    "MLCourse/GenAI/scripts_tng.zip",
    "MLCourse/GenAI/data_lines.txt",
    "MLCourse/GenAI/Data_Advanced_RAG.ipynb",
    "MLCourse/GenAI/Data_RAG.ipynb",
    "MLCourse/GenAI/Data_Agent.ipynb",
    "MLCourse/GenAI/Data_Agent_SDK.ipynb",
    "MLCourse/GenAI/Data_RAG_Metrics.ipynb",
}


def frontmatter(text):
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    data = {}
    if not match:
        return data, text
    for line in match.group(1).splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            data[key.strip()] = value.strip().strip('"')
    return data, text[match.end():]


def inline(text):
    text = html.escape(html.unescape(text))
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"&lt;(https?://[^&]+)&gt;", r'<a href="\1">\1</a>', text)
    return text


def markdown(text):
    lines = text.strip().splitlines()
    out = []
    i = 0
    lists = []
    in_code = False
    code_lang = ""
    code = []

    def close_list():
        current = lists.pop()
        if current["item_open"]:
            out.append("</li>")
        out.append(f'</{current["tag"]}>')

    def close_lists():
        while lists:
            close_list()

    while i < len(lines):
        line = lines[i]
        if line.startswith("```"):
            if not in_code:
                close_lists()
                in_code = True
                code_lang = line[3:].strip()
                code = []
            else:
                out.append(f'<pre><code class="language-{html.escape(code_lang)}">' + html.escape("\n".join(code)) + "</code></pre>")
                in_code = False
            i += 1
            continue
        if in_code:
            code.append(line)
            i += 1
            continue
        line = line.rstrip()
        if line.startswith("---"):
            close_lists()
            i += 1
            continue
        if not line.strip():
            close_lists()
            i += 1
            continue
        list_match = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", line)
        if list_match:
            indent = len(list_match.group(1).replace("\t", "    "))
            tag = "ol" if list_match.group(2)[0].isdigit() else "ul"
            while lists and indent < lists[-1]["indent"]:
                close_list()
            if lists and indent == lists[-1]["indent"]:
                current = lists[-1]
                if current["item_open"]:
                    out.append("</li>")
                    current["item_open"] = False
                if current["tag"] != tag:
                    out.append(f'</{current["tag"]}>')
                    lists.pop()
            if not lists or indent > lists[-1]["indent"]:
                out.append(f"<{tag}>")
                lists.append({"indent": indent, "tag": tag, "item_open": False})
            current = lists[-1]
            out.append(f"<li>{inline(list_match.group(3))}")
            current["item_open"] = True
            i += 1
            continue
        close_lists()
        match = re.match(r"^(#{1,6})\s+(.*)$", line)
        if match:
            level = len(match.group(1))
            out.append(f"<h{level} id=\"{slug(match.group(2))}\">{inline(match.group(2))}</h{level}>")
        elif line.startswith("<details>"):
            details = re.fullmatch(r"<details><summary>(.*?)</summary>(.*?)</details>", line)
            if details:
                summary, answer = details.groups()
                answer_match = re.match(r"<strong>Answer:\s*([A-D])</strong>(.*)", answer, re.S)
                if answer_match:
                    answer_html = f"<strong>Answer: {answer_match.group(1)}</strong>{inline(answer_match.group(2))}"
                else:
                    answer_html = inline(answer)
                out.append(f'<details><summary>{inline(summary)}</summary><div>{answer_html}</div></details>')
            else:
                out.append(f"<p>{inline(line)}</p>")
        elif line.startswith(">"):
            out.append(f'<blockquote>{inline(line.lstrip("> ").strip())}</blockquote>')
        else:
            out.append(f"<p>{inline(line)}</p>")
        i += 1
    close_lists()
    return "\n".join(out)


def slug(text):
    text = html.unescape(re.sub(r"<[^>]+>", "", text))
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", "-", text).strip("-")
    return text


def strip_emoji(text):
    text = re.sub(r"^[0-9]\ufe0f\u20e3(?:[0-9]\ufe0f\u20e3)*\s*", "", text)
    text = re.sub(r"[\U00010000-\U0010ffff]", "", text)
    return re.sub(r"[\ufe0f\u20e3]", "", text).strip()


def parse_quiz(text):
    lines = text.splitlines()
    start = None
    end = len(lines)
    for i, line in enumerate(lines):
        if line.startswith("## ") and "Quick Quiz" in line:
            start = i + 1
            break
    if start is None:
        return []
    for i in range(start, len(lines)):
        if lines[i].startswith("## ") or lines[i].strip() == "---":
            end = i
            break
    section = "\n".join(lines[start:end])
    blocks = re.split(r"(?=\*\*Q\d+:)", section)
    questions = []
    for block in blocks:
        heading = re.match(r"\*\*Q\d+:\*\*\s*(.+)", block)
        if not heading:
            continue
        question = heading.group(1).strip()
        options = re.findall(r"^([A-D])\)\s*(.+)$", block, re.M)
        detail = re.search(r"<details>.*?<strong>Answer:\s*([A-D])[^<]*", block, re.S)
        if not detail:
            detail = re.search(r"<strong>Answer:\s*([A-D])", block)
        if detail and len(options) >= 2:
            answer = detail.group(1)
            questions.append({
                "question": question,
                "options": [{"key": key, "text": text.strip()} for key, text in options],
                "answer": answer,
            })
    return questions


def normalized_body(text):
    text = text.replace("MLourse/", "MLCourse/")
    text = text.replace(
        "MLCourse/GenAI/sample_data/data_lines.txt",
        "MLCourse/GenAI/data_lines.txt",
    )
    text = re.sub(
        r"`MLCourse/emails/(?:ham|spam)/`",
        "`source corpus (intentionally withheld)`",
        text,
    )
    return text.replace("`MLCourse/subset-small.tsv`", "`salary dataset (intentionally withheld)`")


def is_intentionally_excluded(path):
    normalized = path.rstrip("/")
    return (
        normalized in EXCLUDED_PATHS
        or normalized.startswith("MLCourse/emails/")
    )


def course_resources(text):
    resources = []
    unavailable = []
    seen = set()
    for reference in COURSE_PATH.findall(text.replace("MLourse/", "MLCourse/")):
        path = reference.rstrip(".,;)")
        if path in {"MLCourse/GenAI/*.mp3"}:
            candidates = sorted((ROOT / "MLCourse" / "GenAI").glob("*.mp3"))
        else:
            path = path.replace("MLourse/", "MLCourse/", 1)
            if path == "MLCourse/GenAI/sample_data/data_lines.txt":
                path = "MLCourse/GenAI/data_lines.txt"
            if is_intentionally_excluded(path):
                if path == "MLCourse/GenAI/data_lines.txt" and "dialogue-corpus" not in seen:
                    unavailable.append({
                        "label": "The dialogue corpus is intentionally withheld from this public bundle."
                    })
                    seen.add("dialogue-corpus")
                elif "excluded" not in seen:
                    unavailable.append({
                        "label": "A source asset was intentionally withheld from this public bundle."
                    })
                    seen.add("excluded")
                continue
            candidate = ROOT / path
            candidates = [candidate] if candidate.exists() else []

        if candidates:
            for candidate in candidates:
                relative = candidate.relative_to(ROOT).as_posix()
                if relative in seen:
                    continue
                seen.add(relative)
                is_directory = candidate.is_dir()
                resources.append({
                    "path": relative,
                    "url": f"../{relative}" if not is_directory else "",
                    "github": f"{GITHUB_REPO}/{'tree' if is_directory else 'blob'}/{GITHUB_BRANCH}/{relative}",
                    "is_notebook": candidate.suffix == ".ipynb",
                    "is_directory": is_directory,
                })
        elif path not in seen:
            unavailable.append({"label": f"{path} is not included in the bundled course files."})
            seen.add(path)
    return resources, unavailable


def lab_resources_html(topic):
    resources = topic["resources"]
    unavailable = topic["unavailable_resources"]
    if not resources and not unavailable:
        return """
          <aside class="lab-notice">
            <strong>Practice materials</strong>
            <p>No matching bundled notebook, script, or data file was found for this chapter. Use the fieldnote and slide deck as reference.</p>
          </aside>"""

    resource_items = []
    for resource in resources:
        label = html.escape(resource["path"])
        if resource["is_directory"]:
            actions = f'<a href="{resource["github"]}" target="_blank" rel="noopener">Browse on GitHub</a>'
        elif resource["is_notebook"]:
            actions = (
                f'<a href="{resource["url"]}" download>Download notebook</a>'
                f'<a href="{resource["github"]}" target="_blank" rel="noopener">View on GitHub</a>'
            )
        else:
            actions = (
                f'<a href="{resource["url"]}" target="_blank" rel="noopener">Open file</a>'
                f'<a href="{resource["github"]}" target="_blank" rel="noopener">View on GitHub</a>'
            )
        resource_items.append(f"<li><code>{label}</code><span>{actions}</span></li>")

    unavailable_items = "".join(
        f'<li class="resource-unavailable">{html.escape(item["label"])}</li>'
        for item in unavailable
    )
    return f"""
          <section class="lab-resources" aria-labelledby="lab-resources-title">
            <h2 id="lab-resources-title">Practice materials</h2>
            <p>Bundled files are linked directly. Download a notebook and open it with Jupyter, or view it in GitHub; run it locally with the course dependencies installed.</p>
            <ul>{''.join(resource_items)}{unavailable_items}</ul>
          </section>"""


topic_files = sorted(TOPICS.glob("*.md"))
topics = []
for path in topic_files:
    source = path.read_text(encoding="utf-8")
    meta, body = frontmatter(source)
    title = strip_emoji(html.unescape(meta.get("title", path.stem)))
    description = html.unescape(meta.get("description", ""))
    resources, unavailable_resources = course_resources(source)
    topics.append({
        "number": int(path.stem[:2]),
        "stem": path.stem,
        "title": title,
        "description": description,
        "source": path.relative_to(ROOT).as_posix(),
        "quiz": parse_quiz(source),
        "body": normalized_body(body),
        "resources": resources,
        "unavailable_resources": unavailable_resources,
    })

assert len(topics) == 34, f"Expected 34 topic notes; found {len(topics)}"
assert all(question["question"] for topic in topics for question in topic["quiz"]), \
    "Every parsed quiz question must have a non-empty stem"
assert sum(len(topic["quiz"]) for topic in topics) == 67, \
    "Expected all 67 source quiz questions to be parsed"

ROOT.joinpath("scripts").mkdir(exist_ok=True)
ROOT.joinpath("topics").mkdir(exist_ok=True)
ROOT.joinpath("assets").mkdir(exist_ok=True)

head = '''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="light dark">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <link rel="icon" href="{base}assets/logo-mark.svg" type="image/svg+xml">
  <link rel="stylesheet" href="{base}styles.css">
</head>
'''

def page_shell(title, description, base, body_html, extra_scripts=""):
    nav = f'''<a class="brand" href="{base}index.htm" aria-label="Model Fieldnotes home">
      <img src="{base}assets/logo-mark.svg" alt="" width="40" height="40">
      <span><strong>Model</strong> Fieldnotes</span>
    </a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="primary-nav" aria-label="Open navigation">
      <span></span><span></span><span></span>
    </button>
    <nav id="primary-nav" class="primary-nav" aria-label="Primary navigation">
      <a href="{base}index.htm#roadmap">Roadmap</a>
      <a href="{base}index.htm#progress">Progress</a>
      <a href="{base}index.htm#about">About</a>
      <a href="{base}MLCourseSlides.pdf" target="_blank" rel="noopener">445-page PDF</a>
    </nav>
    <button class="theme-toggle" type="button" aria-label="Switch color theme" title="Switch color theme">
      <span class="theme-icon" aria-hidden="true"></span>
    </button>'''
    return head.format(title=html.escape(title), description=html.escape(description), base=base) + f'''<body data-base="{base}">
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header"><div class="header-inner">{nav}</div></header>
<main id="main">{body_html}</main>
<footer class="site-footer">
  <div><strong>Model Fieldnotes</strong><span>Machine learning, written for close reading.</span></div>
  <div><a href="{base}index.htm">Home</a><a href="{base}README.md">Repository guide</a></div>
</footer>
<script src="{base}app.js" defer></script>
{extra_scripts}
</body>
</html>
'''

feature_cards = [
    ("01", "A guided route", "Prerequisite-based chapters move from Python and statistics into classical ML, deep learning, generative AI, and responsible deployment."),
    ("34", "Field notes", "Every chapter is based on the supplied Markdown notes, with a source-to-PDF trail and practical browser checkpoints."),
    ("445", "Slides", "The original course deck remains intact and is available as a searchable PDF companion."),
]

cards_html = "".join(
    f'<article class="metric-card"><span class="metric-index">{number}</span><h2>{title}</h2><p>{text}</p></article>'
    for number, title, text in feature_cards
)

roadmap_html = ""
for topic in topics:
    prerequisite = "Start here" if topic["number"] == 1 else f"Complete topic {topic['number'] - 1}"
    roadmap_html += f'''
      <article class="topic-card" data-topic="{topic["number"]}">
        <div class="topic-card-top">
          <span class="topic-number">{topic["number"]:02d}</span>
          <button class="progress-toggle" type="button" data-progress-topic="{topic["number"]}" aria-pressed="false" aria-label="Mark topic {topic["number"]} complete">
            <span aria-hidden="true"></span>
          </button>
        </div>
        <p class="topic-kicker">{prerequisite}</p>
        <h3><a href="topics/{topic["stem"]}.htm">{html.escape(topic["title"])}</a></h3>
        <p>{html.escape(topic["description"])}</p>
        <a class="text-link" href="topics/{topic["stem"]}.htm" aria-label="Read topic {topic["number"]}: {html.escape(topic["title"])}">Read fieldnote <span aria-hidden="true">→</span></a>
      </article>'''

lab_file_count = sum(path.is_file() for path in (ROOT / "MLCourse").rglob("*"))
home_body = f'''
<section class="hero">
  <div class="hero-grid">
    <div class="hero-copy">
      <p class="eyebrow">An open field guide · 34 chapters</p>
      <h1>Learn the shape of a <em>model.</em></h1>
      <p class="hero-lede">A source-grounded path through statistics, machine learning, deep learning, and applied generative AI—built for deliberate, hands-on study.</p>
      <div class="hero-actions">
        <a class="button button-primary" href="#roadmap">Start the roadmap</a>
        <a class="button button-secondary" href="MLCourseSlides.pdf" target="_blank" rel="noopener">Open the PDF</a>
      </div>
    </div>
    <div class="specimen" aria-label="Course specimen">
      <div class="specimen-grid"></div>
      <div class="specimen-ring ring-one"></div>
      <div class="specimen-ring ring-two"></div>
      <div class="specimen-axis axis-x"></div>
      <div class="specimen-axis axis-y"></div>
      <div class="specimen-dot dot-one"></div>
      <div class="specimen-dot dot-two"></div>
      <div class="specimen-dot dot-three"></div>
      <div class="specimen-label label-a">X̄</div>
      <div class="specimen-label label-b">ŷ</div>
      <p>FIELD SPECIMEN / ML-34</p>
    </div>
  </div>
</section>

<section class="source-note" aria-label="Source availability">
  <span class="source-mark">i</span>
  <div><strong>Preserved sources:</strong> all 34 topic notes and the 445-page <code>MLCourseSlides.pdf</code> are included.</div>
  <div><strong>Practice files bundled:</strong> {lab_file_count} practice files (notebooks, scripts, datasets, and examples) are available in <code>MLCourse/</code>. Each chapter lists matching files; a small number of source assets were intentionally withheld.</div>
</section>

<section class="metrics" aria-label="Course overview">
  {cards_html}
</section>

<section id="progress" class="progress-panel" aria-labelledby="progress-title">
  <div>
    <p class="eyebrow">Your local study log</p>
    <h2 id="progress-title">Progress</h2>
  </div>
  <div class="progress-summary">
    <strong id="progress-count" aria-live="polite" aria-atomic="true">0 / 34</strong>
    <span>chapters complete</span>
  </div>
  <div class="progress-track" role="progressbar" aria-label="Course completion" aria-valuemin="0" aria-valuemax="34" aria-valuenow="0">
    <span id="progress-fill"></span>
  </div>
</section>

<section id="roadmap" class="roadmap-section">
  <div class="section-heading">
    <p class="eyebrow">Prerequisite sequence</p>
    <h2>The 34-chapter roadmap</h2>
  </div>
  <div class="roadmap-filter">
    <label for="topic-filter">Find a fieldnote</label>
    <input id="topic-filter" type="search" placeholder="Search title or chapter…" autocomplete="off">
  </div>
  <div class="topic-grid" id="topic-grid">
    {roadmap_html}
  </div>
</section>

<section id="about" class="about-section">
  <div>
    <p class="eyebrow">About the field guide</p>
    <h2>From observations to responsible decisions.</h2>
  </div>
  <div class="about-copy">
    <p>Model Fieldnotes pairs concise technical prose with short checkpoints and explicit prerequisites. It is designed for readers who know basic Python and want a coherent route through the underlying ideas, not a claim of an all-in-one runnable course.</p>
    <p>Original course materials and attribution remain preserved. Missing lab assets are identified plainly rather than replaced with invented notebooks or datasets.</p>
  </div>
</section>
'''

(ROOT / "index.htm").write_text(page_shell("Model Fieldnotes · Machine Learning Course", "A source-grounded machine learning field guide.", "", home_body), encoding="utf-8")
(ROOT / "index.html").write_text("""<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><meta http-equiv="refresh" content="0; url=index.htm"><title>Model Fieldnotes</title></head>
<body><a href="index.htm">Open Model Fieldnotes</a></body>
</html>
""", encoding="utf-8")

for topic in topics:
    number = topic["number"]
    previous = topics[number - 2] if number > 1 else None
    next_topic = topics[number] if number < len(topics) else None
    quiz_html = ""
    if topic["quiz"]:
        questions = []
        for index, question in enumerate(topic["quiz"], 1):
            questions.append(f'''
              <fieldset class="quiz-question" data-answer="{question["answer"]}">
                <legend><span>{index:02d}</span> {inline(question["question"])}</legend>
                <div class="quiz-options">
                  {''.join(f'<label><input type="radio" name="q{index}" value="{option["key"]}"><span><b>{option["key"]}</b>{inline(option["text"])}</span></label>' for option in question["options"])}
                </div>
              </fieldset>''')
        quiz_html = f'''
          <section class="quiz-section" aria-labelledby="checkpoint-title">
            <div class="section-heading">
              <p class="eyebrow">Browser checkpoint</p>
              <h2 id="checkpoint-title">Check your understanding</h2>
            </div>
            <form class="quiz" data-topic="{number}">
              {''.join(questions)}
              <div class="quiz-actions">
                <button class="button button-primary" type="submit">Check answers</button>
                <button class="button button-secondary" type="reset">Reset</button>
              </div>
              <p class="quiz-result" role="status" aria-live="polite" aria-atomic="true"></p>
            </form>
          </section>'''
    else:
        quiz_html = '''
          <section class="quiz-section">
            <p class="eyebrow">Browser checkpoint</p>
            <h2>Review checkpoint</h2>
            <p>This chapter has no formal quiz in the preserved source notes. Review the fieldnote and use the 445-page slide deck for a source-based recall exercise.</p>
          </section>'''

    nav_links = ""
    if previous:
        nav_links += f'<a class="chapter-nav previous" href="{previous["stem"]}.htm"><span>Previous</span><strong>{previous["number"]:02d} · {html.escape(previous["title"])}</strong></a>'
    else:
        nav_links += '<span></span>'
    if next_topic:
        nav_links += f'<a class="chapter-nav next" href="{next_topic["stem"]}.htm"><span>Next</span><strong>{next_topic["number"]:02d} · {html.escape(next_topic["title"])}</strong></a>'
    else:
        nav_links += '<span></span>'

    topic_content = topic["body"].strip().splitlines()
    if topic_content and re.match(r"^#\s+", topic_content[0]):
        topic_content = topic_content[1:]
    rendered_content = markdown("\n".join(topic_content))

    topic_body = f'''
<article class="topic-page" data-topic="{number}">
  <header class="topic-header">
    <div>
      <p class="eyebrow">Fieldnote {number:02d} / 34</p>
      <h1>{html.escape(topic["title"])}</h1>
      <p>{html.escape(topic["description"])}</p>
    </div>
    <button class="complete-button" type="button" data-progress-topic="{number}" aria-pressed="false">
      <span aria-hidden="true"></span> Mark complete
    </button>
  </header>
{lab_resources_html(topic)}
  <div class="topic-layout">
    <aside class="toc" aria-label="On this page"></aside>
    <div class="topic-content">
      {rendered_content}
    </div>
  </div>
  {quiz_html}
  <nav class="chapter-navigation" aria-label="Chapter navigation">{nav_links}</nav>
</article>
'''
    (TOPICS / f'{topic["stem"]}.htm').write_text(
        page_shell(f'{topic["title"]} · Model Fieldnotes', topic["description"], "../", topic_body),
        encoding="utf-8",
    )

ROOT.joinpath("topic-data.json").write_text(
    json.dumps([
        {k: v for k, v in t.items() if k not in {"body", "unavailable_resources"}}
        | {"unavailable_resources": t["unavailable_resources"]}
        for t in topics
    ], ensure_ascii=False),
    encoding="utf-8",
)

print(f"Built {len(topics)} topic pages")
