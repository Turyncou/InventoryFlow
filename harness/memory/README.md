# InventoryFlow 项目记忆

在仓库根目录运行下面的命令。示例用合成证据、确定性的角色替身和临时 SQLite 库。示例展示事件排队、缺评测集暂存、两套评测通过后写入、Markdown 复核以及下一次生成复用。

```powershell
python -B -m harness.memory.cli demo
python -B -m unittest discover -s harness/memory/tests -v
```

## 按需查阅项目记忆

当前任务缺少历史决策、已验证步骤或交接依据时，先用具体关键词搜索。搜索最多返回 5 条同范围、已批准且有效的短摘要及 ID。确认相关后再按 ID 打开条目正文和证据引用。搜索与详情都只读当前启用的工作区范围。把结果视为可核验的资料，结合当前需求和仓库状态判断其是否适用。

```powershell
python -B -m harness.memory.cli search 'verification'
python -B -m harness.memory.cli show <memory-id>
```

专用生成与审核角色也通过同样的分层读取。首次请求没有既有记忆。角色可返回 `memory_query` 获取摘要，随后用 `memory_ids` 从本次结果中选一至两条查看详情。生成角色只查有效记忆。审核角色可按需检查已过期或待复核的条目，判断是否更新或删除。

## Turn 结束后自动生成

正式启用工作区后，`Stop` 或 `Interrupt` Hook 会启动后台确认。只有匹配当前检出、会话和根 Turn 的终态才会进入生成。客户端转发的可信终态通知也会触发同一入口，重复事件共用一个生成任务。对于可访问的本地 Codex 会话日志，后台读取终态字段，且不会把对话正文交给生成端。临时会话没有可用日志时需要客户端转发终态。

生成、审核和评测使用源 Turn 记录的同一个 Codex 模型和本机已有的 Codex 登录。已确认的 Turn 会自动暂存候选，无需另配模型或 API Key，也无需等待隐藏集。暂存候选等待后续正式审核和双评测。自动草稿以 Hook 局部证据为准，缺失的代码快照指标仍是未知；手动审核这类候选时保持其原始证据与范围，`changes_by_turn` 可以为空。

```powershell
python -B -m harness.memory.cli generation-status
python -B -m harness.memory.cli generation-status --session-id SESSION_ID --turn-id TURN_ID
```

成对提供 Session 和 Turn ID 时，只读查询单个 Turn。命令可返回 `awaiting_terminal`、`queued` 或已保存的状态，未找到该组合时返回 `null`。状态包括 `generating`、`awaiting_evaluation`、`blocked_source_model` 和 `generation_failed`。确认源模型或恢复 Codex 登录后可重试指定 Turn：`python -B -m harness.memory.cli dispatch <session-id> <turn-id>`。正式记忆启用是工作区级配置，尚未包含 TurInv-047 实现的工作树不会运行生成入口。

## Session 状态流水

Session 记忆是按观察顺序追加的状态流水。每次观测到状态变化，事件与流水在同一个数据库事务内写入。它独立于 Turn 候选、价值筛查和双评测，也不会被自动注入对话。

记录包括启动、恢复、结束、Turn 开始与终态、权限请求和已确认结果、子 agent 启动和已确认终态。记录携带每个 Session 递增的版本、UTC 记录时间、事件 ID、关联 Turn、状态名称和可用结果。缺少可信确认时，权限请求只记为请求，子 agent 停止尝试不记为完成。可识别的重复通知不会重复记账。

```powershell
python -B -m harness.memory.cli session-history SESSION_ID
```

旧版本留下的 Session 队列记录迁入流水，保留原有版本与事件引用。旧数据没有记录的状态不会被补造。以后候选队列仅包含 Turn。历史查询不读取对话正文，也不触发模型。

## 探针与处理入口

用以下命令持久启用当前工作区的正式记忆，后续客户端无需继承临时环境变量。

```powershell
python -B -m harness.memory.cli enable --scope project
```

启动配置和数据库保存在该工作区忽略提交的 `.codex/cache/project-memory/`。启用后，`SessionStart` 和其它 Hook 只记录会话和工具事件元数据。Turn 终态匹配后，独立后台进程自动启动候选生成。会话启动时不读取或附加任何记忆内容。未正式启用时，可用 `INVENTORYFLOW_MEMORY_CAPTURE=metadata` 单独启用元数据探针。链接工作区可能使用主检出的 Hook 清单，按 Codex 的信任界面核对实际生效的入口。

Turn 候选还需要终态证据。受信 app-server 客户端可将 `turn/completed` 通知按 JSONL 写入 `python -B -m harness.memory.cli runtime` 的 stdin。支持确认授权结论和子 agent 终态的客户端可通过同一入口提供 `inventoryflow/session-transition`，参数为 `session_id`、对应已捕获的 `source_event_id` 和 `outcome`。缺少确认时，会话不会把请求当作获得权限。仅能提供成功通知的客户端可按需配置 Codex 的 `notify` 为 `["python", "-B", "-m", "harness.memory.cli", "notify"]`，保留自己的其他通知配置。桌面端原生通知桥接仍需实测。

正式处理命令独立于 Hook。它使用当前会话的完整 transcript 和受信的事件时点文件快照。准备一个 JSON 文件，其中 `session_id` 匹配队列，`transcript` 是审核可读的会话文本，`changes_by_turn` 按 turn ID 保存快照列表。每项快照提供相对 `path`、`operation`（create、modify、delete）、`before` 和 `after`，缺失的一侧为 null。语法检查支持 Python 和 JSON。未提供文件快照或暂不支持的语言标记为未知，依赖行级归因或完整执行轨迹的指标也保留未知值。

每次角色调用通过 Codex app-server 新建独立临时会话，复用源 Turn 的模型。调用禁用本地执行环境、Shell、浏览器、项目 Hook 和继承的记忆，只转交角色需要的数据。生成请求只含局部事件、快照检查摘要和按需查阅的同范围有效记忆。完整 transcript 只交审核角色，隐藏评测数据只交评测侧。源模型无法确认或服务发生模型替换时，候选处理会停下。

```powershell
python -B -m harness.memory.cli process --evidence session-evidence.json
python -B -m harness.memory.cli process --evidence session-evidence.json --hidden-suite reviewer-only-suite.json
```

隐藏集采用与通用集相同的输入协议，由受信审核端提供独立标识。没有隐藏集时可先生成和保留候选，状态为 `awaiting_evaluation`。补齐后以相同证据重跑。任何生成端输出都不能提供评测通过状态，评测由处理器独立运行并绑定候选哈希。正式库为 `.codex/cache/project-memory/formal.sqlite`，复核单为 `.codex/cache/project-memory/reviews/<candidate-id>.md`。客户端若不写本地会话日志，须同时通过可信事件桥转发终态和 `inventoryflow/turn-model`，后者携带 `session_id`、`turn_id` 和精确的 `model`。

[项目设计和验证记录](../../docs/design/codex-project-memory.md)
