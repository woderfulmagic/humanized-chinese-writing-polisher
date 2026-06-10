# v0.2.0 Release Notes

`humanized-chinese-writing-polisher` 从一个可用的个人 Skill 包，升级为更适合公开发布的开源项目。

## 新增

- 开源基础文件：`LICENSE`、`CONTRIBUTING.md`、`SECURITY.md`、`CHANGELOG.md`。
- 安装说明：`INSTALL.md`，覆盖 Codex 全局 Skill、项目内使用、Claude Code / Cursor 适配。
- 自动化测试：`tests/` 使用 Python 标准库 `unittest` 覆盖脚本行为。
- GitHub Actions：`.github/workflows/tests.yml`。
- 对照评测：`evaluations/` 记录 baseline vs Skill-guided 写作任务。
- 发布清单：`docs/publishing_checklist.md`。
- 示例 Gallery：`examples/before_after_gallery.md`。

## 改进

- README 重写为 GitHub 友好的项目首页。
- `SKILL.md` 增加考试、政策、新闻、公共事件等事实敏感场景的处理边界。
- `references/genre_modes.md` 增加“考试 / 公共议题 / 新闻热点”模式。
- `references/quality_checklist.md` 增加事实敏感场景自检项。

## 验证

```bash
py -m unittest discover -s tests -v
```

当前测试结果：6 tests passed。

## 首发建议

GitHub Topics:

- `chatgpt-skill`
- `codex-skill`
- `agent-skill`
- `chinese-writing`
- `ai-writing`
- `prompt-engineering`
- `humanizer`
- `de-ai`
- `content-creation`
