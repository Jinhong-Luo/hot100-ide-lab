# @lc app=leetcode.cn id=105 lang=python3
#
# 105. 从前序与中序遍历序列构造二叉树 · 二叉树 · 中等
# 原题链接 https://leetcode.cn/problems/construct-binary-tree-from-preorder-and-inorder-traversal/
# 练习目标 前序遍历按根、左、右访问，中序遍历按左、根、右访问。由同一棵树的两种遍历恢复节点的父子关系。
# 按原题约定填写下方接口，由判题器传入参数。
# Python 样例存放在根目录的 cases 中。用法见 README。

# @lc code=start
from typing import List, Optional

class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        raise NotImplementedError("请先填写自己的解法。")
# @lc code=end
