# Hot100 IDE Lab

在 VS Code 或 CodeBuddy IDE 里用 Python 练习 Hot100。按专题选题，从空白 `main.py` 写出读入、计算和输出完整程序，再用每题的两组自编用例检查结果。遇到卡点时，可以让 AI 陪练每次只给一个提示。

## 获取项目

1. 安装 [Python](https://www.python.org/downloads/)，推荐 Python 3.10 或更新版本。本地测试脚本只用 Python 标准库。
2. 在 GitHub 仓库页点击 **Code → Download ZIP** 并解压。已安装 Git 的读者也可以复制 **Code → HTTPS** 中的地址，运行 `git clone https://github.com/Jinhong-Luo/hot100-ide-lab.git`。
3. 在编辑器中打开含有 `README.md`、`acm/` 和 `tools/` 的项目根目录。

终端运行 `python --version` 检查版本。如果系统使用 `python3`，将下文命令里的 `python` 换成 `python3`。Windows 上如果只有 Python Launcher，可改用 `py -3`。

## 在 VS Code 里练习

1. 打开 [VS Code](https://code.visualstudio.com/)，选择 **文件 → 打开文件夹**，打开项目根目录。
2. 安装 Microsoft 的 **Python** (`ms-python.python`) 和 **Python Debugger** (`ms-python.debugpy`) 扩展。使用命令面板的 `Python: Select Interpreter` 选择刚安装的 Python。
3. 在 [ACM 训练题单](acm/训练题单.md) 中选题。建议从 [两数之和](acm/1.two-sum/题目.md) 开始。阅读同目录的 `题目.md`，然后在 `main.py` 从头写程序。
4. 保存并保持 `main.py` 为当前编辑文件。Windows 和 Linux 按 `Ctrl+Shift+B`，macOS 按 `⇧⌘B`，运行本地测试。也可以在命令面板执行 **Tasks: Run Build Task**。
5. 需要逐行看变量时，在 **运行和调试** 选择 **ACM：调试当前完整程序（在终端输入）**，加断点后按 `F5`，在集成终端粘贴题目的输入。

使用 AI 陪练时，在你选用的 AI 聊天中引用 `AGENTS.md` 和当前题目的 `main.py`。扩展和解释器设置详见 [VS Code 的 Python 指南](https://code.visualstudio.com/docs/languages/python/)。

## 在 CodeBuddy IDE 里练习

1. 安装并打开 [CodeBuddy IDE](https://www.codebuddy.cn/ide/)，在欢迎页点击 **打开文件夹** 并选择项目根目录。也可以在欢迎页选择 **克隆 Git 仓库**，粘贴 GitHub 地址。
2. 打开 [ACM 训练题单](acm/训练题单.md)，选题后，在题目目录里的 `main.py` 写程序并保存。
3. 打开集成终端，从项目根目录运行下文的测试命令。先用 `python --version` 确认终端找得到 Python。
4. 要使用 AI 陪练时，登录 CodeBuddy 并新建对话。仓库根目录的 `AGENTS.md` 提供陪练约定。若当前对话未应用规则，可以在聊天里明确请它阅读 `AGENTS.md`，再引用当前题目的 `main.py`。

打开项目和规则加载方式分别见 [CodeBuddy 快速开始](https://www.codebuddy.cn/docs/ide/Getting-Started/Quickstart) 和 [CodeBuddy 项目规则](https://www.codebuddy.cn/docs/ide/User-guide/Rules)。

## 在终端运行本地测试

保存第一题的 `main.py` 后，在项目根目录运行以下命令。练习其他题时，把最后一个路径换成该题的 `main.py`。

```bash
python -B -X utf8 tools/run_acm.py acm/1.two-sum/main.py
```

首次运行时，空白文件会收到填写提示。写完后再运行，测试工具会分别送入各组输入，检查程序的标准输出并显示通过情况。

想用自己的输入时，编辑题目目录的 `input.txt`，再运行以下命令查看程序输出。

```bash
python -B -X utf8 tools/run_acm.py acm/1.two-sum/main.py --input acm/1.two-sum/input.txt
```

在 VS Code 中也可保持 `main.py` 为当前文件，从 **Tasks: Run Task** 选择 **ACM：使用当前题目的 input.txt**。

如果还不熟悉怎样处理多组输入、读到 EOF、读取数组和矩阵，可以先做 [输入输出训练](acm/输入输出训练.md)。链表、树和多解输出的约定见 [ACM 输入输出约定](acm/输入输出约定.md)，做题时以各题的 `题目.md` 为准。

## AI 陪练提示词

> 请读取 `AGENTS.md`、我正在练习的 `main.py` 和同目录的 `题目.md`。先用中文给我一个能继续思考的小提示，让我自己写，等我反馈后再继续。

写完后可以请 AI 用一个最小反例检查输入解析、边界或输出格式，再复盘时间和空间复杂度。

## 题目来源与本地测试

练习路线参考 [力扣 Hot100 题单](https://leetcode.cn/studyplan/top-100-liked/)。完整的官方题面、数据范围和在线提交入口见各题的原题链接。仓库里的 ACM 输入输出约定用于本地训练，本地结果仅覆盖随仓库提供的用例。
