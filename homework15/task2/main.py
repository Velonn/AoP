from collections import deque


class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


def insert(root, key):
    if root is None:
        return Node(key)
    if key < root.key:
        root.left = insert(root.left, key)
    elif key > root.key:
        root.right = insert(root.right, key)
    return root


def level_order(root):
    levels = []
    queue = deque([root] if root else [])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.key)
            queue.extend(child for child in (node.left, node.right) if child)
        levels.append(level)
    return levels


def height(node):
    if node is None:
        return 0
    return 1 + max(height(node.left), height(node.right))


def main():
    tree_root = None
    for value in (50, 30, 70, 20, 40, 60, 80):
        tree_root = insert(tree_root, value)
    print("За рівнями:", level_order(tree_root))
    print("Висота (у вузлах):", height(tree_root))


if __name__ == "__main__":
    main()
