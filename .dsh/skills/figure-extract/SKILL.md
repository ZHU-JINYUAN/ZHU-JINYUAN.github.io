---
name: figure-extract
description: 从论文 PDF 里取出嵌入图片、整页截图和图题列表，供后续读图。用户说“提取图片”“把论文的图拿出来”时使用。只提取，不识别、不重画。
---

# 提取论文图片

1. 沿用 paper-split 的 slug。在项目根目录运行：
   ```sh
   sh tools/extract_figures.sh "<论文.pdf>" <slug>
   ```
2. 产物：
   - `sources/<slug>/figures/`：PDF 里嵌入的图片（已删掉小于 8 KB 的公式碎片）。
   - `sources/<slug>/page-renders/`：每页 150 dpi 整页图。期刊常把一张图切成很多条，按图找时优先看整页图。
   - `sources/<slug>/captions.txt`：图题、表题和所在行号。
3. 把“图号 → 所在页 → 图题”整理成一张表回报给用户。

规则：
- 这些图属于出版社或原作者，只能拿来读，不能复制进 `posts/`。要上网页的图，走 figure-read 再 figure-redraw。
