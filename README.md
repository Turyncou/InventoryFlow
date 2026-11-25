# InventoryFlow

InventoryFlow 是一个面向真实业务场景的库存订单一致性系统，用于管理商品库存、订单创建、支付确认、订单取消和库存流水追踪。

项目重点验证高并发、高可用场景下的业务正确性：防止库存超卖、重复扣减、订单状态不一致和支付回调重复生效，并通过完整的库存流水支持排障、审计和恢复。

## 当前能力

- 商品与库存基础管理
- 创建订单时原子冻结库存
- 支付确认幂等扣减库存
- 取消订单并释放库存
- 库存流水可追溯
- 高并发、高可用测试与验证规范
- 项目级 Codex harness：启动上下文、角色 agent、技能、hooks、MR 和自学习流程

完整的功能导航保存在 [`docs/stable/project-capability-catalog.md`](docs/stable/project-capability-catalog.md)，当前交接状态见 [`docs/plans/development-progress.md`](docs/plans/development-progress.md)。

## 当前 Release 快照

当前发布基线为 `release/0.1.0`。本版本已包含库存、订单、支付、取消与
流水闭环，React/Vite 操作台，生产等价 PostgreSQL 并发验证，Docker 可移植
运行，多实例流量治理，API 认证与角色授权基线，以及面向高并发高可用目标
的本地验证工具。

本项目仍是可验证的试验性生产基线，不宣称已经具备真实生产环境的容量。
TLS、外部身份系统、密钥轮换、备份恢复、监控告警和云环境容量证据仍需由
部署环境补齐。版本能力和测试证据以 [`docs/stable/project-capability-catalog.md`](docs/stable/project-capability-catalog.md)
与 [`docs/plans/development-progress.md`](docs/plans/development-progress.md) 为准。

在受信任的 Codex 工作树中，可以用 `python -B -m harness.memory.cli enable --scope project`
启用项目记忆。启用后记录 Session 状态，Turn 结束时自动尝试生成候选，已批准记忆按需查询。
真实候选通过评测和独立审核后才可入库。隐藏评测待提供，自动生成目前主要使用 Hook 元数据。
操作说明见 [项目记忆](harness/memory/README.md)。

## 仓库结构

```text
app/                    Spring Boot Java 应用与测试
docs/stable/            架构、边界、数据流和功能导航
docs/standards/         Java、测试、CI、审查与工作规范
docs/design/            功能设计、进度、验收和发布记录
docs/plans/             当前迭代、待办和需求分析
docs/guide/             可视化项目引导页
.agents/agents/         需求、开发、测试、验收和 MR 角色
.agents/skills/         项目级技能与领域技能
.codex/                 项目级配置、规则和 hooks
.githooks/              Git 提交与推送门禁
episodes/               重要工作过程与自学习记录
```

## 开发入口

在 Codex 对话中使用项目级技能：

```text
$explore-and-start-development
$start-requirement-development <已明确的需求>
$continue-project-work
```

探索入口会自动读取 [`docs/stable/project-direction.md`](docs/stable/project-direction.md)，结合项目目标、已实现能力和需求价值选择下一项工作；继续入口会从上次未完成阶段恢复。项目目标可直接编辑该文件，也可以在对话中明确要求调整。官方 `/status` 命令保持不变。

## 本地启动

### 前置条件

- Java 17 或更高版本，并使用仓库内的 Maven Wrapper。
- Node.js 和 npm，用于运行 React/Vite 前端。
- Docker 仅在执行生产等价数据库测试或 k6 压测时需要。

### 启动服务端

在项目根目录打开一个终端：

```powershell
cd app
.\mvnw.cmd spring-boot:run
```

服务端默认监听 `http://localhost:18080`，健康检查地址为
`http://localhost:18080/actuator/health`。需要更换端口时，在 PowerShell 中设置
`$env:SERVER_PORT` 后再启动：

```powershell
cd app
$env:SERVER_PORT = "8080"
.\mvnw.cmd spring-boot:run
```

### 启动前端

保持服务端运行，在另一个终端执行：

```powershell
cd frontend
npm install
$env:VITE_INVENTORYFLOW_USERNAME = "operator"
$env:VITE_INVENTORYFLOW_PASSWORD = Read-Host "Local operator password"
npm run dev
```

前端默认地址为 `http://localhost:5173`。Vite 会把前端的 `/api` 请求代理到
`http://localhost:18080`。如需临时切换后端地址，可在启动前设置
`INVENTORYFLOW_API_TARGET`，无需修改源码：

```powershell
$env:INVENTORYFLOW_API_TARGET = "http://localhost:8080"
npm run dev
```

前端通过构建时的 `VITE_INVENTORYFLOW_USERNAME` 和
`VITE_INVENTORYFLOW_PASSWORD` 调用受保护的业务 API。浏览器构建会包含该
凭据，因此只适合本地模拟或受控内网；真实生产环境应由 TLS、网关或外部
身份系统替代这种浏览器内置 Basic Auth。

### 停止服务

在运行服务的终端按 `Ctrl+C`。前端和服务端应分别在独立终端运行。

### 可移植生产运行

仓库提供独立的 Docker Compose 生产基线，运行主机只需要 Docker
Compose，不需要安装 Java、Maven 或 Node.js。首次运行：

```powershell
Copy-Item .env.production.example .env.production
# 编辑 .env.production，替换数据库密码
docker compose --env-file .env.production -f deploy/compose.production.yml up -d --build
powershell -File harness/deployment/run-production-smoke.ps1
```

默认 smoke 只执行只读健康检查。若在隔离的本地生产模拟数据库上验证完整
业务链路，必须显式使用 `-RunBusinessFlow`；该流程会写入商品、订单和支付
数据，不得对真实生产数据库运行：

```powershell
powershell -File harness/deployment/run-production-smoke.ps1 -RunBusinessFlow
```

访问 `http://localhost:8080`。停止服务但保留数据库数据：

```powershell
docker compose --env-file .env.production -f deploy/compose.production.yml down
```

删除数据库数据必须显式执行 `down -v`。生产部署仍需由运维补充 TLS、
反向代理策略、密钥管理、备份恢复、日志监控和容量配置；本 Compose 文件
是可移植运行基线，不替代完整云环境上线方案。

上线前逐项执行 [`docs/standards/production-readiness-checklist.md`](docs/standards/production-readiness-checklist.md)，并保存测试与恢复证据。

## 分支与验证

功能流程为 `release/* -> feature/<任务号> -> work/<任务号>`。开发、测试和验收完成后，work 合入 feature，feature 再合入 release；已合入分支应删除。禁止 agent 向 `main` 或 `master` 推送。

在 `app/` 中运行 Maven 测试：

```powershell
app\mvnw.cmd test
```

在 `frontend/` 中运行前端检查：

```powershell
npm run typecheck
npm test
npm run build
```

服务端 API 的本地负载基线使用项目自带的 k6 Docker runner。先启动 Spring Boot，再按需执行 smoke、load 或 stress；这些档位只证明本机可重复成功，不代表生产容量：

```powershell
powershell -File harness/testing/run-server-load-test.ps1 -Profile smoke
powershell -File harness/testing/run-server-load-test.ps1 -Profile load
powershell -File harness/testing/run-server-load-test.ps1 -Profile stress
```

多实例流量治理验证使用独立的 Compose 文件和 `8081` 端口，不会替换默认
的三个生产基线容器。先准备 `.env.production`，再启动验证栈：

```powershell
docker compose -p inventoryflow-traffic --env-file .env.production -f deploy/compose.traffic-governance.yml up -d --build
powershell -File harness/testing/run-traffic-governance-test.ps1
```

该验证栈包含两个可区分的 backend 实例，检查健康实例摘除、加权流量分配、
限流和恢复。结束后由用户决定是否停止验证栈：

```powershell
docker compose -p inventoryflow-traffic --env-file .env.production -f deploy/compose.traffic-governance.yml down
```

生产等价数据库锁验证使用项目专用 PostgreSQL 容器：

```powershell
powershell -File harness/testing/run-production-db-test.ps1
```

提交前启用项目 hooks：

```powershell
git config core.hooksPath .githooks
```

每次合入 `release/*` 前必须同步检查 README、[`docs/guide/index.html`](docs/guide/index.html)、
进度文档和能力清单，确保能力、目标、命令、验证证据和 release 基线一致。
发布分支的 pre-push hook 会检查 README 与 HTML 引导页的基础标记；语义准确性
仍由 release MR 审查负责。完整规则见 [`docs/harness/release-documentation.md`](docs/harness/release-documentation.md)。
更多分支、审查、文档层次和 harness 规则从 [`AGENTS.md`](AGENTS.md) 开始。
