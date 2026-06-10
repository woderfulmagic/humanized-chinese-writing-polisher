# GitHub 发布清单

## 发布前

- [ ] 确认 `LICENSE` 存在且许可选择清楚。
- [ ] 确认 README 首屏说明了项目价值、安装方式和 before / after 效果。
- [ ] 运行 `py -m unittest discover -s tests -v`。
- [ ] 确认 `style_samples/` 没有私人样本被跟踪。
- [ ] 确认 `iteration_logs/` 没有包含用户原始反馈隐私。
- [ ] 检查 `evaluations/` 中的样例不编造真题、官方材料、数据或名人言论。
- [ ] 检查所有路径示例不暴露本机私密目录之外的信息。
- [ ] 确认 `manifest.txt` 已包含本次发布要带上的所有文件。
- [ ] 确认没有 `__pycache__/`、`.pyc`、`_tmp_validation/` 等运行产物。
- [ ] 发布到 GitHub 后，可将 README 的静态测试 badge 替换为真实 Actions workflow badge。

## 推荐 GitHub Topics

- `chatgpt-skill`
- `codex-skill`
- `agent-skill`
- `chinese-writing`
- `ai-writing`
- `prompt-engineering`
- `humanizer`
- `de-ai`
- `content-creation`

## README 首屏要点

- 一句话说明：中文优先的去 AI 味 / 真人感写作润色 Skill。
- 明确差异：不是单条 prompt，而是诊断、改写、风格样本、反馈迭代的工作流。
- 放一个短 before / after。
- 给出 30 秒快速开始。
- 说明隐私边界：不要提交私人样本。

## Release 建议

首次发布建议打 `v0.2.0`：

- `v0.1.0`：初始 Skill 包。
- `v0.2.0`：补齐开源包装、测试和评测材料。

## 传播素材

可以围绕这些标题写介绍：

- “我做了一个中文优先的去 AI 味 Skill，不靠热梗，靠风格画像。”
- “别再让 AI 写出‘在当今时代’了：一个中文真人感润色工作流。”
- “从提示词到工作流：让 AI 学会像你说话，而不是像所有人说话。”

## 不要做

- 不要声称可以绕过 AI 检测器。
- 不要承诺高考作文提分或替考式效果。
- 不要把示例包装成真实官方题目。
- 不要 push 前忘记检查隐私样本。
