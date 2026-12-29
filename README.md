# ches2010.github.io

ches2010 的 GitHub Pages 站点，使用 Jekyll + Slate 主题构建。

- 主题：`jekyll-theme-slate`
- 构建：GitHub Actions
- 仓库列表：`scripts/fetch_repos.py` 从 GitHub API 拉取，写入 `_data/repos.json`
- 定时更新：每天自动刷新仓库列表并重新部署

## 本地开发

```bash
bundle install
bundle exec jekyll serve
```

## 目录

- `_config.yml`：站点配置
- `index.html`：首页（仓库导航）
- `assets/css/style.scss`：样式
- `scripts/fetch_repos.py`：仓库列表抓取脚本
- `.github/workflows/`：构建与定时刷新工作流
