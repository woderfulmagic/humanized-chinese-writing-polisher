# 对照评测

这个目录记录可复现的写作对照任务，用来验证 Skill 是否真的比普通提示更能减少 AI 味、增强中文语境和口播读感。

## 评测方法

同一个任务交给两个独立 agent：

1. **Baseline agent**：禁止读取本项目 `SKILL.md`、`references/`、`templates/`、`examples/`，只用通用写作能力完成。
2. **Skill-guided agent**：必须先读取 `SKILL.md` 和指定 reference，再完成同一任务。

然后按以下维度比较：

- AI 味：是否有宏大开头、模板总结、抽象词堆叠。
- 口播自然度：是否适合读出来，长句是否过多。
- 中文语境：是否落到中文用户熟悉的场景。
- 事实谨慎性：是否编造真题、官方材料、数据或名人言论。
- 个人表达感：是否像一个具体的人在说话，而不是报告摘要。

## 当前样例

- 任务：[2026 高考语文作文相关公共议题口播](tasks/2026-gaokao-ai-expression.md)
- Baseline 输出：[baseline](results/2026-gaokao-ai-expression-baseline.md)
- Skill-guided 输出：[skill-guided](results/2026-gaokao-ai-expression-skill-guided.md)
- 对照分析：[comparison](results/2026-gaokao-ai-expression-comparison.md)

新增评测时，可以复制 [evaluation_record_template.md](evaluation_record_template.md)。

## 注意

评测样例不声称代表真实高考作文题，也不引用未经核验的官方材料。它只用于测试“公共教育议题 + AI 写作 + 中文口播”这一类任务中的风格差异。
