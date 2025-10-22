# A simple Node class
class BSTNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

# The main BST class
class BST:
    def __init__(self):
        self.root = None

    # Insert a key into the BST
    def insert(self, key):
        def _insert(node, key):
            if node is None:
                return BSTNode(key)
            if key < node.key:
                node.left = _insert(node.left, key)
            elif key > node.key:
                node.right = _insert(node.right, key)
            return node

        self.root = _insert(self.root, key)

    # Search for a key
    def search(self, key):
        def _search(node, key):
            if node is None or node.key == key:
                return node
            if key < node.key:
                return _search(node.left, key)
            else:
                return _search(node.right, key)

        return _search(self.root, key)

    # Print tree in-order (left → root → right)
    def inorder(self):
        def _inorder(node):
            if node:
                _inorder(node.left)
                print(node.key, end=' ')
                _inorder(node.right)
        _inorder(self.root)
        print()

    # Find height of tree
    def height(self):
        def _height(node):
            if node is None:
                return -1
            return 1 + max(_height(node.left), _height(node.right))
        return _height(self.root)

    # Find parent of a key
    def getParent(self, key):
        def _getParent(node, parent):
            if node is None:
                return None
            if node.key == key:
                return parent
            if key < node.key:
                return _getParent(node.left, node)
            else:
                return _getParent(node.right, node)
        return _getParent(self.root, None)

    # Delete a node
    def delete(self, key):
        def _min(node):
            while node.left:
                node = node.left
            return node

        def _delete(node, key):
            if node is None:
                return None
            if key < node.key:
                node.left = _delete(node.left, key)
            elif key > node.key:
                node.right = _delete(node.right, key)
            else:
                # No child or one child
                if node.left is None:
                    return node.right
                elif node.right is None:
                    return node.left
                # Two children
                min_node = _min(node.right)
                node.key = min_node.key
                node.right = _delete(node.right, min_node.key)
            return node

        self.root = _delete(self.root, key)
