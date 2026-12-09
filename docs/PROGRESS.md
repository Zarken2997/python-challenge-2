# 学习进度看板

> 规则见 `AGENTS.md` §3.4，步骤编号与 §9 学习路线一致。
>
> - `[ ]` 未开始
> - `[~]` agent 已代跑验证，**待你亲手复跑确认**
> - `[x]` 你已亲手跑通，并在对话里贴出输出

## 总览

| 步 | 状态 | 主题 |
| --- | --- | --- |
| 0 | `[~]` | 环境自检 |
| 1 | `[x]` | 数据管线验收 |
| 2 | `[x]` | 训练最小闭环（修 `train.py`） |
| 3 | `[ ]` | 完整训练循环 |
| 4 | `[ ]` | 配置与命令行 |
| 5 | `[ ]` | MLP 正式训练 |
| 6 | `[ ]` | 评估与可视化 |
| 7 | `[ ]` | 单图推理 |
| 8 | `[ ]` | 单元测试 |
| 9 | `[ ]` | 双环境验证 |
| 10 | `[ ]` | CNN 加分项（可选） |
| 11 | `[ ]` | 报告与截图 |

## 知识点映射（与 `docs/LEARNING_NOTES.md` 对齐）

| 步 | 主题 | 知识点 |
| --- | --- | --- |
| 1 | 数据管线验收 | K-001 张量形状、K-002 Dataset/DataLoader、K-003 数据划分、K-004 归一化 |
| 2 | 训练最小闭环 | K-005 训练循环、K-007 前向/反向、K-010 交叉熵 |
| 3 | 完整训练循环 | K-006 epoch 与验证指标、K-008 优化器 |
| 4 | 配置与命令行 | 复习 K-006、K-009 |
| 5 | MLP 正式训练 | 复习 K-005 ~ K-009 |
| 6 | 评估与可视化 | 新增混淆矩阵/分类别准确率（待补 K-011） |
| 10 | CNN 加分项 | 新增卷积/池化（待补 K-012） |

## 第 0 步 · 环境自检 `[~]`

- 验收命令（你亲手跑）：
  - `& "C:\Users\Lenovo\Anaconda3\python.exe" -c "import sys, torch, torchvision; print(sys.version); print(torch.__version__, torchvision.__version__, torch.cuda.is_available())"`
  - `& "C:\Users\Lenovo\AppData\Local\Python\pythoncore-3.14-64\python.exe" -c "import sys, torch, torchvision; print(sys.version); print(torch.__version__, torchvision.__version__, torch.cuda.is_available())"`
- agent 代跑结果（2026-12-09）：
  - `3.7.0 ... 1.12.1+cpu 0.13.1+cpu False`
  - `3.14.3 ... 2.14.1+cpu 0.29.1+cpu False`
- 待你确认：两套命令都能原样输出、没有 `ModuleNotFoundError`。

## 第 1 步 · 数据管线验收 `[x]`

- 验收命令（你亲手跑，仓库根目录）：
  ```powershell
  & "C:\Users\Lenovo\Anaconda3\python.exe" -c "import torch; torch.manual_seed(42); from src.mnist_cnn.dataset import create_dataloader; tr,va,te=create_dataloader(data_dir='data',batch_size=64,validation_size=5000,seed=42); x,y=next(iter(tr)); print('sizes:',len(tr.dataset),len(va.dataset),len(te.dataset)); print('batch:',tuple(x.shape),tuple(y.shape)); print('pixel min/max/mean:',float(x.min()),float(x.max()),round(float(x.mean()),4)); print('label min/max:',int(y.min()),int(y.max()))"
  ```
- agent 代跑结果（2026-12-09）：
  - `sizes: 55000 5000 10000`
  - `batch: (64, 1, 28, 28) (64,)`
  - `pixel min/max/mean: -0.4242129623889923 2.821486711502075 -0.0046`（加 `torch.manual_seed(42)` 后两次运行一致）
  - `label min/max: 0 9`
- 用户实测（2026-12-09 16:07，原样输出）：
  - `sizes: 55000 5000 10000`
  - `batch: (64, 1, 28, 28) (64,)`
  - `pixel min/max/mean: -0.4242129623889923 2.821486711502075 -0.0046`
  - `label min/max: 0 9`
- 掌握情况：当轮补讲三个数字（训练/验证/测试）与负像素来源（归一化）；用户自评「全不知道」，第 2 步起用小问题随堂复查。

## 第 2 步 · 训练最小闭环 `[x]`

- 代码状态（2026-12-09 17:28）：`train.py` 改好（单数导入、seed、Adam、`zero_grad/backward/step`、更新前后 loss 对比）；
  `dataset.py` 改好（`REPO_ROOT`/`DEFAULT_DATA_DIR`/`_check_mnist_files`，第 58/65 行 `root=root`，第 60/67 行 `download=download`）。
- 用户实测（2026-12-09 17:30，`python -m src.mnist_cnn.train`，exit 0，原样输出）：
  - `更新前损失 = 2.313488006591797`
  - `更新后损失 = 2.1465702056884766`
- 含义：单次 `backward + step` 后，同一 batch 的 loss 从 2.3135 降到 2.1466，说明梯度回传、参数确实更新了。
- 遗留：`train.py` 仍只处理一个 batch，没有 epoch 循环（第 3 步解决）。

## 第 3–11 步

尚未开始。完成一步后在此补充验收命令与真实输出。
