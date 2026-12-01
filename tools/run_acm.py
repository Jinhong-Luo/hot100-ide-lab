"""把测试文本送入完整 Python 程序，检查它写出的标准输出。"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from collections import Counter
from pathlib import Path
from acm_checkers import KINDS as EXTENDED_KINDS, check as check_extended


def parse_groups(text):
    """分组结果用行表示，保留代表空字符串的空行。"""
    lines = text.replace("\r\n", "\n").splitlines()
    if not lines:
        raise ValueError("没有输出组数")
    count = int(lines[0])
    if count < 0:
        raise ValueError("组数不能为负数")
    position, groups = 1, []
    for _ in range(count):
        size = int(lines[position])
        position += 1
        if size <= 0 or position + size > len(lines):
            raise ValueError("组内数量与实际输出的字符串不符")
        groups.append(tuple(sorted(lines[position:position + size])))
        position += size
    if any(line.strip() for line in lines[position:]):
        raise ValueError("结果之外还有多余输出")
    return Counter(groups)


def parse_triples(text):
    numbers = [int(token) for token in text.split()]
    if not numbers or numbers[0] < 0 or len(numbers) != 1 + 3 * numbers[0]:
        raise ValueError("请先输出三元组数量，再输出每个三元组的三个整数")
    triples = [tuple(sorted(numbers[index:index + 3])) for index in range(1, len(numbers), 3)]
    if len(triples) != len(set(triples)):
        raise ValueError("出现了重复三元组")
    return set(triples)


def check_output(kind, input_text, expected, actual):
    try:
        if kind in EXTENDED_KINDS:
            return check_extended(kind, input_text, expected, actual)
        if kind == "two_sum":
            source = [int(token) for token in input_text.split()]
            n, target = source[:2]
            values = source[2:]
            indices = [int(token) for token in actual.split()]
            if len(indices) != 2:
                return False, "需要输出两个下标，中间用空格分隔"
            i, j = indices
            valid = len(values) == n and i != j and 0 <= i < n and 0 <= j < n and values[i] + values[j] == target
            return valid, "" if valid else "下标越界、重复使用元素或对应元素的和不正确"
        if kind == "anagram_groups":
            valid = parse_groups(actual) == parse_groups(expected)
            return valid, "" if valid else "分组成员、组数或字符串出现次数不正确"
        if kind == "triples":
            valid = parse_triples(actual) == parse_triples(expected)
            return valid, "" if valid else "三元组不完整或包含不正确的组合"
        valid = [int(token) for token in actual.split()] == [int(token) for token in expected.split()]
        return valid, "" if valid else "输出的整数数量或数值不符合题目要求"
    except (ValueError, IndexError):
        return False, "输出格式不符合题面约定，请检查括号、逗号、提示语、数量和空行"


def execute(file, input_text, timeout):
    environment = dict(os.environ, PYTHONIOENCODING="utf-8")
    return subprocess.run(
        [sys.executable, "-B", "-X", "utf8", str(file)],
        input=input_text, capture_output=True, text=True, encoding="utf-8",
        errors="replace", cwd=file.parent, timeout=timeout, env=environment,
    )


def main(argv=None):
    parser = argparse.ArgumentParser(description="运行完整程序的标准输入输出练习")
    parser.add_argument("file", type=Path)
    parser.add_argument("--input", type=Path, help="指定输入文件，仅展示输出")
    args = parser.parse_args(argv)
    root = Path(__file__).resolve().parents[1]
    file = args.file.resolve()
    if not file.is_relative_to(root / "acm") or file.suffix != ".py" or not file.is_file():
        print("请先打开 acm 中某道题的 main.py，再运行 ACM 任务。")
        return 2
    if not file.read_text(encoding="utf-8-sig").strip():
        print("代码文件为空。请从头写出读取输入、计算和打印输出的完整程序。")
        return 2
    specification = file.parent / "题目.json"
    if not specification.is_file():
        print("本目录缺少 ACM 输入输出约定，请先让 AI 准备同目录的题目.md、题目.json 和测试数据。")
        return 2
    metadata = json.loads(specification.read_text(encoding="utf-8"))
    timeout = metadata.get("timeout", 5)
    if args.input is not None:
        result = execute(file, args.input.read_text(encoding="utf-8-sig"), timeout)
        sys.stdout.write(result.stdout)
        sys.stderr.write(result.stderr)
        return result.returncode
    cases = sorted((file.parent / "cases").glob("*.in"))
    if not cases:
        print("没有找到本地测试输入。")
        return 2
    passed = 0
    print(f'ACM 本地练习：{metadata["title"]}，每个测试单独启动完整程序。')
    for case in cases:
        input_text = case.read_text(encoding="utf-8")
        expected = case.with_suffix(".out").read_text(encoding="utf-8")
        try:
            result = execute(file, input_text, timeout)
        except subprocess.TimeoutExpired:
            print(f"[超时] {case.stem}：超过本地练习的 {timeout} 秒限制")
            continue
        if result.returncode != 0:
            print(f"[运行错误] {case.stem}\n{result.stderr[-4000:]}")
            continue
        valid, reason = check_output(metadata["checker"], input_text, expected, result.stdout)
        if valid:
            passed += 1
            print(f"[通过] {case.stem}")
        else:
            print(f"[未通过] {case.stem}：{reason}")
            print("输入：\n" + input_text[:2000])
            print("参考输出（多解题可不同）：\n" + expected[:2000])
            print("实际输出：\n" + (result.stdout[:2000] or "（没有输出）"))
    print(f"\n本地结果：{passed}/{len(cases)}。这些是练习样例和自编边界数据，不能代表正式笔试平台的通过结果。")
    return 0 if passed == len(cases) else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"运行提示：{error}")
        sys.exit(2)
    except subprocess.TimeoutExpired:
        print("完整程序运行超时，请检查是否等待了额外输入或出现死循环。")
        sys.exit(1)
