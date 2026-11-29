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
3. 要按图题逐张裁出整图时（期刊常把一张图切成很多条），运行：
   ```sh
   .venv/bin/python tools/crop_figures.py "<论文.pdf>" sources/<slug>/crops 3
   ```
   输出 `fig-NN.png` 和 `captions.tsv`。裁完做一张缩略图拼板检查有没有漏图、裁歪。
4. 把“图号 → 所在页 → 图题”整理成一张表回报给用户。

规则：
- 默认只拿来读。只有用户本次明确确认有权公开的论文（例如本人的论文），才能把 `crops/` 里的图复制进 `posts/`，文件名用 `paper-fig-NN.png`，图注写“Fig. N (paper)”并注明出处。其他论文的图走 figure-read 再 figure-redraw。
