class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def is_valid_bst(root, low=float("-inf"), high=float("inf")):
    if root is None:
        return True
    if not low < root.value < high:
        return False
    return (is_valid_bst(root.left, low, root.value)
            and is_valid_bst(root.right, root.value, high))


def main():
    root = TreeNode(10, TreeNode(5), TreeNode(15))
    print(f"Чи є дерево коректним BST: {is_valid_bst(root)}")


if __name__ == "__main__":
    main()
