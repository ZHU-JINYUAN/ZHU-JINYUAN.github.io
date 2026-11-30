"""List numbers in a post that do not appear in its references (old version and paper text).

Usage: python3 tools/check_numbers.py posts/<folder> <ref> [<ref> ...]
A ref can be a file (e.g. sources/_backup/<folder>.index.qmd) or a folder of .txt files
(e.g. sources/<slug>/pages). A number passes if it appears in a ref exactly, or is a
rounding of a ref number (1226 from 1225.94, 30.6 from 30.55). Integers below 20, years
and numbers inside links, file names and DOIs are skipped. Exit code 1 if any are unmatched.
"""
import pathlib, re, sys

NUM = re.compile(r"(?<![\w.])[−-]?\d+(?:\.\d+)?(?![\w])")

def clean(t):
    t = re.sub(r"\]\([^)]*\)", "]", t)            # link targets
    t = re.sub(r'(src|href)="[^"]*"', "", t)
    t = re.sub(r"https?://\S+|doi:\S+|10\.\d{4,}/\S+", "", t)
    t = re.sub(r"\S+\.(png|pdf|qmd|py|txt)\b", "", t)
    t = re.sub(r"\^[^^\s]*\^|~[^~\s]*~", "", t)  # super/subscripts like ^13^, ~2~
    return t.replace("−", "-")

def numbers(t):
    return [n.lstrip("-") for n in NUM.findall(clean(t))]

post = pathlib.Path(sys.argv[1]) / "index.qmd"
ref_text = ""
for r in sys.argv[2:]:
    p = pathlib.Path(r)
    files = sorted(p.rglob("*.txt")) if p.is_dir() else [p]
    for f in files:
        ref_text += "\n" + f.read_text(encoding="utf-8", errors="ignore")
ref_nums = set(numbers(ref_text)) | set(re.findall(r"\d+(?:\.\d+)?", ref_text))
ref_vals = []
for n in ref_nums:
    try:
        ref_vals.append(float(n))
    except ValueError:
        pass

def ok(n):
    if n in ref_nums:
        return True
    v = float(n)
    if v.is_integer() and (v < 20 or 1900 <= v <= 2100):
        return True
    d = len(n.split(".")[1]) if "." in n else 0
    return any(round(r, d) == v for r in ref_vals)

body = post.read_text(encoding="utf-8")
bad = sorted({n for n in numbers(body) if not ok(n)}, key=float)
for n in bad:
    lines = [l.strip()[:140] for l in body.splitlines() if re.search(rf"(?<![\w.]){re.escape(n)}(?![\w])", clean(l))]
    print(f"UNMATCHED {n}: {lines[0] if lines else ''}")
print(f"{post.parent.name}: {'numbers OK' if not bad else str(len(bad)) + ' unmatched number(s)'}")
sys.exit(1 if bad else 0)
