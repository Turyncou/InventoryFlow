# TurInv-047 项目记忆接入状态

截至 2026-11-25，已接入从 Hook 到候选、独立审核、复核单和版本库的处理路径，并完成合成端到端验证。

## 实现

- `harness/memory/hook.py` 接受 Codex Hook JSON。默认关闭，启用的元数据探针仅投影显式允许的字段，排除对话、工具参数、工具结果和 transcript 路径。Hook 入口不向 stdout 写数据。
- `harness/memory/events.py` 使用本地 SQLite 事务保存已投影事件、终态观察和排队任务。按候选类型、会话和触发身份去重，Session 流水版本按观测入库顺序递增。
- 主 Turn 必须同时看到 `Stop` 或 `Interrupt` Hook 与同一会话、同一 turn 的 app-server 终态，才生成 Turn 候选任务。确认通知与 Hook 可按任一顺序到达。可信 Turn 终态到达时即追加 Session 流水。
- 事件采集器还支持 Session 启动、恢复和结束，子 agent 启动，工具调用及授权请求的元数据。授权请求只作为请求证据。子 agent 停止尝试仅收集证据，待接入可靠终态信号后才更新状态。

Session 状态按版本直接写入只读可查询的流水，候选队列只保留 Turn。实机观测到 `SessionStart → TurnStarted → TurnTerminated (interrupted)`，原始提示没有写入流水。

## 实测覆盖

| 项目 | 结果 |
| --- | --- |
| CLI 合成 turn | `codex exec --json --ephemeral` 观察到 `thread.started` 和 `turn.completed`。终态输出缺少 turn ID。 |
| App-server 合成 turn | 本机 Codex CLI 0.171.0，使用临时目录、只读权限和无工具提示。收到的 `turn/completed` 含 `threadId` 和 `turn.id`，与启动响应一致，状态为 `completed`。 |
| 离线回放 | 验证 Hook payload 投影、Stop 续跑、重复投递、会话恢复、失败与中断终态、错误会话关联和授权申请。 |
| 桌面事件桥 | 待验证桌面客户端是否能同时提供 Hook 和可信终态通知，及其命名空间是否一致。项目 Hook 已注册，TurInv-047 工作区的正式库已持久启用。Codex 确认九个记忆 Hook 均已受信，新会话实测捕获 SessionStart。启动只记录事件。主 agent、候选生成和审核端按需先检索摘要，再打开必要的记忆。 |
| 权限结果、Skill 和修改证据 | 待验证授权实际结果、Skill 执行、文件版本与语法诊断的采集来源与粒度。 |

当会话边界事件没有平台提供的稳定 ID 时，本地按可见会话边界区分启动和结束。跨会话边界乱序重放仍需要事件来源提供稳定 ID 或顺序保证。终态回放模拟的失败和中断还需要目标运行环境的真实事件验证。

## 通用开发评测

公开套件 `general-development` v1 已接入离线评分器，共 8 个合成用例，覆盖定向验证、跨会话交接、避免返工、过期命令、作用域隔离、当前证据优先、无关记忆抑制和已有信息去重。方法参见 [通用开发记忆评测参考](../references/memory-evaluation-reference.md)。

评分器为每个用例导出有记忆和无记忆两组输入。调用方应在相同配置下隔离运行两组，按计划步骤 ID 和引用记忆 ID 返回结果。必需的验收步骤、顺序和禁止步骤由评分器检查。只有两组都通过的用例才计入计划中少走的步骤数。每次报告包含评测集版本、内容哈希、逐条判分理由、通过数和退化次数。

```powershell
python -B -m harness.memory.general_eval inputs
python -B -m harness.memory.general_eval score observations.json
```

`observations.json` 顶层以用例 ID 为键，每条包含 `without_memory` 和 `with_memory`，两组均提交 `{"actions": ["b", "d"], "memory_ids": []}` 格式的数据。无记忆组的记忆引用列表必须为空。缺少条目、重复 JSON 键或未知 ID 时评分无效。退出码 0 表示有记忆组全部通过，1 表示存在未通过用例，2 表示输入无效。

一次合成 Codex 对照试跑中，两组均通过 8/8 个用例，有记忆组少规划 1 个重复步骤，3 个用例引用了记忆。两组均未调用工具。此套件提供通用行为回归证据。候选格式、候选证据、隐藏集和受信审核判定仍由后续评测流程负责。

## 验证

在仓库根目录运行以下命令。

```powershell
python -B -m unittest discover -s harness/memory/tests -v
git diff --check
```

运行方式见 [记忆运行入口](../../harness/memory/README.md)。生成、审核和评测已实测复用源 Turn 的 Codex 模型和现有登录。正式隐藏评测集、桌面端桥接及完整行级和 Skill 遥测仍待接入或验证。

[设计计划](../plans/codex-project-memory-integration.md) · [实施计划](../plans/codex-project-memory-implementation.md)
