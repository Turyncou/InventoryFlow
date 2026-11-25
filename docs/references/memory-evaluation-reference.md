# 通用开发记忆评测参考

## 采用的方法

- Microsoft STATE-Bench 用相同任务比较有记忆和无记忆运行，结合任务是否完成和执行效率衡量影响。本项目采用同一任务上下文的成对对照，自行编写合成开发场景。[Microsoft STATE-Bench](https://opensource.microsoft.com/blog/2026/05/19/introducing-state-bench-a-benchmark-for-ai-agent-memory/)
- Anthropic 将编码 agent 的结果与过程分开评估，并建议优先使用可确定复现的结果检查。本套件采用可复算的必需步骤、顺序与禁止步骤，后续可以接入执行结果作为独立证据。[Anthropic Agent 评测方法](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
- OpenAI 建议围绕实际任务设计评测，建立明确的判分标准，并覆盖边界场景。本套件分别检查有价值的历史经验、会产生负面影响的记忆，以及当前上下文已经足够的场景。[OpenAI Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices)

## 本项目的取舍

用例只使用通用开发活动，例如验证、诊断与跨会话交接。评分器评估合成场景中的决策和计划步骤，实际研发耗时、代码质量和工具调用成本需要单独采集执行数据。有记忆和无记忆运行应使用相同的模型、设置和任务顺序，分别启动会话，评分项和期望结果由评测侧持有。
