# InventoryFlow 项目记忆实施计划

依据 [设计计划](codex-project-memory-integration.md)。本次接入交付 Hook、候选生成与审核流程、人工复核输出和记忆生命周期。通用开发评测集 v1 已接入离线评分器，隐藏评测集由用户后续提供。

事件基础已实现。首批采集和回放使用 Python 标准库，观察结果见 [TurInv-047 接入状态](../design/codex-project-memory.md)。桌面 Hook 与终态通知的实际关联、agent 运行环境隔离及后续阶段仍待验证。

## 工作区与交付边界

实施使用项目分支流程分配任务号，再从对应功能分支建立独立工作区。当前 TurInv-046 工作区包含未完成的 Hook 改动。进入新工作区后核对 Hook 基线，再按现有工作流集成。

首批使用合成事件和合成评测验证完整流程。只有运行环境通过隔离验证后，才在本地明确启用的真实会话中生成候选和人工复核单。正式评测集缺席时，获批记忆写入与后续检索的完整路径在隔离测试库验收，真实候选进入待评测状态。

## 1. 验证 Hook 事件与隔离能力

- 在独立环境用合成对话记录 CLI 和桌面端的事件名、顺序、稳定 ID、结果及覆盖范围。复现 Stop 续跑、正常完成、失败和中断，以及 Session 启动、恢复、授权结果可见性、子 agent 启停与会话结束。
- 验证独立身份、受限工具与明确的网络出口能否在目标 Windows 环境落地。选择能实际强制边界的运行器，再配置真实会话。
- 将结果记入 `docs/design/codex-project-memory.md`。验收需要给出每个触发点的事件与去重依据、无法观测的情况，以及允许和拒绝访问的实际结果。对缺少终态或关联 ID 的事件保留采集诊断。

## 2. 定义契约与离线回放

- 在 `harness/memory/schemas/` 定义 `event.schema.json`、`candidate.schema.json`、`review.schema.json` 和 `memory.schema.json`。候选涵盖 Turn 与 Session。审核结果绑定候选哈希、评测报告与动作。记忆契约涵盖项目作用、语义版本、修订和生命周期事件。
- 在 `harness/memory/tests/replay-tests.ps1` 先写回放断言，再实现事件归并与四类基础检验。用合成样例验证已有改动的工作区、代码写入后回退、语法诊断、删除与重命名、格式正确但证据无效、权限结论未知、重复投递和并发 Session 状态更新。
- 验收要求同一触发事件重放后候选身份一致，四类检查结果能够定位到证据，指标分子、分母和未知数量可重算。

## 3. 接入生成与审核运行环境

- 在 `.agents/agents/memory-candidate-generator.md` 和 `.agents/agents/memory-reviewer.md` 写明职责、输入和输出。生成端执行重复、价值、污染和语义筛查。审核端读取完整相关会话并执行契约验证、证据核对及评测。
- 将身份与输入限制交给 `harness/memory/runtime/` 下的运行入口执行。生成端仅接收局部证据及筛选后的已批准记忆。审核端通过受限入口只读访问证据和评测。两者使用独立工作目录、临时目录和可用工具，正式记忆写入权只授予写入器。
- 在 `harness/memory/tests/isolation-tests.ps1` 验证正向权限及被拒绝的访问。覆盖完整 transcript、隐藏集、审核日志、正式库、共享临时目录、环境变量、子进程和未授权网络出口。验证生成端不能伪造审核来源。
- 定义两套正式评测的加载接口，记录评测集标识、版本、结果及失败类别。正式模式缺集时返回待评测。合成评测入口只使用隔离测试库，路径配置和环境标识均需校验。

## 4. 实现人工复核、入库与生命周期

- 在 `harness/memory/Render-MemoryReview.ps1` 从版本化 JSON 生成 Markdown。展示候选摘要、证据索引、各项指标及覆盖情况、基础检查、两套评测状态、项目作用、拟执行动作和记忆前后差异。为隐藏集保留授权视图，生成端无法读取复核产物中的隐藏信息。
- 在 `harness/memory/tests/review-gate-tests.ps1` 验证待评测、拒绝、超时、篡改、并发写入和重试。写入器校验受信来源、候选哈希、两套正式评测结果和目标修订。人工复核可发起复评。复评与正常评测使用同一入库门槛。
- 在 `harness/memory/tests/lifecycle-tests.ps1` 验证附加、纠错更新、新语义版本和逻辑删除。验证过期与待复核状态停止默认引用，替代只影响对应范围，重评可恢复有效状态。每次变更保留触发依据和行动审计。后续生成只取得当前相关且有效的已批准版本。
- 验收要求人工能凭复核单查到来源事件，复算代表性指标，理解动作及其项目作用。若目标记忆已变更，写入器停止并交回复评。

## 5. 接入 Hook 并灰度

- 新增 `harness/hooks/codex-memory-hook.ps1`，按第一步实测结果与 `.codex/hooks.json` 集成。Hook 负责投递事件并保留原 stdout 协议。使用后台任务完成候选生成和评测，防止等待评测影响 Turn 结束。若 Hook 提供的是停止尝试，等终态确认后再投递候选任务。
- 回归验证现有 Stop Hook 的失败阻断和输出。隔离测试先验证完整流程，然后在本地启用的真实会话确认 Hook 投递、人工复核输出及正式集缺席时的待评测状态。
- 停用记忆 Hook 即可停止新采集。保留待评测候选及复核记录。正式集提供后，在保持候选版本和证据绑定的前提下补跑原候选。

## 实施验证命令

新增测试文件后，从仓库根目录逐项运行。正式评测另在用户提供数据后执行。

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File harness/memory/tests/replay-tests.ps1
powershell -NoProfile -ExecutionPolicy Bypass -File harness/memory/tests/isolation-tests.ps1
powershell -NoProfile -ExecutionPolicy Bypass -File harness/memory/tests/review-gate-tests.ps1
powershell -NoProfile -ExecutionPolicy Bypass -File harness/memory/tests/lifecycle-tests.ps1
powershell -NoProfile -ExecutionPolicy Bypass -File harness/hooks/tests/hook-failure-output-tests.ps1
git diff --check
```

按项目 [Harness 演进规则](../harness/harness-evolution.md) 补充 Codex 配置检查、人工桌面回归和实施 episode。需要在实现时根据实测定下的事项包括运行器、正式存储和保留期。每笔人工签批是否强制由用户后续决定。
