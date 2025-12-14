class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        if self.root is None:
            self.root = Node(value)
        else:
            self._insert(self.root, value)

    def _insert(self, current, value):
        if value < current.value:
            if current.left is None:
                current.left = Node(value)
            else:
                self._insert(current.left, value)
        else:
            if current.right is None:
                current.right = Node(value)
            else:
                self._insert(current.right, value)


def find_max(root):
    if root is None:
        return None

    current = root
    while current.right:
        current = current.right
    return current.value


bst = BinarySearchTree()
for value in [20, 10, 30, 5, 15, 25, 35]:
    bst.insert(value)

print("Max value:", find_max(bst.root))
