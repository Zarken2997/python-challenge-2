# AGENTS.md — AI 协作规则（挑战课题 III：MNIST 手写数字识别）

> 本文件面向所有在本仓库工作的 AI 编码代理（Codex、Claude Code、DeepSeek Harness、Cursor 等），
> 人类协作者同样适用。**开工前必须完整读完**；与本文件冲突时以用户当次指令为准，
> 并在开发日志的「决策」中写明为何偏离。

## 0. 总则

先读题，再计划；小步实现，步步验证；**任何结论都必须附带可复现的命令与输出**；
每个会话结束前必须写开发日志。禁止用"应该可以""理论上没问题"代替实际运行。

## 1. 项目背景

课程《挑战课题—Python 编程》的任务 III。题目原文（**只读**）位于仓库根目录：
`挑战课题--Python编程--任务3.docx`。

**本仓库只做任务 III**；任务 1（socket 通信）、任务 2（数据库 MIS）不在本仓库范围内，
不要新建对应目录、不要保留相关脚手架代码。

| 项目 | 内容 |
| --- | --- |
| 题目 | 神经网络编程 —— 基于 PyTorch/MindSpore 的手写体数字识别/图像分类系统程序设计 |
| 数据集 | MNIST 手写数字（0–9，28×28 灰度图，60 000 训练 / 10 000 测试） |
| 框架 | PyTorch（CPU 版即可，有 GPU 条件才用 CUDA 版），鼓励 MindSpore |
| 强制要求 | 用神经网络完成 MNIST 识别，**全连接网络即可**；覆盖数据集划分与加载、网络实现、损失函数、优化器、batch size、学习率、训练与测试 |
| 加分/鼓励 | CNN、MindSpore 实现、图形界面或摄像头实时识别（非强制，做了要在报告中单列） |
| 交付物 | 可运行源码 + 设计报告（设计思路/架构/实现方案 → 运行结果截图 → 完整源代码） |

报告须包含题目 (一) 的理论要点：神经元与前向/反向传播、损失函数与优化算法、
正则化与批归一化、CNN 的卷积/池化/全连接；封面按题目模板填写
（`《挑战课题—Python编程》` / `设计报告` / `挑战课题 (III)` / 题目名称 / 班级、学号、姓名）。

## 2. 指令优先级

1. 用户当前消息
2. 本文件
3. 仓库既有代码风格与约定
4. 模型自身的默认习惯

冲突时按序服从。若为满足用户指令而违反本文件，必须在 `docs/DEVLOG.md` 的「决策」里记录违反项与原因。

## 3. 仓库结构（约定）

```text
python-challenge-2/
├─ AGENTS.md                 # 本文件：AI 协作规则
├─ README.md                 # 环境、数据准备、训练/评估命令、结果摘要
├─ .gitignore                # 忽略规则（提交前必须覆盖新增产物）
├─ .gitattributes            # 换行统一为 LF；docx/图片/权重声明为 binary
├─ 挑战课题--Python编程--任务3.docx   # 题目原文（只读，禁止改动）
├─ docs/
│  ├─ DEVLOG.md              # 开发日志（唯一真源，追加式，最新在最上）
│  ├─ DEVLOG.archive.md      # 日志归档（超过 500 行时滚动）
│  └─ reports/
│     ├─ task3-design.md     # 设计报告 Markdown 源
│     ├─ task3-design.docx   # 需要 Word 版时由 Markdown 内容生成
│     └─ assets/             # 截图与图：task3-training-curve.png、task3-confusion.png
├─ src/
│  └─ mnist_cnn/
│     ├─ __init__.py
│     ├─ config.py           # 超参与默认值（唯一配置来源，避免魔法数字散落）
│     ├─ dataset.py          # MNIST 下载/加载/归一化/训练验证划分
│     ├─ model.py            # MLP 与 CNN 两个网络，build_model(name)
│     ├─ train.py            # 训练循环：每 epoch loss/acc、保存 state_dict 与历史
│     ├─ evaluate.py         # 测试集准确率、分类别指标、混淆矩阵、错例图
│     └─ predict.py          # 单张/批量图片推理，供演示与报告截图
├─ tests/                    # test_*.py，与被测模块同名
├─ tools/                    # 临时工具脚本（如 Markdown→docx 报告生成），用完可删
├─ requirements/
│  └─ task3.txt              # 依赖锁定（torch / torchvision 版本）
├─ data/                     # MNIST 原始与解压数据（不入库，保留 .gitkeep）
├─ outputs/                  # 权重、曲线、混淆矩阵、错例图（不入库）
└─ logs/                     # 运行日志（不入库）
```

命名：目录与模块 `snake_case`，类 `PascalCase`，常量 `UPPER_CASE`，测试文件 `test_<模块>.py`。
不要新建与上述结构平行的杂项目录；临时文件放 `logs/` 或系统临时目录，用完即删。

命令统一从仓库根目录用 `-m` 运行（`src/` 按 PEP 420 命名空间包处理，不需要 `src/__init__.py`），例如
`python -m src.mnist_cnn.train --epochs 1`。

## 4. 硬性约束

### 4.1 必须做到

- 改代码前先读题目 docx 与相关源码；需求有歧义先问，不猜。
- **双环境可运行**（本机实测，提交前两套都要验证）：
  - `C:\Users\Lenovo\Anaconda3\python.exe`：Python 3.7.0 + torch 1.12.1+cpu + torchvision 0.13.1+cpu；
  - `C:\Users\Lenovo\AppData\Local\Python\pythoncore-3.14-64\python.exe`：Python 3.14.3 +
    torch 2.14.1+cpu + torchvision 0.29.1+cpu。
  - 源码保持 **Python 3.7 语法**：每个模块以 `from __future__ import annotations` 开头；
    禁用赋值表达式 `:=`、`dataclass(slots=True)`、`match` 语句、`str.removeprefix/removesuffix`、
    `dict1 | dict2`、运行时求值的 `X | Y` 类型注解等 3.8+ 语法；只用两版 torch 都有的 API。
- 默认 `--device cpu`；只有 `torch.cuda.is_available()` 为真时才允许 `--device cuda`，且不得假设本机有 GPU。
- 数据集：首次运行允许 `torchvision.datasets.MNIST(download=True)` 自动下载（约 11 MB）到 `data/`；
  离线时说明把 4 个原始文件放入 `data/MNIST/raw/` 的做法，禁止把数据集提交进仓库。
- 固定随机种子 **42**（`random`、`numpy`、`torch`、DataLoader 的 `generator`），并在日志与报告中写明。
- 训练必须支持小样本冒烟参数（`--limit-train` / `--limit-test` 或等价参数），
  CPU 上 1 分钟内跑完一轮，用于验证数据管线与指标输出。
- 权重只保存 `model.state_dict()` 到 `outputs/`；文件名含模型名与关键超参摘要，评估脚本用
  `load_state_dict` 加载。
- 每完成一个可验证单元，就运行对应命令或测试，并把**原始命令 + 关键输出**写进开发日志。
- 第三方依赖写进 `requirements/task3.txt` 并锁定版本；能用标准库就用标准库，不引入"玩具依赖"。
- 提交前跑通 `python -m compileall -q src tests` 与 `python -m unittest discover -s tests`。

### 4.2 绝对禁止

- 禁止修改、重命名、覆盖仓库根目录的原始题目 `挑战课题--Python编程--任务3.docx`；`~$` 开头的 Word 锁文件一律不入库。
- 禁止编造运行结果、准确率、损失曲线、混淆矩阵、截图或"测试已通过"的结论；没跑过就写"未验证"。
- 禁止用测试集调参，或只报告最好一轮：报告中的指标必须来自日志里可复现的最后一次完整训练。
- 禁止把数据集、模型权重、运行日志（`data/`、`outputs/`、`logs/`、`*.pt`）提交进仓库。
- 禁止用 `torch.save(model)` 保存整个模型对象：跨 torch 1.12/2.x 与不同代码版本都不可靠，只存 `state_dict`。
- 禁止未经用户同意安装/升级依赖或下载大数据集（MNIST 首次自动下载除外）。
- 禁止提交密钥、令牌、`.env`、真实姓名学号等个人信息，或真实用户数据。
- 禁止删除或移动用户已有文件（docx、截图、数据）；禁止在仓库目录之外创建或删除文件。
- 禁止 `except: pass`、裸 `except` 吞异常；禁止提交调试残留（`print("debug")`、一次性脚本、注释掉的旧实现）。
- 禁止替用户伪造个人心得、实验环境或成绩；报告中的 AI 参与情况必须如实声明。

## 5. 编码规范

- PEP 8，缩进 4 空格，行宽 ≤ 100（表格/长 URL 例外）。
- 路径统一用 `pathlib.Path`，不字符串拼接 `\`，保证跨平台。
- 命令行参数用 `argparse`；超参集中在 `config.py` 的 dataclass，默认值只写一处。
- 训练/评估过程用 `logging` 记录（同时写 `logs/train-*.log`）；用户可见交互才用 `print`。
- 异常处理捕获具体类型；对外失败给出可操作提示（例如数据缺失时提示怎么放文件）。
- 单一职责：一个模块一件事；函数超过约 50 行或嵌套超过 3 层就拆分。
- 注释解释"为什么"而非"做了什么"；不留大段被注释掉的旧代码（用 git 保存历史）。
- 测试放 `tests/`，优先标准库 `unittest`；测试不下载数据、不训练完整模型，用随机张量或小样本。

## 6. 工作流程

1. **读题**：打开任务 docx，列出强制要求与加分项，形成验收清单。
2. **计划**：给出文件级实现计划，写入开发日志「目标/下一步」。
3. **实现**：先跑通最小闭环（MNIST 加载 → MLP 训练 1 epoch → 评估输出准确率），再补 CNN、图表与推理演示。
4. **验证**：运行命令或测试，记录真实输出；失败就修，不隐瞒。
5. **写日志**：更新 `docs/DEVLOG.md`，按 §7.3 模板自查。
6. **汇报**：说明改了什么、如何验证、还剩什么未完成、有哪些已知限制。

### 定义完成（DoD）

- [ ] `python -m src.mnist_cnn.train --model mlp --epochs 1 --limit-train 2000` 在 CPU 上实际跑通
- [ ] `python -m unittest discover -s tests` 通过，或给出可复现的手动验证记录（命令 + 输出）
- [ ] 测试集准确率、混淆矩阵、错例图由 `evaluate.py` 真实产出，报告数字与 `outputs/metrics.json` 一致
- [ ] 本轮开发日志已写，字段完整、时间倒序、无 `TODO`
- [ ] 报告材料（架构说明、超参表、训练曲线、运行截图）已产出到 `docs/reports/`
- [ ] 无新增未声明依赖；新增产物已被 `.gitignore` 覆盖，新增二进制类型已写入 `.gitattributes`

## 7. 开发日志（强制）

日志是本项目的**过程证据**，用于复盘、写报告和向老师说明实现过程；它比聊天记录更可信，
因此规则必须遵守。

### 7.1 唯一真源

- 文件：`docs/DEVLOG.md`，Markdown，**最新条目在最上方**，追加式。
- 不得删改历史条目；发现写错就新增一条「更正」条目说明。
- 任务编号：`T3` 任务 III / `META` 仓库维护 / `T0` 脚手架（如需）。

### 7.2 何时必须写

- 任务开始，写下目标与计划；
- 每完成一个可验证单元（一个模块、一个功能、一次重构）；
- 做出影响架构、依赖、接口、数据格式的决策时；
- 遇到阻塞、失败尝试、回滚、方案变更时；
- **每个会话结束前**（无论是否完成，都要留痕）。

### 7.3 条目模板（复制即用）

```markdown
## 2026-11-30 11:30 · T3 · 数据集加载与 MLP 基线
- 目标: 跑通 MNIST 下载、划分与一轮训练，得到可复现的基线准确率
- 改动: `src/mnist_cnn/dataset.py`(新增)、`src/mnist_cnn/model.py`(新增)、`src/mnist_cnn/train.py`(新增)
- 验证: `python -m src.mnist_cnn.train --model mlp --epochs 1 --limit-train 2000` → 末行 `val_acc=<实测值>`；`python -m unittest discover -s tests` → `<实测> passed`
- 决策: 先 MLP 后 CNN，因为题目只强制全连接，先把数据管线和指标跑通再加卷积
- 问题: 无
- 下一步: 补 CNN 与混淆矩阵评估
```

字段规则：

- `目标`、`改动`、`验证`、`下一步` **必填**，不允许空值或 `TODO`；
- `验证` 必须包含可复制执行的命令与关键输出/结论，不能只写"测试通过"；
- `决策` 写"选 A 不选 B，因为 C"，理由不可省略；
- `问题` 写现象 + 已采取动作，没有就写「无」；
- 单条 10–30 行，只放结论与证据。

### 7.4 维护与自查

手工按模板追加，提交前逐项核对：

```bash
python -c "import pathlib;t=pathlib.Path('docs/DEVLOG.md').read_text(encoding='utf-8');print('TODO' in t, t.count('## 20'))"
```

输出中 `TODO` 必须为 `False`；再人工确认时间格式 `YYYY-MM-DD HH:MM`、任务编号合法、条目时间倒序。

### 7.5 禁止事项

- 不写没有验证证据的"已完成"；不把日志当草稿纸；
- 不粘贴超过 15 行的原始日志（训练日志、traceback），改为摘要 + 日志文件路径；
- 不用日志记录密码、密钥、个人隐私。

### 7.6 归档

`docs/DEVLOG.md` 超过 500 行时，把最旧的一半条目整体移到 `docs/DEVLOG.archive.md` 顶部，
并在 DEVLOG 末尾保留一行「更早记录见 `docs/DEVLOG.archive.md`」。归档同样不得改写内容。

## 8. Git 规范

- 一次提交只做一件事；消息格式：`<type>(<scope>): <中文摘要>`。
  - type：`feat` / `fix` / `docs` / `test` / `refactor` / `chore` / `perf` / `build`
  - scope：`task3` / `repo` / `docs` / `deps`
  - 例：`feat(task3): 增加 CNN 模型与混淆矩阵评估`
- 提交前 `git status` 自查；不用 `git add .` 盲加，逐文件确认。
- 单文件 > 20 MB 不入库；数据集、权重、日志一律忽略。
- 新增二进制或大文件类型（`.docx`、`.png`、`.pt` 等）时，同步在 `.gitattributes` 中声明为 `binary`。
- 不主动 `push`，除非用户明确要求；永不 force push。
- 涉及题目 docx 的提交必须显式说明原因（原则上不应存在）。

## 9. 任务专属约束（MNIST / PyTorch）

### 9.1 数据

- 用 `torchvision.datasets.MNIST(root=..., train=True/False, download=True, transform=...)` 加载；
  归一化使用 MNIST 全局均值 `0.1307`、标准差 `0.3081`，在 `dataset.py` 顶部定义为常量并注释来历。
- 官方 60 000 训练 / 10 000 测试；从训练集固定切出 5 000 张做验证
  （`torch.utils.data.random_split` + `torch.Generator().manual_seed(42)`）。
  测试集只在最终评估使用，不参与调参。
- `DataLoader`：训练 `shuffle=True`；`num_workers=0`（Windows + Python 3.7 最稳）；
  CPU 训练时 `pin_memory=False`。

### 9.2 模型

- `model.py` 暴露 `build_model(name: str) -> nn.Module`，至少支持两个名字：
  - `mlp`（满足强制要求）：`784→256→128→10`，ReLU，Dropout 0.2；
  - `cnn`（加分项）：`Conv(1→32, 3×3, padding=1)+ReLU+MaxPool2` →
    `Conv(32→64, 3×3, padding=1)+ReLU+MaxPool2` → `Flatten(64×7×7)`
    → `Linear(→128)+ReLU+Dropout(0.5)` → `Linear(128→10)`。
- 训练开始时打印可训练参数量（`sum(p.numel() for p in model.parameters())`），写入日志与报告。

### 9.3 训练

- 损失函数 `nn.CrossEntropyLoss()`；默认优化器 `Adam(lr=1e-3)`；默认 `batch_size=64`、`epochs=10`。
- 每个 epoch 输出一行：`epoch, train_loss, train_acc, val_loss, val_acc`，
  同时写入 `outputs/history-<model>.json` 供画曲线。
- 按验证集准确率保存最佳 `state_dict` 到 `outputs/mnist-<model>.pt`；
  报告中的测试准确率必须来自对该权重执行的一次 `evaluate.py` 评估，
  不得把训练过程中的验证集峰值当作测试准确率。
- 若加学习率调度、权重衰减等，必须在报告超参表中列出，不能只写在代码里。

### 9.4 评估与可视化

- `evaluate.py` 必须输出：测试集整体准确率、每个数字（0–9）的准确率、混淆矩阵
  （`outputs/confusion-<model>.png` 与同名 `.json`）、至少 16 张错例拼图（`outputs/errors-<model>.png`）。
- 报告中的准确率保留 4 位小数（如 `0.98xx`），并与 `outputs/metrics-<model>.json` 完全一致。

### 9.5 可复现

- 完整训练命令与随机种子必须写进 README、开发日志与报告；换 `--seed` 得到的结果若要写进报告，
  必须标明种子。
- 报告超参表与 `config.py` 默认值保持一致；改动默认值要同步更新报告与日志。

### 9.6 MindSpore（可选加分）

- 仅在环境可用时实现，另建 `src/mnist_ms/`，复用 `data/` 下的数据；
- 不得为了 MindSpore 分支破坏 PyTorch 主线的可运行性与双版本兼容。

## 10. 交付与报告

- 报告 Markdown 源文件：`docs/reports/task3-design.md`。
- 结构：封面信息（班级/学号/姓名留空，由用户填写）→ 一、设计思路与理论基础
  （对应题目 (一) 的要点摘要）→ 二、架构与模块划分 → 三、核心实现
  （数据加载、网络结构、训练与评估）→ 四、运行结果（命令、日志摘要、曲线、混淆矩阵、截图 + 说明）
  → 五、问题与改进 → 六、附录：完整源代码清单。
- 需要 Word 版时用 `python-docx` 从 Markdown 内容生成到 `docs/reports/`，
  临时脚本放 `tools/` 或 `logs/`，不要丢在根目录。
- 截图放 `docs/reports/assets/`，PNG，单张 < 2 MB，命名 `task3-<内容>.png`。
- 报告中不得出现未经运行的"实验数据"；AI 参与的部分按学校要求如实声明。

## 11. 提问与升级

先问再做的情况：

- 需求歧义、验收标准不清；
- 需要新增/升级第三方依赖、下载大数据集；
- 需要修改题目文件、用户已有文件，或操作仓库之外的文件；
- 需要 `git push`、改写历史、删除分支。

连续两次尝试失败时：停止试错，把现象与已排除的原因写进日志「问题」，向用户说明阻塞点并给出 2–3 个候选方案。

## 12. 提交前自查清单

- [ ] `docs/DEVLOG.md` 已更新，字段完整、时间倒序、无 `TODO`
- [ ] `python -m compileall -q src tests` 无错误；`python -m unittest discover -s tests` 通过
- [ ] `git status` 中没有密钥、大文件、缓存文件、`~$` 临时文件、数据集与权重
- [ ] 新增依赖已写入 `requirements/task3.txt` 并锁定版本
- [ ] 报告中的函数名、参数、超参、指标与代码、日志一致
- [ ] 本轮未修改仓库根目录的原始题目 `挑战课题--Python编程--任务3.docx`
