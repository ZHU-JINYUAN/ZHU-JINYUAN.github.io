---
name: paper-split
description: 把一篇论文 PDF 拆成逐页和逐节的文本，生成目录 outline.md。用户给出论文 PDF、说“拆分论文”“读这篇论文”时使用。只做拆分，不写文章。
---

# 拆分论文

1. 给论文起一个 slug：`年份-关键词`，全小写英文，例如 `2023-l-baffle`。
2. 在项目根目录运行：
   ```sh
   python3 tools/split_paper.py "<论文.pdf>" <slug>
   ```
3. 打开 `sources/<slug>/outline.md`，检查章节是否切对：
   - 页眉页脚、作者单位、跨行的正文被当成标题时，在 outline 里标出来，告诉用户，不要手改原文件。
   - 扫描版 PDF 抽不出文字（每页几乎为空）时，停下来告诉用户需要 OCR。
4. 向用户汇报：页数、章节数、每节一句话内容。

规则：
- `sources/` 不进 git，里面是出版社或他人的原文，永远不公开。
- 这一步不改 `posts/`。
