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


class BST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        self.root = insert(self.root, key)

    def search(self, key):
        current = self.root
        while current and current.key != key:
            current = current.left if key < current.key else current.right
        return current is not None

    def in_order(self, node):
        if node is None:
            return []
        return self.in_order(node.left) + [node.key] + self.in_order(node.right)

    def pre_order(self, node):
        if node is None:
            return []
        return [node.key] + self.pre_order(node.left) + self.pre_order(node.right)

    def post_order(self, node):
        if node is None:
            return []
        return self.post_order(node.left) + self.post_order(node.right) + [node.key]


def main():
    bst = BST()
    for value in (50, 30, 70, 20, 40, 60, 80):
        bst.insert(value)
    print("Пошук 60:", bst.search(60), "| Пошук 65:", bst.search(65))
    print("In-order:", bst.in_order(bst.root))
    print("Pre-order:", bst.pre_order(bst.root))
    print("Post-order:", bst.post_order(bst.root))


if __name__ == "__main__":
    main()
