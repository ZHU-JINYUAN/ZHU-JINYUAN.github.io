---
name: post-new
description: 新建一篇网站文章，或把旧文章改成期刊风格版式。用户说“新建一篇”“写一篇关于……”“按样板改版”时使用。只写文章，不发布。
---

# 新建或改版文章（期刊风格版式）

样板：`posts/2024-solvent-modified-cn-sio2/index.qmd`。动手前先通读它。版式由脚本把关，按下面顺序做，不要跳步。

## 步骤

1. **生成骨架**（工具包第 1 件）：
   ```sh
   python3 tools/post_skeleton.py posts/<文件夹>            # 新文章
   python3 tools/post_skeleton.py posts/<文件夹> --force    # 改版旧文章：旧稿先备份到 sources/_backup/<文件夹>.index.qmd
   ```
   改版时，内容从备份的旧稿里搬，不要重新发挥；旧稿里没有、论文里也没有的数字一律不写。
2. **做封面**：挑一张示意图、机理图或云图（不要曲线图）：
   ```sh
   .venv/bin/python tools/make_cover.py posts/<文件夹>/<图>.png posts/<文件夹>/cover.png
   ```
3. **填满每个 TODO**，各块的写法：
   - front matter：`title` 短而有观点，可用 Unicode 下标（SiO₂、H₂）；`description` 两句导语；`categories` 前两个会显示成红色栏目标签；`kicker` 是首页卡片栏目；`short` 一句话、带一个关键数字、160 字符以内。原文 PDF 可公开（本人确认或 CC BY）时加一行 `pdf-allowed: true`。
   - `.lead-figure`：最能说明这项工作的一张图。
   - `.byline`：本人角色、在哪完成、通讯作者、CRediT 本人那项、期刊名。
   - `stats`：3–4 张数字卡。数字原样出自论文，可以四舍五入，不能改含义。
   - `.standfirst`：一段，这项工作回答什么问题、结论是什么。
   - “Where each number comes from”：关键数字加章节、表号或图号出处。
   - `## Results` 的标签页：按主题分 3–5 个，每页一小段文字加图；同组小图用 `::: {layout-ncol=2}`。
   - 方法表放在折叠框里。CFD 算例的标题改成 “Case setup and mesh”，网格信息也放进去。
   - `cite-box`：完整引用加 DOI、全文获取方式、AI assistance 一段。
4. **检查**（工具包第 2、3 件），两个都要退出码 0：
   ```sh
   python3 tools/post_lint.py posts/<文件夹>
   python3 tools/check_numbers.py posts/<文件夹> sources/_backup/<文件夹>.index.qmd sources/<slug>/pages
   ```
   - 新文章没有 `_backup`，只给 `sources/<slug>/pages`。
   - FAIL 和 UNMATCHED 逐条改到通过。数字对不上就改回原值或删掉；不许改参考文件，不许改脚本。
5. 回报：改了什么、两个脚本的最后输出、还要用户确认什么。

## 规则

- 条件、参考解、误差写全，CFD 另加网格。
- 自己的结果和文献的结果分开写；未发表的数据不写。
- 本人角色要有用户确认或论文作者贡献声明作依据。
- 不在网站上公开点评自己论文里的笔误或前后不一致；发现了只在回报里告诉用户。
