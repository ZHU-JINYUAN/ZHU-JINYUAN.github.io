---
name: post-new
description: 新建一篇网站文章（项目或算例），按固定栏目生成 index.qmd 骨架。用户说“新建一篇”“写一篇关于……”时使用。只建骨架和初稿，不发布。
---

# 新建文章

1. 文件夹：`posts/<年份>-<英文关键词>/index.qmd`，年份用工作完成的年份。
2. 用下面的骨架，网站正文用英文：

```markdown
---
title: "<标题>"
description: "<一两句：做了什么、关键结果>"
date: YYYY-MM-DD
categories: [<方法>, <领域>]
image: <封面图.png>
---

## Summary
## My role
## Case setup        <!-- 表格：求解器、模型、物性、边界条件、几何变量 -->
## Mesh independence
## Reference solution and error   <!-- 没有就写 None，并说明结果只能当相对趋势 -->
## Results
## What I would do differently today
## AI assistance
## Citation          <!-- 已发表才写 -->
```

3. 每一栏只写有出处的内容：来自论文的注明章节，来自用户的注明“本人确认”。没有出处就留 TODO 并问用户。
4. “My role” 必须让用户本人确认后才能保留。
5. 写完告诉用户还有哪些 TODO。

规则（照 cfdblog.cc 的站规）：条件、网格、参考解、误差四样写全；自己的结果和文献的结果分开写；未发表的数据不写。
