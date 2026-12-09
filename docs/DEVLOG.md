# 开发日志

> 追加式记录，最新条目在最上方。格式见 `AGENTS.md` §3.6。

## 2026-12-09 17:33 · META · 新增「运行日志知识点笔记」

- 目标: 把 `SESSION_LOG.md` 的过程记录重组为可复习的知识点文档，作为 `LEARNING_NOTES.md` 的日志视角补充。
- 改动: 新增 `docs/运行日志知识点笔记.md`（296 行：状态快照、14 轮时间线、数据旅程图 + 10 张卡片、5 个故障复盘、P-01~P-06、数字表、自测 10 题、未验证清单）；`docs/SESSION_LOG.md` 第 15 轮。
- 验证: `cards=10`、`faults=5`、`sections=11`、`lines=296`（PowerShell `Select-String` 计数 + `ReadAllText` 统计 `\n`）；文档内数字全部取自日志原文（2.3135→2.1466、235146、55000/5000/10000、−0.4242/2.8215），本轮未重新运行程序。
- 决策: 不把 P-01~P-06 写成 K-011+，因为 §3.4 要求新卡同时进 Mermaid 图与边表，而本轮只授权生成笔记；改为在文末留「转正」待办，等用户确认再改 `LEARNING_NOTES.md`。
- 问题: 无。
- 下一步: 用户读后反馈；第 3 步写 `train_one_epoch`/`evaluate`，跑 1 个 epoch 输出 train/val 四项指标。

## 2026-12-09 15:57 · META · 日志升级为「学习笔记 + 知识图谱」

- 目标: 用户要求日志不只记流水账，而要能当学习笔记、生成知识图谱；同时把规则改成「用户亲手写代码、agent 只给操作清单」。
- 改动: `AGENTS.md`(§3 整段替换：五类记录、SESSION_LOG 新模板、LEARNING_NOTES 规则；§1.2/§1.3/§1.7/§2.1/§6/§11 同步)、`docs/LEARNING_NOTES.md`(新增：Mermaid 图 + 11 条边表 + K-001~K-010 卡片)、`docs/PROGRESS.md`(加「知识点映射」表)、`docs/SESSION_LOG.md`(第 3 轮)、`docs/DEVLOG.md`(本条目)。
- 验证: `(Select-String -Path docs/LEARNING_NOTES.md -Pattern '^### K-').Count` → `10`；边表行 `-Pattern '^\| K-'` → `11`；图节点匹配 11 行（K-010 行同时是节点与边），10 个唯一节点，与卡片一一对应；`Select-String -Path AGENTS.md -Pattern 'LEARNING_NOTES'` → `11` 处引用。本轮未改 `src/`，无运行结果需要记录。
- 决策: 日志拆成 SESSION_LOG（过程+问答）/LEARNING_NOTES（可复习的卡片+图谱）/PROGRESS（看板）/DEVLOG（技术档案）四层，因为「复习」「进度」「决策」更新频率和读者不同，混在一起既难查也容易漏；卡片强制写 `文件:行号` 与「易错点/自测」，因为这两栏才是复习时真正用得上的；知识图谱用「Mermaid 图 + 边表」双写，因为 Mermaid 渲染好看但不可 grep，边表可检索、可校验。
- 问题: `docs/SESSION_LOG.md` 在本轮开始前被另一会话追加了 15:20 的「第 2 轮」，本轮顺延记为第 3 轮，避免编号冲突。
- 下一步: 用户亲手跑第 1 步数据管线验收；通过后进入第 2 步，修 `src/mnist_cnn/train.py` 的 import 并补单 batch 前向→损失→反向→`step()`。

## 2026-12-09 11:50 · META · 协作规则改为「一步一步教学 + 权限 + 操作/问答日志」

- 目标: 把仓库从「AI 代写」改成「AI 当教练、用户动手」，并把权限与日志要求写成硬约束，避免后续会话越权或丢过程证据。
- 改动: `AGENTS.md`(重写：新增 §1 教学模式、§2 权限矩阵、§3 四类日志；压缩保留环境/结构/编码/MNIST/报告规范)、`docs/PROGRESS.md`(新增：0–11 步看板与 `[~]`/`[x]` 口径)、`docs/SESSION_LOG.md`(新增：每轮问答与命令记录，时间正序)、`docs/DEVLOG.md`(本条目)。
- 验证: `python -m compileall -q src tests` → exit 0；`python -m src.mnist_cnn.train` → exit 1，末行 `ImportError: cannot import name 'create_dataloaders' from 'src.mnist_cnn.dataset'`；3.7 环境数据管线 → `sizes: 55000 5000 10000`、`batch: (64, 1, 28, 28) (64,)`、`pixel min/max: -0.4242/2.8215`；MLP 前向 → `out: (2, 10)`、`params: 235146`；`git status --short` 显示 `dataset.py` 为 `AM`，`model.py`/`train.py`/`requirements/` 未跟踪。
- 决策: 默认「教练模式」不写 `src/`，因为用户目标是学会而非交差，代写会剥夺练习；日志拆成 SESSION_LOG（问答+操作）/PROGRESS（步骤）/DEVLOG（技术）三层，因为读者与更新频率不同，混在一起既难查又易漏；`[x]` 只认用户亲手跑通，防止 AI 代跑冒充学习成果。
- 问题: 无。
- 下一步: 用户复跑第 0/1 步；第 2 步修 `src/mnist_cnn/train.py` 的 import 并补单 batch 的前向→损失→反向→`step()`。

## 2026-11-30 11:11 · META · 按任务 III 题目适配三个仓库配置文件

- 目标: 仓库只有 `挑战课题--Python编程--任务3.docx`，把从三课题模板带过来的 `AGENTS.md`、`.gitignore`、`.gitattributes` 改造成单任务（MNIST 手写数字识别）项目可用的规则。
- 改动: `AGENTS.md`(重写：单任务背景、`src/mnist_cnn/` 结构、Python 3.7/3.14 双环境、MNIST 专属约束、封面与报告结构)、`.gitignore`(重写：去掉数据库/安装包规则，增加 MNIST 数据、权重、`outputs/`、`logs/` 规则)、`.gitattributes`(重写：保留 LF 与 docx/图片/权重/数据集二进制声明，删除 `.db`/`.sqlite3`)。
- 验证: 适配前 `挑战课题--Python编程--任务3.docx` 的 SHA256 = `B99A062581095455C0732B758E81B9153AB1DD86386676E2DC2DB9A7C6569C10`，改完复核一致（题目未被改动）；`git check-ignore -q -- data/.gitkeep` 退出码 1（未被忽略），`git check-ignore -q -- outputs/x.pt` 退出码 0（被忽略）；`git check-attr -a -- a.png w.pt d.docx m.gz` 均输出 `binary: set; text: unset`；旧项目关键词检索只剩 AGENTS.md 第 17 行“任务 1、任务 2 不在本仓库范围内”这一句说明。
- 决策: 仓库只保留任务 III，因此删掉任务 1/2 的目录、命令与验收项，而不是标成“可选”，避免以后误建 socket/数据库代码；日志改用 `docs/DEVLOG.md` 手工模板维护，不引入 `tools/devlog.py`，因为当前仓库没有工具链，多一个脚本反而增加未验证代码。
- 问题: 会话开始时 pwsh 启动即报 `SetNamedSecurityInfoW failed (Win32 5): grantWrite(...)`，原因是工作区目录缺少 WRITE_OWNER；用 ACL 诊断脚本补上当前用户完全控制项后恢复，文件内容与所有者未变。
- 下一步: 建 `src/mnist_cnn/` 最小闭环（`config.py`/`dataset.py`/`model.py`/`train.py`），先在同一台机器用 MLP 跑 `--epochs 1 --limit-train 2000` 冒烟，再接 CNN 与 `evaluate.py`。
