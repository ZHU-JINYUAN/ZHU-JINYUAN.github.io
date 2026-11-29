#!/usr/bin/env python3
"""Split a paper PDF into per-section text files.

Usage: python3 tools/split_paper.py <paper.pdf> <slug>
Output: sources/<slug>/ with pages/NNN.txt, sections/NN-<title>.txt, outline.md
Needs poppler (pdftotext). Output stays local: sources/ is git-ignored.
"""
import re, subprocess, sys, pathlib

pdf, slug = sys.argv[1], sys.argv[2]
out = pathlib.Path("sources") / slug
(out / "pages").mkdir(parents=True, exist_ok=True)
(out / "sections").mkdir(exist_ok=True)

n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout).group(1))
pages = []
for i in range(1, n + 1):
    t = subprocess.run(["pdftotext", "-f", str(i), "-l", str(i), pdf, "-"], capture_output=True, text=True).stdout
    (out / "pages" / f"{i:03d}.txt").write_text(t)
    pages.append(t)

# headings: "1 绪论", "2.3 速度分布", "摘要", "结论", "参考文献", "Abstract", "1. Introduction", "References"
head = re.compile(r"^\s*((\d+(\.\d+){0,2})\.?\s+\S.{0,40}|摘\s*要|结\s*论|参考文献|致\s*谢|Abstract|Introduction|Conclusions?|References|Acknowledg\w+)\s*$")
sections, cur, buf = [], "00-front", []
for pno, t in enumerate(pages, 1):
    for line in t.splitlines():
        s = line.strip()
        noise = (re.search(r"\d{4}\s*年\s*\d+\s*月|第\s*\d+\s*卷|Vol\.|[，。；：、%（）()~]|\d\s*(mm|m/s|℃|K|Pa)\b", s)
                 or re.match(r"^\d+(\.\d+)*\.?\s+[\d~\-]", s))
        if head.match(line) and len(s) <= 30 and not noise:
            sections.append((cur, buf)); cur, buf = f"{len(sections):02d}-{line.strip()}", []
        buf.append(line)
sections.append((cur, buf))

outline = [f"# {slug}\n", f"- source: {pdf}", f"- pages: {n}\n", "| file | lines |", "|---|---|"]
for name, lines in sections:
    safe = re.sub(r"[\\/:*?\"<>|\s]+", "_", name)[:60]
    (out / "sections" / f"{safe}.txt").write_text("\n".join(lines))
    outline.append(f"| sections/{safe}.txt | {len(lines)} |")
(out / "outline.md").write_text("\n".join(outline) + "\n")
print(f"{n} pages, {len(sections)} sections -> {out}/outline.md")
