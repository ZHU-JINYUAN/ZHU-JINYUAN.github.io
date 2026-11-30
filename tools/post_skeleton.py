"""Write a journal-style post skeleton.

Usage: python3 tools/post_skeleton.py posts/<folder> [--force]
If index.qmd exists, --force backs it up to sources/_backup/<folder>.index.qmd first
(the backup is the reference for tools/check_numbers.py). Fill every TODO, then run
tools/post_lint.py and tools/check_numbers.py.
"""
import pathlib, shutil, sys

SKELETON = '''---
title: "TODO short title with a point of view (Unicode subscripts OK: SiO₂, H₂)"
description: "TODO two sentences: what was done and the key result."
date: TODO-YYYY-MM-DD
categories: [TODO field, TODO method]
image: cover.png
kicker: "TODO card label, e.g. Photocatalysis"
short: "TODO one sentence for the home-page card, with one key number."
---

::: {.lead-figure .column-body-outset}
![TODO Fig. N (paper). Caption.](TODO-lead-figure.png)
:::

::: {.byline}
**Jinyuan Zhu**, TODO first/last author · TODO where the work was done · corresponding author TODO · my CRediT role: *TODO* · published in *TODO journal* ([citation](#citation))
:::

```{=html}
<div class="stats">
  <div class="stat"><div class="num">TODO<small> unit</small></div><div class="lbl">TODO what the number means</div></div>
  <div class="stat"><div class="num">TODO<small> unit</small></div><div class="lbl">TODO</div></div>
  <div class="stat"><div class="num">TODO<small> unit</small></div><div class="lbl">TODO</div></div>
</div>
```

::: {.standfirst}
TODO one paragraph: the question the work answers and the answer.
:::

::: {.callout-note collapse="true" appearance="simple"}
## Where each number comes from

- TODO number — section / table / figure in the paper.
:::

## Results

TODO one line on where the figures come from.

::: {.panel-tabset}

### TODO tab 1

TODO short paragraph.

![TODO Fig. N (paper). Caption.](TODO.png)

### TODO tab 2

TODO short paragraph.

![TODO Fig. N (paper). Caption.](TODO.png)

:::

*TODO figure credit line.*

::: {.callout-note collapse="true" appearance="simple"}
## Materials and methods (as reported)

| Item | Condition (as reported) |
|---|---|
| TODO | TODO |
:::

## Reference and error {#reference-and-error}

TODO references or controls; error (say plainly if none is reported).

## What I would do differently today

- TODO

## Citation {#citation}

::: {.cite-box}
TODO full citation with [doi:...](https://doi.org/...)

**Full text** TODO (PDF link only if pdf-allowed: true in front matter; otherwise "available from the publisher via the DOI link").

**AI assistance.** TODO what AI did and what I checked.
:::
'''

folder = pathlib.Path(sys.argv[1])
force = "--force" in sys.argv
folder.mkdir(parents=True, exist_ok=True)
target = folder / "index.qmd"
if target.exists():
    if not force:
        sys.exit(f"{target} exists; rerun with --force to back it up and start from the skeleton")
    backup = pathlib.Path("sources/_backup") / f"{folder.name}.index.qmd"
    backup.parent.mkdir(parents=True, exist_ok=True)
    if not backup.exists():  # keep the oldest copy as the reference
        shutil.copy2(target, backup)
    print("backup:", backup)
target.write_text(SKELETON, encoding="utf-8")
print("skeleton written:", target)
