"""
LeetCode 700. Search in a Binary Search Tree  (Easy)
Link: https://leetcode.com/problems/search-in-a-binary-search-tree/
"""

from collections import deque
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left      # left child, or None
        self.right = right    # right child, or None


class Solution:

    # Approach 1: Search Every Node (DFS, ignores the BST rule)
    # Idea:
    #   Check the current node, then search the left side, then the right.
    #   Works on ANY binary tree. Going all the way down one branch before
    #   trying the next is called depth-first search (DFS).
    #   `left or right` returns the left result if it found a node,
    #   otherwise whatever the right search returned (maybe None).
    #
    # TC: O(n)  : may visit every node
    # SC: O(h)  : recursion depth
    def searchBST_dfs(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        if not root:
            return None
        if root.val == val:
            return root
        return self.searchBST_dfs(root.left, val) or self.searchBST_dfs(root.right, val)

    # Approach 2: BST Rule, Recursive
    # Idea:
    #   At each node:
    #     equal    -> found it
    #     smaller  -> go left  (the right side only has bigger values)
    #     bigger   -> go right
    #     None     -> fell off the tree, not found
    #   `if not root or root.val == val: return root` handles both stops:
    #   returns None when not found, the node when found.
    #
    # TC: O(h)  : one node per level
    # SC: O(h)  : recursion depth
    def searchBST_recursive(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        if not root or root.val == val:
            return root
        if val < root.val:
            return self.searchBST_recursive(root.left, val)
        return self.searchBST_recursive(root.right, val)

    # Approach 3: BST Rule, Iterative (Optimal)
    # Idea:
    #   Same walk as Approach 2, as a loop. We only ever go down ONE path,
    #   so there's nothing to come back to and no recursion needed; it's
    #   like walking a linked list where each step picks left or right.
    #   The loop stops when node is None (not found) or node.val == val
    #   (found); either way `return node` is the right answer.
    #
    # TC: O(h)
    # SC: O(1)  : a single pointer
    def searchBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        node = root
        while node and node.val != val:
            node = node.left if val < node.val else node.right
        return node


def build_tree(values):
    """Level-order list -> tree. [4,2,7,1,3] -> root 4. None = no node."""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        node = queue.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root


def to_level_list(root):
    """Tree -> level-order list like LeetCode prints it, e.g. [2,1,3]."""
    if not root:
        return []
    out, queue = [], deque([root])
    while queue:
        node = queue.popleft()
        if node:
            out.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
        else:
            out.append(None)
    while out and out[-1] is None:     # drop trailing Nones, as LeetCode does
        out.pop()
    return out


# Quick local test (LeetCode ignores this part)
if __name__ == "__main__":
    sol = Solution()
    tests = [
        ([4, 2, 7, 1, 3], 2, [2, 1, 3]),
        ([4, 2, 7, 1, 3], 5, []),
        ([4, 2, 7, 1, 3], 4, [4, 2, 7, 1, 3]),
        ([4, 2, 7, 1, 3], 3, [3]),
        ([1, None, 2, None, 3], 3, [3]),     # skewed tree: h = n
        ([], 1, []),
    ]
    for values, val, expected in tests:
        root = build_tree(values)
        results = (
            to_level_list(sol.searchBST_dfs(root, val)),
            to_level_list(sol.searchBST_recursive(root, val)),
            to_level_list(sol.searchBST(root, val)),
        )
        status = "OK" if all(r == expected for r in results) else "MISMATCH"
        print(f"{status}  tree={values}, val={val}: {results}  expected {expected}")