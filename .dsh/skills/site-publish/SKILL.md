---
name: site-publish
description: 把已通过检查的改动提交并推送，等 GitHub Actions 部署完，再确认线上页面能打开。用户说“发布”“上线”时使用。只发布，不改内容。
---

# 发布网站

1. 先确认 post-check 已通过；没跑过就先跑。
2. 看改动：`git status --short`，只提交这次相关的文件；`sources/`、`.venv/`、`_site/` 不提交（已在 .gitignore）。
3. 提交并推送（作者用 GitHub 的匿名邮箱，不暴露私人邮箱）：
   ```sh
   git add <文件>
   git -c user.name="ZHU-JINYUAN" -c user.email="ZHU-JINYUAN@users.noreply.github.com" commit -m "<英文一句话说明>"
   git push
   ```
4. 等部署：
   ```sh
   gh run watch $(gh run list -w publish.yml --limit 1 --json databaseId --jq '.[0].databaseId') --exit-status
   ```
5. 检查线上：`curl -s -o /dev/null -w '%{http_code}' https://zhu-jinyuan.github.io/<文章路径>/` 应为 200。
6. 回报：线上链接、部署结果。失败时贴出 `gh run view --log-failed` 的关键几行，不自行改动 workflow。

规则：网站是公开的，推送前必须得到用户本次明确同意。
