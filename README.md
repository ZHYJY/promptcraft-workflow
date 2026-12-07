# PromptCraft Workflow

中文 · 通用 AI 提示词编译器 · Agent Skill

把一句话需求、一份写得别扭的旧 prompt，或者一次失败的尝试，编译成**可以直接交给目标 AI 执行的任务规范**：交付物是什么、给谁看、什么算做完、能拿到哪些材料、不能越哪些线、出了错怎么补。

## 它想解决什么

日常写提示词，最容易踩三个坑：

- 只写"你是资深专家"，没写交付标准，模型只能靠猜；
- 方法堆得很满，但下游模型根本拿不到那一步需要的数据和工具；
- 没有验收条件，产出好坏全凭当场感觉，下次也无法复现。

这个 Skill 的做法是：先把需求收敛成任务契约，再按领域加载对应方法，最后只输出对结果真正有用的部分——不写角色气势，不堆术语，不为凑长度注水。

## 八种模式

按语义判定，可组合：

| 模式 | 场景 |
|---|---|
| CREATE | 默认。从新需求生成提示词 |
| REFINE | 保留有效要求，优化已有 prompt |
| DEBUG | 提示词失效后做根因诊断 |
| PORT | 跨模型 / 跨平台适配 |
| SYSTEM | 稳定系统指令与变量分离 |
| WORKFLOW | 多阶段任务、子提示词与交接规范 |
| EVAL | 建立对照评测、量规与失败案例 |
| QUICK | 短小低风险，直接给一句话提示词 |

## 三个维度

- **高度（Outcome）**：把产物名词换成受众能完成的动作或状态，给出最低验收、可量化指标和挑战目标。
- **深度（Method）**：调用该领域专家实际在用的诊断、设计、执行、检验方法，并交代前提与工具权限。
- **广度（Transfer）**：迁移真正能改善结果的相邻领域方法，比如软件回归测试 → 论文复现、用户旅程 → 课程设计、叙事节奏 → 视频分镜。写清用在哪一步、值不值。

## 17 个领域模块

渐进式加载：只读与任务相关的那一两份，不整库灌进上下文。

论文写作与学术研究 · 实证研究与计量统计 · 项目与课题申报 · 课程建设与教学设计 · 网站与软件开发 · 视频剪辑与后期 · 音乐制作与编曲混音 · 工作台/Agent 与自动化 · PPT/答辩与汇报 · 报告与公文 · 电子表格与仪表盘 · 产品设计与 UI/UX · 市场调研与商业决策 · 资料检索与证据综述 · 插画/视觉与代码动画 · 管理制度与 SOP · 通用陌生领域兜底

路由规则在 `references/router.md`，含跨域组合示例（如实证论文 = 学术写作 + 实证分析）。

## 目录结构

```
SKILL.md                          主流程：模式判定、任务契约、路由、编译、自检、输出
README.md                         本文件
SOURCES.md                        设计参考与来源
VALIDATION.md                     实际验证记录（含未验证事项）
references/
  router.md                       领域路由表与跨域示例
  compiler.md                     中高复杂度任务的编译方法
  adapters.md                     目标模型 / 平台能力适配
  optimization.md                 优化、失败诊断、迁移
  evaluation.md                   评测设计与对照实验
  transfer.md                     跨领域方法迁移
  domains/                        17 个领域模块
assets/
  intake.md                       复杂任务的需求卡
  prompt-template.md              提示词骨架
  prompt-package.schema.json      可选的结构化输出 schema
examples/three-workflows.md       3 个跨领域完整案例
evals/
  cases.json                      30 条语义回归案例（开发集 22 / 留出集 8）
  trigger-cases.json              16 条触发与不触发用例
  evals.json                      skill-creator 形式的辅助导出
  scorecard.md                    评测记录表
scripts/
  check_package.py                包完整性静态检查
  prompt_lint.py                  提示词表面结构检查
```

## 安装

装到能加载 Skill 的 AI 工具里（Claude Code、Cursor、豆包工作模式、WorkBuddy 这类支持 Agent Skills 的客户端）：把本仓库内容作为一个名为 `promptcraft-workflow` 的文件夹放进它的 skills 目录，文件夹名要和 `SKILL.md` 里的 `name` 一致；具体路径按该工具的官方说明来。入口是 `SKILL.md`，`references/` 按需加载。

普通聊天工具：若支持项目文件或附件，提供 `SKILL.md` + `references/router.md` + 与任务相关的模块文件，并明确要求遵循；如果只支持纯文本，粘贴 `SKILL.md` 和对应模块即可。不保证普通聊天环境会自动激活 Skill，也不声称已在任何具体平台完成安装。

## 使用示例

> 使用 PromptCraft，根据我的需求生成最优可执行提示词：我要做一个教师科研工作台，管理论文、课题、分析任务和截止日期。

也可以说"使用 PromptCraft，优化下面这段 prompt"或"为这个 prompt 设计一套对照评测"。

简单任务一句话就够；复杂任务可先填 `assets/intake.md`。默认只交一份完整提示词，除非你明确需要多个版本。

## 本地检查（可选）

在本目录运行：

```sh
python scripts/check_package.py
python scripts/prompt_lint.py assets/prompt-template.md
```

两个脚本都是纯静态检查：前者核对入口、引用文件、路由、schema 枚举与用例 ID 覆盖；后者只看文本表面迹象（是否有交付物、验收、边界等段落，占位符是否残留）。都只要 Python 3，不联网、不需要第三方库或密钥。

## 能力边界

这部分请照实读：

- `evals/` 里的 30 条语义回归和 16 条触发用例是**待执行测试集**，尚未在真实模型上跑完，仓库不含 A/B 结果，也不宣称任何质量提升率；
- 两个脚本只做静态结构检查，**不等于**提示词质量，更不能当成模型准确率；
- 本 Skill 不联网、不自动请求外部账号、无后台任务；没有工具权限时按能力降级，并标注待核验，不假装已执行；
- 政策、期刊要求、软件参数这类会变的信息，执行时应核对一手来源；
- 输出默认中文，可跟随用户语言切换。

## 设计参考

架构与评测原则参考了 Agent Skills 规范、Anthropic skill-creator、Sentry prompt-optimizer、JayRHa prompt-engineer 等公开资料；本包为原创中文整合，不复制其代码、文本或商标，也不代表任何官方产品。明细见 `SOURCES.md`。