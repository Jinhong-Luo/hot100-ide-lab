"""检查 ACM 输出协议及多解结果，不作为用户程序的调用框架。"""

from collections import Counter, deque
import math


KINDS = {
    "vector", "unordered_vector", "matrix", "rows", "intervals", "random_list",
    "permutations", "combinations", "string_set", "partitions", "queens",
    "tree_equal", "balanced_bst", "floats", "text_line", "palindrome",
}


def integers(text):
    return [int(token) for token in text.split()]


def vector(text):
    data = integers(text)
    if not data or data[0] < 0 or len(data) != data[0] + 1:
        raise ValueError("序列长度与元素个数不一致")
    return tuple(data[1:])


def rows(text):
    data = integers(text)
    if not data or data[0] < 0:
        raise ValueError("缺少非负的结果行数")
    result, position = [], 1
    for _ in range(data[0]):
        size = data[position]
        position += 1
        if size < 0 or position + size > len(data):
            raise ValueError("某行长度错误")
        result.append(tuple(data[position:position + size]))
        position += size
    if position != len(data):
        raise ValueError("结果之外有多余内容")
    return result


def matrix(text):
    data = integers(text)
    if len(data) < 2 or min(data[:2]) < 0 or len(data) != 2 + data[0] * data[1]:
        raise ValueError("矩阵的行列数与数据数量不符")
    return data


def fixed_rows(text, width):
    data = integers(text)
    if not data or data[0] < 0 or len(data) != 1 + width * data[0]:
        raise ValueError("结果数量与每行元素数不符")
    return data


def single_line(text):
    text = text.replace("\r\n", "\n")
    if not text:
        raise ValueError("需要输出一行，空字符串也要输出换行")
    if text.endswith("\n"):
        text = text[:-1]
    if "\n" in text:
        raise ValueError("答案只能占一行")
    return text


def strings(text):
    lines = text.replace("\r\n", "\n").splitlines()
    if not lines:
        raise ValueError("缺少答案数量")
    count = int(lines[0])
    if count < 0 or len(lines) != count + 1:
        raise ValueError("答案数量与字符串行数不符")
    if len(set(lines[1:])) != count:
        raise ValueError("答案有重复")
    return set(lines[1:])


def partitions(text):
    lines = text.replace("\r\n", "\n").splitlines()
    if not lines:
        raise ValueError("缺少方案数量")
    count = int(lines[0])
    if count < 0:
        raise ValueError("方案数量为负数")
    position, result = 1, []
    for _ in range(count):
        size = int(lines[position])
        position += 1
        if size < 0 or position + size > len(lines):
            raise ValueError("片段数量错误")
        result.append(tuple(lines[position:position + size]))
        position += size
    if position != len(lines) or len(set(result)) != count:
        raise ValueError("重复方案或多余行")
    return set(result)


def boards(text, size):
    lines = text.replace("\r\n", "\n").splitlines()
    if not lines:
        raise ValueError("缺少方案数")
    count = int(lines[0])
    if count < 0 or len(lines) != 1 + count * size:
        raise ValueError("棋盘数量或行数错误")
    result = []
    for start in range(1, len(lines), size):
        board = tuple(lines[start:start + size])
        if any(len(row) != size or set(row) - {"Q", "."} or row.count("Q") != 1 for row in board):
            raise ValueError("棋盘行格式错误")
        columns = [row.index("Q") for row in board]
        if len(set(columns)) != size or len({i - col for i, col in enumerate(columns)}) != size or len({i + col for i, col in enumerate(columns)}) != size:
            raise ValueError("皇后发生攻击")
        result.append(board)
    if len(set(result)) != count:
        raise ValueError("重复棋盘")
    return set(result)


def parse_tree(text):
    tokens = text.split()
    if not tokens:
        raise ValueError("缺少树的标记数")
    count = int(tokens[0])
    if count < 0 or len(tokens) != count + 1:
        raise ValueError("树的标记数错误")
    values = [None if token == "null" else int(token) for token in tokens[1:]]
    while values and values[-1] is None:
        values.pop()
    if not values:
        return [], []
    if values[0] is None:
        raise ValueError("根为空却有非空后代")
    nodes, queue, position = [[values[0], None, None]], deque([0]), 1
    while queue and position < len(values):
        parent = queue.popleft()
        for side in (1, 2):
            if position >= len(values):
                break
            value = values[position]
            position += 1
            if value is not None:
                child = len(nodes)
                nodes.append([value, None, None])
                nodes[parent][side] = child
                queue.append(child)
    if position != len(values):
        raise ValueError("序列中有无法连接到根的节点")
    return values, nodes


def balanced_bst(input_text, actual):
    numbers = integers(input_text)
    if not numbers or len(numbers) != numbers[0] + 1:
        raise ValueError("输入数组格式错误")
    _, nodes = parse_tree(actual)
    if not nodes:
        return numbers[0] == 0
    ordered, stack, current = [], [], 0
    while stack or current is not None:
        while current is not None:
            stack.append(current)
            current = nodes[current][1]
        current = stack.pop()
        ordered.append(nodes[current][0])
        current = nodes[current][2]
    if ordered != numbers[1:]:
        return False
    heights = {}
    for index in range(len(nodes) - 1, -1, -1):
        _, left, right = nodes[index]
        a, b = heights.get(left, 0), heights.get(right, 0)
        if abs(a - b) > 1:
            return False
        heights[index] = 1 + max(a, b)
    return True


def check(kind, input_text, expected, actual):
    try:
        if kind == "vector":
            valid = vector(actual) == vector(expected)
        elif kind == "unordered_vector":
            result = vector(actual)
            valid = len(result) == len(set(result)) and set(result) == set(vector(expected))
        elif kind == "matrix":
            valid = matrix(actual) == matrix(expected)
        elif kind == "rows":
            valid = rows(actual) == rows(expected)
        elif kind in {"permutations", "combinations"}:
            result, wanted = rows(actual), rows(expected)
            if kind == "combinations":
                result = [tuple(sorted(row)) for row in result]
                wanted = [tuple(sorted(row)) for row in wanted]
            valid = len(result) == len(set(result)) and set(result) == set(wanted)
        elif kind == "intervals":
            valid = fixed_rows(actual, 2) == fixed_rows(expected, 2)
        elif kind == "random_list":
            result = fixed_rows(actual, 2)
            valid = result == fixed_rows(expected, 2) and all(-1 <= value < result[0] for value in result[2::2])
        elif kind == "string_set":
            valid = strings(actual) == strings(expected)
        elif kind == "partitions":
            valid = partitions(actual) == partitions(expected)
        elif kind == "queens":
            size = int(input_text.split()[0])
            valid = boards(actual, size) == boards(expected, size)
        elif kind == "tree_equal":
            valid = parse_tree(actual)[0] == parse_tree(expected)[0]
        elif kind == "balanced_bst":
            valid = balanced_bst(input_text, actual)
        elif kind == "floats":
            result, wanted = list(map(float, actual.split())), list(map(float, expected.split()))
            valid = len(result) == len(wanted) and all(math.isfinite(value) and math.isclose(value, target, rel_tol=1e-6, abs_tol=1e-6) for value, target in zip(result, wanted))
        elif kind == "text_line":
            valid = single_line(actual) == single_line(expected)
        elif kind == "palindrome":
            result = single_line(actual)
            source = input_text.removesuffix("\n").removesuffix("\r")
            valid = len(result) == len(single_line(expected)) and result == result[::-1] and result in source
        else:
            raise ValueError("未知的输出协议")
        return valid, "" if valid else "输出内容、结果数量或结构不符合本题约定"
    except (ValueError, IndexError, OverflowError):
        return False, "输出格式不符合题面：请检查长度、层序 null、结果数量、空行及多余文字"
