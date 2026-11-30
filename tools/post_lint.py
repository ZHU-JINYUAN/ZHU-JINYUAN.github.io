"""Check one post against the journal-style layout. Exit code 1 if anything fails.

Usage: python3 tools/post_lint.py posts/<folder>
"""
import pathlib, re, sys

folder = pathlib.Path(sys.argv[1])
text = (folder / "index.qmd").read_text(encoding="utf-8")
errors, warns = [], []

m = re.match(r"---\n(.*?)\n---\n", text, re.S)
fm = m.group(1) if m else ""
body = text[m.end():] if m else text
if not m:
    errors.append("no front matter")
for key in ["title", "description", "date", "categories", "image", "kicker", "short"]:
    if not re.search(rf"(?m)^{key}:\s*\S", fm):
        errors.append(f"front matter missing '{key}'")
if not re.search(r"(?m)^image:\s*cover\.png\s*$", fm):
    errors.append("image must be cover.png")
if not (folder / "cover.png").exists():
    errors.append("cover.png missing (make it with tools/make_cover.py)")
short = re.search(r'(?m)^short:\s*"(.*)"\s*$', fm)
if short and len(short.group(1)) > 160:
    warns.append(f"short is {len(short.group(1))} chars; keep it under 160")
pdf_ok = re.search(r"(?m)^pdf-allowed:\s*true\s*$", fm)

# required pieces, in this order
order = [
    ("lead figure", r"::: \{\.lead-figure"),
    ("byline", r"::: \{\.byline\}"),
    ("stats block", r'<div class="stats">'),
    ("standfirst", r"::: \{\.standfirst\}"),
    ("## Results", r"(?m)^## Results\s*$"),
    ("panel-tabset", r"::: \{\.panel-tabset\}"),
    ("## Reference and error", r"(?m)^## Reference and error"),
    ("## What I would do differently today", r"(?m)^## What I would do differently today"),
    ("## Citation {#citation}", r"(?m)^## Citation \{#citation\}"),
    ("cite-box", r"::: \{\.cite-box\}"),
]
pos = -1
for name, pat in order:
    mm = re.search(pat, body)
    if not mm:
        errors.append(f"missing: {name}")
    elif mm.start() < pos:
        errors.append(f"out of order: {name}")
    else:
        pos = mm.start()

n_stat = len(re.findall(r'<div class="stat">', body))
if not 3 <= n_stat <= 4:
    errors.append(f"stats needs 3-4 stat cards, found {n_stat}")
tabs = re.search(r"::: \{\.panel-tabset\}(.*?)\n:::\s*\n", body, re.S)
if tabs and len(re.findall(r"(?m)^### ", tabs.group(1))) < 2:
    errors.append("panel-tabset needs at least 2 tabs (### headings)")
if "AI assistance" not in body:
    errors.append("no 'AI assistance' statement")
if "doi.org/" not in body:
    warns.append("no doi.org link")

# fenced divs balanced
opens = len(re.findall(r"(?m)^:::+ *\{", body)) + len(re.findall(r"(?m)^:::+ *[A-Za-z]", body))
closes = len(re.findall(r"(?m)^:::+\s*$", body))
if opens != closes:
    errors.append(f"unbalanced ::: fences ({opens} open, {closes} close)")

# images exist
for ref in re.findall(r"!\[[^\]]*\]\(([^)\s]+)", body) + re.findall(r'<img[^>]+src="([^"]+)"', body):
    if not ref.startswith("http") and not (folder / ref).exists():
        errors.append(f"image not found: {ref}")

# leftovers and forbidden content
if "TODO" in text:
    errors.append(f"{text.count('TODO')} TODO left")
for word in ["inconsisten", "contradict", "discrepan", "typo", "reporting slip", "does not match", "internally inconsistent", "Downloaded by"]:
    if word.lower() in body.lower():
        errors.append(f"forbidden wording on a public page: '{word}' (tell the user in the report instead)")
pdfs = list(folder.glob("*.pdf"))
if pdfs and not pdf_ok:
    errors.append(f"PDF present but front matter lacks 'pdf-allowed: true': {[p.name for p in pdfs]}")
if not pdfs and pdf_ok:
    warns.append("pdf-allowed: true but no PDF in the folder")

for w in warns:
    print("WARN ", w)
for e in errors:
    print("FAIL ", e)
print(f"{folder.name}: {'OK' if not errors else str(len(errors)) + ' problem(s)'}")
sys.exit(1 if errors else 0)
