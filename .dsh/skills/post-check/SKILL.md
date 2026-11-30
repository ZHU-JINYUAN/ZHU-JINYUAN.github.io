---
name: post-check
description: 发布前检查一篇文章：版权、未发表数据、AI 标注、出处、本地渲染。用户说“检查一下”“能发了吗”时使用。只检查和报告，不推送。
---

# 发布前检查

先跑两个脚本，必须都通过（退出码 0）：

```sh
python3 tools/post_lint.py posts/<文件夹>
python3 tools/check_numbers.py posts/<文件夹> sources/_backup/<文件夹>.index.qmd sources/<slug>/pages
```

（新文章没有 _backup 时只给 sources/<slug>/pages。）check_numbers 报 UNMATCHED 的数字要么改回论文原值，要么删掉；不许为了过检查去改参考文件。

然后逐条检查，每条给“通过 / 不通过 + 原因”：

1. **版权**：`posts/` 里的论文原图和 PDF 只来自用户确认有权公开的论文，且注明出处；其他论文没有截图、没有大段照抄原文（单处引用不超过两句）。
2. **未发表数据**：没有导师课题里还没投稿的数据、芯片参数等。拿不准就问用户。
3. **出处**：每个数字能对上论文章节或用户确认；引用格式完整，有 DOI 就加链接。
4. **本人角色**：byline（旧版为 “My role”）里的角色已经用户确认，或有论文作者贡献声明作依据。
5. **AI 标注**：有 AI assistance 说明（新版在 Citation 的 cite-box 里），写清哪些部分 AI 参与。
6. **四样写全**：条件、网格、参考解、误差（没有参考解要明说）。
7. **渲染**：在项目根目录运行 `~/.local/quarto/bin/quarto render`，无报错；`_site/` 下有这篇的 index.html 和图片。
8. **版式**：按 post-new 的期刊版式（主图、byline、stats、standfirst、标签页、折叠的方法表、cite-box），有 cover.png、kicker、short。
9. **隐私**：没有手机号、邮箱、家庭信息，除非用户明确要放。

全部通过才告诉用户可以发布。
