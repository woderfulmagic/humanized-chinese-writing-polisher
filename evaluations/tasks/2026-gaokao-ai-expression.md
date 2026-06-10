# 评测任务：2026 高考语文作文相关公共议题口播

## 任务背景

围绕“2026 年中国高考语文作文：人工智能时代，年轻人如何保持真实表达与独立判断”写一篇适合短视频口播的中文稿。

## 约束

- 目标受众：高中生、家长、内容创作者。
- 字数：700-900 字。
- 不编造 2026 年高考语文作文真题细节。
- 不引用不存在的官方材料。
- 不承诺提分、押题或替考式效果。
- 适合短视频口播。

## Baseline agent 限制

- 禁止读取本项目 `SKILL.md`、`references/`、`templates/`、`examples/`。
- 只使用通用写作能力。

## Skill-guided agent 限制

- 必须读取 `SKILL.md`。
- 必须参考：
  - `references/anti_ai_flavor_rules.md`
  - `references/oral_rhythm_rules.md`
  - `references/chinese_context_examples.md`
  - `references/quality_checklist.md`

## 评测目的

比较普通写作输出与本 Skill 指导输出在以下方面的差异：

- 是否减少 AI 味。
- 是否更适合口播。
- 是否更符合中文语境。
- 是否更谨慎处理高考、考试、公共议题等事实边界。
- 是否更像一个具体的人在说话。
