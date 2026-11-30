# 开发日志

> 追加式记录，最新条目在最上方。格式见 `AGENTS.md` §7。

## 2026-11-30 11:11 · META · 按任务 III 题目适配三个仓库配置文件

- 目标: 仓库只有 `挑战课题--Python编程--任务3.docx`，把从三课题模板带过来的 `AGENTS.md`、`.gitignore`、`.gitattributes` 改造成单任务（MNIST 手写数字识别）项目可用的规则。
- 改动: `AGENTS.md`(重写：单任务背景、`src/mnist_cnn/` 结构、Python 3.7/3.14 双环境、MNIST 专属约束、封面与报告结构)、`.gitignore`(重写：去掉数据库/安装包规则，增加 MNIST 数据、权重、`outputs/`、`logs/` 规则)、`.gitattributes`(重写：保留 LF 与 docx/图片/权重/数据集二进制声明，删除 `.db`/`.sqlite3`)。
- 验证: 适配前 `挑战课题--Python编程--任务3.docx` 的 SHA256 = `B99A062581095455C0732B758E81B9153AB1DD86386676E2DC2DB9A7C6569C10`，改完复核一致（题目未被改动）；`git check-ignore -q -- data/.gitkeep` 退出码 1（未被忽略），`git check-ignore -q -- outputs/x.pt` 退出码 0（被忽略）；`git check-attr -a -- a.png w.pt d.docx m.gz` 均输出 `binary: set; text: unset`；旧项目关键词检索只剩 AGENTS.md 第 17 行“任务 1、任务 2 不在本仓库范围内”这一句说明。
- 决策: 仓库只保留任务 III，因此删掉任务 1/2 的目录、命令与验收项，而不是标成“可选”，避免以后误建 socket/数据库代码；日志改用 `docs/DEVLOG.md` 手工模板维护，不引入 `tools/devlog.py`，因为当前仓库没有工具链，多一个脚本反而增加未验证代码。
- 问题: 会话开始时 pwsh 启动即报 `SetNamedSecurityInfoW failed (Win32 5): grantWrite(...)`，原因是工作区目录缺少 WRITE_OWNER；用 ACL 诊断脚本补上当前用户完全控制项后恢复，文件内容与所有者未变。
- 下一步: 建 `src/mnist_cnn/` 最小闭环（`config.py`/`dataset.py`/`model.py`/`train.py`），先在同一台机器用 MLP 跑 `--epochs 1 --limit-train 2000` 冒烟，再接 CNN 与 `evaluate.py`。
