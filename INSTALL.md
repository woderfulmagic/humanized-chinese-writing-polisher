# 安装与使用

这个项目是一个 Agent / ChatGPT Skill 包，不是传统 Python 包。最小使用方式是把整个目录交给支持 Skill / Rules / Project Context 的 AI 工具读取。

## 方式一：Codex 全局 Skill

将整个目录复制到 Codex 全局 skills 目录，例如：

```powershell
Copy-Item -Recurse `
  "C:/path/to/humanized-chinese-writing-polisher" `
  "C:/Users/Dell/.codex/skills/humanized-chinese-writing-polisher"
```

重启 Codex 或打开新会话后，可用类似方式触发：

```text
请使用 humanized-chinese-writing-polisher 帮我润色下面的中文口播稿。
用途：短视频口播
强度：中度
要求：不要营销号，不要编造事实，保留我的观点。
正文：
……
```

## 方式二：项目内 Skill

把整个目录放在你的写作项目中，让 Agent 先读取：

- `SKILL.md`
- `references/`
- `templates/`
- `style_samples/README.md`

不要只复制 `SKILL.md`。本项目依赖 reference、template、example 和 script 的完整结构。

## 方式三：Claude Code / Cursor / 其他 Agent

如果工具不支持 ChatGPT Skill 格式，可以把 `SKILL.md` 作为主规则，把 `references/` 作为附加知识库。建议在项目规则中写：

```text
当用户要求中文润色、去 AI 味、口播化、中文语境改写或模仿个人风格时，先阅读 humanized-chinese-writing-polisher/SKILL.md，并按 references/quality_checklist.md 自检。
```

## 使用个人风格样本

把脱敏后的样本放入 `style_samples/`。推荐材料：

- 自己的视频 SRT 字幕。
- 直播、播客、课程逐字稿。
- 自己满意的文章或长文。
- 公开授权的对标账号字幕。

不要提交私人样本到公开仓库。`.gitignore` 默认忽略 `style_samples/` 下的实际内容。

## 辅助脚本

脚本只依赖 Python 标准库。

清洗 SRT：

```bash
python scripts/clean_srt.py style_samples --out cleaned_style_samples
```

生成风格统计：

```bash
python scripts/corpus_stats.py cleaned_style_samples --out style_report.md
```

Windows + Anaconda 用户可以直接在已有 conda 环境中运行，也可以使用 `py`：

```powershell
py scripts/clean_srt.py examples/style_sample_srt.srt --out cleaned_sample.txt
py scripts/corpus_stats.py cleaned_sample.txt --out style_report.md
```

## 本地测试

```bash
python -m unittest discover -s tests -v
```

Windows 上：

```powershell
py -m unittest discover -s tests -v
```
