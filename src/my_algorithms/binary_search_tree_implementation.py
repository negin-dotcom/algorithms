from __future__ import annotations


class Node:
    def __init__(
        self,
        value: int,
        left: Node | None = None,
        right: Node | None = None,
    ):
        self.value = value 
        self.left = left
        self.right = right


class BinarySearchTree:
    def __init__(self):
        self.root: Node | None = None 

    def insert(self, value: int):
        if self.root is None:
            self.root = Node(value)
            return 

        current = self.root 

        while True:
            if value < current.value:

                # go left
                if current.left is None:
                    current.left = Node(value)
                    return 
                
                current = current.left 

            elif value > current.value:

                # go right
                if current.right is None:
                    current.right = Node(value)
                    return 

                current = current.right 

            else:
                return   # ignore duplicates

    def search(self, target: int) -> Node | None:
        current = self.root 

        while current is not None:
            if target == current.value:
                return current 

            elif target < current.value:
                current = current.left 

            else:
                current = current.right 

        return None
        
    def contains(self, value: int) -> bool:
        return self.search(value) is not None

    def min_value(self) -> int:
        if self.root is None:
            raise ValueError("Binary Search Tree is empty")
        
        current = self.root 

        while current.left is not None:
            current = current.left
        
        return current.value 

    def max_value(self) -> int:
        if self.root is None:
            raise ValueError("Binary Search Tree is empty")
        
        current = self.root 

        while current.right is not None:
            current = current.right
        
        return current.value
 
    def inorder_traversal(self) -> list[int]:
        stack = []
        result = []
        current = self.root 

        while current is not None or stack:
            while current is not None:
                stack.append(current)
                current = current.left 

            current = stack.pop()
            result.append(current.value)

            current = current.right

        return result

    def preorder_traversal(self) -> list[int]:
        if self.root is None:
            return []

        stack = [self.root]
        result = []

        while stack:
            current = stack.pop()
            result.append(current.value)

            # push right first, so left is processed first.
            if current.right is not None:
                stack.append(current.right)

            if current.left is not None:
                stack.append(current.left)

        return result

    def postorder_traversal(self) -> list[int]:
        if self.root is None:
            return []

        stack_1 = [self.root]
        stack_2 = []
        result = []

        while stack_1:
            current = stack_1.pop()
            stack_2.append(current)

            if current.left is not None:
                stack_1.append(current.left)

            if current.right is not None:
                stack_1.append(current.right)

        while stack_2:
            current = stack_2.pop()
            result.append(current.value)

        return result
