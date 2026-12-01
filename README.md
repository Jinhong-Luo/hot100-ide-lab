# Hot100 IDE Lab

在 VS Code 或 CodeBuddy IDE 里用 Python 练习 Hot100。两条路线各有 100 道题，可以按专题练习并记录复盘。

| 路线 | 从哪里开始 | 怎么运行 |
| --- | --- | --- |
| 力扣函数模式 | [Hot100 题单](题单.md) · `problems/` | 填写 Python 函数或类。用本地自编样例观察结果，在力扣网页运行和提交。 |
| ACM 输入输出模式 | [ACM 训练题单](acm/训练题单.md) · `acm/` | 从空白 `main.py` 写完整程序，用标准输入输出做本地测试。 |

进度和复盘可填写在 [学习记录模板](学习记录.md) 的本地副本中。

## 获取项目

1. 安装 [Python](https://www.python.org/downloads/)，推荐 Python 3.10 或更新版本。本地测试脚本只用 Python 标准库。
2. 在 GitHub 仓库页点击 **Code → Download ZIP** 并解压。已安装 Git 的读者也可以复制 **Code → HTTPS** 中的地址，运行 `git clone https://github.com/Jinhong-Luo/hot100-ide-lab.git`。
3. 在编辑器中打开含有 `README.md`、`acm/` 和 `tools/` 的项目根目录。

终端运行 `python --version` 检查版本。如果系统使用 `python3`，将下文命令里的 `python` 换成 `python3`。Windows 上如果只有 Python Launcher，可改用 `py -3`。

首次打开时，编辑器可能提示工作区信任。确认克隆来源、检查工作区配置后，由你选择是否信任这个项目文件夹。VS Code 的受限模式会阻止工作区任务，CodeBuddy 中也可能限制运行功能。

## 在 VS Code 里练习

1. 打开 [VS Code](https://code.visualstudio.com/)，选择 **文件 → 打开文件夹**，打开项目根目录。
2. 安装 Microsoft 的 **Python** (`ms-python.python`) 和 **Python Debugger** (`ms-python.debugpy`) 扩展。使用命令面板的 `Python: Select Interpreter` 选择刚安装的 Python。
3. 函数模式在 [Hot100 题单](题单.md) 选题，可从 [`1.two-sum.py`](problems/1.two-sum.py) 开始。打开模板顶部的原题链接，按接口填写代码。ACM 模式可从 [两数之和](acm/1.two-sum/题目.md) 开始，阅读题面后在同目录的 `main.py` 从头写程序。
4. 保存并保持题目的 `.py` 文件为当前编辑文件。Windows 和 Linux 按 `Ctrl+Shift+B`，macOS 按 `⇧⌘B`。也可以在命令面板执行 **Tasks: Run Build Task**。项目会根据文件所在目录运行函数样例或 ACM 测试。
5. 要逐步调试，在 **运行和调试** 选择 **LeetCode：调试当前函数样例** 或 **ACM：调试当前完整程序（在终端输入）**，加断点后按 `F5`。调试 ACM 程序时，在集成终端粘贴题目的输入。

使用 AI 陪练时，在你选用的 AI 聊天中引用 `AGENTS.md` 和当前的 Python 文件。扩展和解释器设置详见 [VS Code 的 Python 指南](https://code.visualstudio.com/docs/languages/python/)。

### 力扣在线判题

1. 可以直接打开题目文件顶部的力扣链接，在网页上选择 **Python3**，粘贴 `@lc code=start` 和 `@lc code=end` 之间的实现，先运行再提交。
2. 如果希望在 VS Code 内操作，可以安装 Node.js 和第三方 **LeetCode** 扩展 (`leetcode.vscode-leetcode`)。工作区已设置中国站和 Python3。打开 LeetCode 侧边栏，确认站点为 `leetcode.cn`，再用自己的力扣账号登录。
3. 保存 `problems/` 下的当前文件，保留开头的 `@lc` 与代码起止标记。扩展能识别文件时，可用编辑区的 **Test** 和 **Submit**。看不到按钮时，可检查登录和站点设置，或回到力扣网页运行。扩展安装、Node.js 路径及命令见 [LeetCode 扩展中文文档](https://github.com/LeetCode-OpenSource/vscode-leetcode/blob/master/docs/README_zh-CN.md)。

## 在 CodeBuddy IDE 里练习

1. 安装并打开 [CodeBuddy IDE](https://www.codebuddy.cn/ide/)，在欢迎页点击 **打开文件夹** 并选择项目根目录。也可以在欢迎页选择 **克隆 Git 仓库**，粘贴 GitHub 地址。
2. 从 [Hot100 题单](题单.md) 或 [ACM 训练题单](acm/训练题单.md) 选题，打开对应的 Python 文件，写完并保存。
3. 打开集成终端，从项目根目录运行下文的测试命令。先用 `python --version` 确认终端找得到 Python。
4. 函数模式的正式提交可在文件顶部链接指向的力扣网页完成。要使用 AI 陪练时，登录 CodeBuddy 并新建对话。若当前对话未应用陪练约定，请它读取 `AGENTS.md` 并引用当前的 Python 文件。

打开项目和规则加载方式分别见 [CodeBuddy 快速开始](https://www.codebuddy.cn/docs/ide/Getting-Started/Quickstart) 和 [CodeBuddy 项目规则](https://www.codebuddy.cn/docs/ide/User-guide/Rules)。

## 在终端运行本地测试

在项目根目录根据当前路线运行对应命令。练习其他题时，将路径换为正在写的 Python 文件。

**力扣函数模式**

```bash
python -B -X utf8 tools/run_examples.py problems/1.two-sum.py
```

91 题有本地自编函数样例。工具会调用你的函数并显示实际返回值，原地修改题会显示运行后的参数。涉及特殊节点或连续操作的 9 题会提示使用力扣网页或扩展的 **Test**。

**ACM 输入输出模式**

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

> 请读取 `AGENTS.md` 和我正在练习的 Python 文件。练 ACM 时再读取同目录的 `题目.md`。先用中文给我一个能继续思考的小提示，让我自己写，等我反馈后再继续。

写完后可以请 AI 用一个最小反例检查输入解析、边界或输出格式，再复盘时间和空间复杂度。

## 题目来源与本地测试

练习路线参考 [力扣 Hot100 题单](https://leetcode.cn/studyplan/top-100-liked/)。完整的官方题面、数据范围和在线提交入口见各题的原题链接。仓库里的练习说明与样例用于本地训练，本地结果仅覆盖随仓库提供的用例。
