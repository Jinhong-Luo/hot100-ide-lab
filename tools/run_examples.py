"""调用题目的函数并展示自编样例的实际输出。"""

from __future__ import annotations

import copy
import importlib.util
import json
import re
import sys
from collections import deque
from pathlib import Path
from typing import List, Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def convert(value, kind):
    if kind == "ListNode":
        head = ListNode()
        current = head
        for number in value or []:
            current.next = ListNode(number)
            current = current.next
        return head.next
    if kind == "TreeNode":
        if not value or value[0] is None:
            return None
        root = TreeNode(value[0])
        queue = deque([root])
        values = iter(value[1:])
        while queue:
            current = queue.popleft()
            for side in ("left", "right"):
                number = next(values, None)
                if number is not None:
                    child = TreeNode(number)
                    setattr(current, side, child)
                    queue.append(child)
        return root
    if kind == "ListNode[]":
        return [convert(item, "ListNode") for item in value]
    if "Node" in kind:
        raise ValueError("本题使用特殊节点，请使用 LeetCode 的 Test，或让 AI 针对本题补充本地用例。")
    return value


def readable(value):
    if isinstance(value, ListNode):
        result, seen = [], set()
        while value is not None:
            if id(value) in seen:
                return {"链表前缀": result, "说明": "检测到环"}
            seen.add(id(value))
            result.append(value.val)
            value = value.next
        return result
    if isinstance(value, TreeNode):
        result, queue, seen = [], deque([value]), set()
        while queue:
            item = queue.popleft()
            if item is None:
                result.append(None)
                continue
            if id(item) in seen:
                return {"说明": "树中出现重复节点，无法按普通二叉树展示"}
            seen.add(id(item))
            result.append(item.val)
            queue.extend([item.left, item.right])
        while result and result[-1] is None:
            result.pop()
        return result
    if isinstance(value, (list, tuple)):
        return [readable(item) for item in value]
    return value


def main():
    if len(sys.argv) != 2:
        print("请先打开一道 Python 题目，再按 Ctrl+Shift+B。")
        return 2
    root = Path(__file__).resolve().parents[1]
    file = Path(sys.argv[1]).resolve()
    if not file.is_relative_to(root / "problems") or file.suffix != ".py" or not file.is_file():
        print("请先切换到 problems 目录中的 Python 题目，再运行此任务。")
        return 2
    source = file.read_text(encoding="utf-8")
    match = re.search(r"@lc app=leetcode\.cn id=(\d+) lang=python3", source)
    if not match:
        print("没有找到题目标识，请保留文件开头的 @lc 注释。")
        return 2
    data = json.loads((root / "cases" / f"{match[1]}.json").read_text(encoding="utf-8"))
    meta = data["结构"]
    if data["在线测试"]:
        print("本题涉及特殊节点或连续操作，请在力扣网页运行，或使用 VS Code 中 LeetCode 扩展的 Test。")
        return 2
    spec = importlib.util.spec_from_file_location("hot100_current", file)
    module = importlib.util.module_from_spec(spec)
    module.ListNode = ListNode
    module.TreeNode = TreeNode
    module.List = List
    module.Optional = Optional
    sys.dont_write_bytecode = True
    spec.loader.exec_module(module)
    print(f'正在运行：{data["题号"]}. {data["题名"]}')
    print("下面展示自编样例的实际输出。官方判题结果以力扣提交为准。\n")
    for index, raw in enumerate(data["自编输入"], 1):
        params = meta["params"]
        if len(raw) != len(params):
            print("本地样例的参数数量与题目接口不一致。")
            return 2
        args = [convert(copy.deepcopy(value), kind) for value, kind in zip(raw, params)]
        result = getattr(module.Solution(), meta["name"])(*args)
        print(f"样例 {index} 输入：{json.dumps(raw, ensure_ascii=False)}")
        if meta["return"] == "void":
            print("运行后的参数：" + json.dumps([readable(arg) for arg in args], ensure_ascii=False))
        else:
            print("实际输出：" + json.dumps(readable(result), ensure_ascii=False))
        print()
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except NotImplementedError as error:
        print(str(error))
        sys.exit(2)
    except (OSError, ValueError, SyntaxError) as error:
        print(f"运行提示：{error}")
        sys.exit(2)
