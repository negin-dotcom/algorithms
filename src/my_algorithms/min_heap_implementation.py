"""Parent is always smaller than or equal to its children."""

class MinHeap:
    def __init__(self):
        self.heap = []

    def insert(self, value):
        self.heap.append(value)
        current_index = len(self.heap) - 1
        parent_index = (current_index - 1) // 2

        while (current_index > 0 
               and self.heap[current_index] < self.heap[parent_index]
        ):
            # Swap
            self.heap[current_index], self.heap[parent_index] = (
                self.heap[parent_index], self.heap[current_index]
            )

            # Update current_index
            current_index = parent_index

            # Update parent_index
            parent_index = (current_index - 1) // 2

    def peek(self):
        if not self.heap: raise ValueError("MinHeap is empty")

        return self.heap[0]

    def extract_min(self):
        if not self.heap: raise ValueError("MinHeap is empty")

        minimum = self.heap[0]
        last_element = self.heap.pop()

        if not self.heap:
            return minimum
        
        self.heap[0] = last_element
        self._sift_down(0)

        return minimum

    def _sift_down(self, current_index: int):
        while True:
            left_index = 2 * current_index + 1
            right_index = 2 * current_index + 2

            smallest_index = current_index

            # Compare with left child
            if (
                left_index < len(self.heap)
                and self.heap[left_index] < self.heap[smallest_index]
            ):
                smallest_index = left_index

            # Compare with right child 
            if (
                right_index < len(self.heap)
                and self.heap[right_index] < self.heap[smallest_index]
            ):
                smallest_index = right_index

            # Heap property already satisfied
            if smallest_index == current_index:
                break

            self.heap[current_index], self.heap[smallest_index] = (
                self.heap[smallest_index], self.heap[current_index]
            )

            current_index = smallest_index

    def heapify(self, values: list):
        self.heap = list(values)
        last_parent_index = len(self.heap) // 2 - 1

        for index in range(last_parent_index, -1, -1):
            self._sift_down(index)

    def is_empty(self) -> bool:
        return len(self.heap) == 0

    def __len__(self) -> int:
        return len(self.heap)

    def clear(self) -> None:
        return self.heap.clear()
