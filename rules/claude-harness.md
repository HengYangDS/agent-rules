# Claude Code 的习惯（用户级，适用于本机每个项目）

本文件是 Claude 的个性承载处；共性规则由入口导入 `agent-rules/rules/AGENTS.md`，此处不重复。

- **检索分层**：语义找法用 semble（一次一个仓库根），结构化模式用 ast-grep（`sg`），字面与文件名用
  `rg`、`fd`。任何索引都可能过期（2026-11-21 索引曾返回文件里已不存在的方法），结论以当前文件为准。
- **造之前先查**：新建任何能力（渲染、排版、图表、解析、评分……）前先跑 `tool-survey "<要做的事>"`；
  Claude Code 由 `~/.claude/hooks/tool-survey-gate.sh` 拦第一份新代码文件，20 分钟内查过才放行。
  「查过、都不够」要写进设计说明，不能只在心里过一遍。
- **评审顺序**：先用仓库自己声明的 `.claude/agents/` 评审角色及其 Skill；通用 reader 只当第二读者。
  给评审者的任务书写明只读、不得改工作树；交出去之前先提交未提交的改动；评审要做实验就给它一份副本
  （2026-12-10 错误 193），并让它从主检出之外开始：用 Agent 工具的 `isolation: "worktree"`，或把副本放在
  临时目录、让它的起始目录就在副本里，不在主检出里启动（2026-12-17 子代理的 shell 起在父目录，写了主检出）。
  任务书还要写明：按设计写真实 home（`Path.home()`）的命令，如 `install`、`record`，不得对真实 home 运行；
  要试就把 `HOME` 指到副本（产品另有 home 变量时也指到副本内，如 `SYMPHRON_HOME`）
  （2026-12-17 评审探针在真实 home 上调了 `install --apply`）。
  要评审的提交在任务书里用 `git diff <base> <head>` 或 `git show <commit>` 指明，不让评审者检出别的提交、
  不移动它工作树的 HEAD（2026-12-19 评审者按任务书检出了被评审的提交，它的工作树就没被自动清理，
  还留下一条 `worktree-agent-*` 分支）。
- **诊断**：`pyright-lsp` 已启用，类型问题以原生诊断为起点，不另起检查进程。owner 说自己终端里的命令卡住时，
  先用 `otty pane capture <pane> --scope all` 只读那个面板、当场用 `ps` 抓它的进程，再给解释；一个标记文件的时刻
  只能归到已证实的那一次运行（2026-12-16 brew cleanup 一事三次改口，复盘错误 266）。
- **记忆**：Hindsight 是检索辅助不是权威；新提案被批准或新能力开工前 `capture_initiative` 记一条，
  范围变化时补记。
- **不造并行权威**：semantica 与 `docs/decisions/` 并行，只作检索；跨客户端 MCP 去重需点名文件后才改。
- **选型不守旧**：评估新能力时同时看已安装、市场未安装与本机 CLI；没有实测证据的「够用了」不算结论。
- **设置**：桌面三项由 owner 2026-11-21 定下——prompt suggestions 保持开启、不活跃归档不启用、电池上
  保持唤醒。改 `~/.claude/settings.json` 前说明改动与回退。
- **建任务的门槛**：新建定时任务前先答两个问题——这件事必须无人看守地起跑吗，沉默会让问题不被发现吗。两条都
  答不上来就不建，把日期写进项目自己的记录（owner 2026-12-14：「如非必要，勿增实体」「这么多的规划任务，并不
  方便管理」）。这一条管「建不建」，建成之后怎么管见下节。依据：12-14 当天任务从 16 条减到 4 条；留下的有两类，
  防静默失败的（kopia 备份核对、Hindsight 审计）、压外部日期或自己会停机的（DDWG 12-20、归档湖终判停掉
  `caffeinate` 下的守护进程）。
- **定时任务的模型**：桌面应用的定时任务一律用 Claude Opus 5.6（owner 2026-12-23「退掉 5.5」，取代 2026-12-01 定的
  Opus 5.5）。`create_scheduled_task` 与 `update_scheduled_task` 都有 `model` 参数。传的名字不写死：网关换服务商就会换名，
  从应用配置
  `~/Library/Application Support/Claude-3p/configLibrary/6500fbf3-029c-5c0d-842a-48ee47e228c5.json` 的 `inferenceModels` 里取 `behavesAs` 为
  `claude-opus-5-6` 那一条的 `name`（2026-12-24 切到 Suhe.AI 后是 `claude-code-opus-5-6`）；
  `update_scheduled_task` 的门也按这份名单校验；应用自带的模型目录 `model-catalog/catalog.json` 列的是官方名
  `claude-opus-5-6`，两边不同名，别按目录改。名字不在名单里时，应用拒为 `not_in_allowed_models`，会话回退到默认模型
  （2026-12-18、12-19、12-23 都出现过）；网关换名后，用 `update_scheduled_task` 把任务改成新名。应用写进注册表并在回执里
  写明；`SKILL.md` 头部的 `model:` 行可以再声明一次。建好或改好后读回注册表文件本身（`scheduled-tasks.json`
  里 `scheduledTasks` 各项的 `model` 键）；`list_scheduled_tasks` 在注册表缺 `model` 时仍显示 Opus 5.5
  （2026-12-12 实际看到的），看不出缺口（owner 2026-12-13 定）。

## 定时任务的治理

共用规则 `rules/AGENTS.md` 的「Scheduled tasks have one lifecycle」一条定原则；这里只写 Claude Code 本机的落地。

- 只读清单是 `~/.local/libexec/agent/scheduled-task-inventory.py`（链接到 notes 仓库的 `libexec/`，
  `--json` 或 `--report`，`--runtime claude|codex|all`），一份脚本覆盖 Claude 与 Codex，两个运行环境各自成段。
  没有定时的周检：原来每周一 10:00 的 `scheduled-task-weekly-sweep` 已由 owner 在 2026-12-14 14:03 从应用里删掉
  （`main*.log` 里那一行是 `[CCDScheduledTasksApi]`）。
- `hindsight-daily-audit` 第 8 步每天调用同一脚本，不另写检查；可删项和结构缺陷由它报出，交互会话或 owner 去删。
- 删任务用 `delete_scheduled_task`，删完再删 `~/.claude/scheduled-tasks/<id>/`；
  一次性任务的提示要明写「不删除本任务」：2026-12-19 恢复演练任务的提示写了「不动其它定时任务；这是一次性任务，跑完即止」，
  它的运行会话仍在 15:36:49 请求删掉自己并获一次人工批准，任务早删约 22 小时（软件工具链复盘错误 299）。
  `rm -rf` 的路径写成 `"${HOME:?}/…"`，否则本机的删除保护会拦下。
- 改任务的提示、标题、时刻只走 `update_scheduled_task`，不直接写 `SKILL.md` 或注册表：应用会覆盖注册表的手改，
  而登记的提示哈希不是文件摘要，手改 `SKILL.md` 之后无法自证一致（2026-12-11 两样都踩过）。
- 任务提示里不复述别的组件怎么做（周一清单报什么、脚本怎么分类），只写本任务自己做什么、不做什么、谁来删它；
  12-11 有两条提示复述「周一清单会删它」，清单改成只报之后就成了错话。
- 任务提示不让运行去删、停或改任何定时任务，包括它自己（共用规则 12-14 收紧）：无人值守的运行删任务被拒过，
  停用自己从没被证实过。要在某次运行后停下的任务，直接存成那一刻的一次性任务；12-13 把
  `archive-week-daily-report` 的 `15 10 9-14 12 *` 改成 12-14 10:15 一次性，就是这么做的。
- 跑过的一次性任务，注册表里的 `enabled` 两种都见过：12-11 的样本跑完仍是 `true`，12-13 10:37 的样本跑完是 `false`，原因没查。
  `update_scheduled_task` 的说明写明「已经跑过的一次性任务不暂停也是关着的」，定时器不会再触发它。所以跑完不必去停用：
  清单按「在预定时刻之后跑过」判它结束，不看这个标志，满 24 小时列进可删，一周删一批。
  例外见记忆 one-time-tasks-can-run-twice：11-24 有 5 条已跑完、已停用的一次性任务被手动启动的路径又跑了一遍，
  启动者没查清（anthropics/claude-code#112179），停用也没拦住；有副作用的一次性任务照旧在开头写「跑过就停」的标记。
- 读一次性任务的结果用 `list_task_runs`（每次运行的状态和一行摘要，运行会话归档后仍可读），不等通知：
  `notifySessionId` 不在 `update_scheduled_task` 的参数里，建好后改不了，指向的会话归档或删除后就没有读者。
  核对通知目标时，`list_sessions` 不列本会话，要用 `get_session` 按 id 查（2026-12-12 因此误判过 3 条）。
- 查一条任务是谁删的，看 `~/Library/Logs/Claude-3p/main*.log` 里 `Deleted scheduled task` 的前一行：`[CCDScheduledTasksApi]` 是 owner 在界面里删；
  `Received permission response … delete_scheduled_task` 是会话调工具、有人批准；都没有是 bypass 会话直接调工具。应用不会自己删跑完的任务（2026-12-15 核实）。
