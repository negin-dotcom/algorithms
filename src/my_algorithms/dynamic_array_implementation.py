class DynamicArray:
    def __init__(self, capacity: int = 4) -> None:
        if capacity <= 0:
            raise ValueError("Capacity must be positive")
        
        self.capacity = capacity 
        self.size = 0
        self.data = [None] * capacity

    def resize(self) -> None:
        new_capacity = self.capacity * 2
        new_data = [None] * new_capacity

        for i in range(self.size):
            new_data[i] = self.data[i]

        self.data = new_data 
        self.capacity = new_capacity

    def append(self, new_item) -> None:
        if self.size == self.capacity:
            self.resize()

        self.data[self.size] = new_item 
        self.size += 1

    def insert(self, index: int, new_item):
        self.validate_insert_index(index)

        if self.size == self.capacity:
            self.resize()

        # Shift to the right
        for i in range(self.size, index, -1):
            self.data[i] = self.data[i - 1]

        self.data[index] = new_item 
        self.size += 1

    def remove(self, index: int):
        returned_value = self.get_item(index)

        # Shift to the left
        for i in range(index, self.size - 1):
            self.data[i] = self.data[i + 1]

        self.size -= 1
        self.data[self.size] = None 

        return returned_value

    def pop(self):
        if self.is_empty():
            raise IndexError("Pop from empty DynamicArray")

        return self.remove(self.size - 1)

    def clear(self):
        self.data = [None] * self.capacity
        self.size = 0

    def is_empty(self):
        return self.length() == 0

    def contains(self, value):
        for i in range(self.size):
            if self.data[i] == value:
                return True 

        return False

    def get_item(self, index: int):
        self.validate_index(index)

        value = self.data[index]
        return value 

    def set_item(self, index: int, new_item):
        self.validate_index(index)

        self.data[index] = new_item 

    def length(self):
        return self.size

    def validate_index(self, index: int):
        if not isinstance(index, int) or isinstance(index, bool):
            raise TypeError("Index must be an integer")

        if index < 0 or index >= self.size:
            raise IndexError("DynamicArray index out of range")

    def validate_insert_index(self, index: int):
        if not isinstance(index, int) or isinstance(index, bool):
            raise TypeError("Index must be an integer")

        if index < 0 or index > self.size:
            raise IndexError("DynamicArray insertion index out of range")

    def __len__(self):
        return self.length()

    def __repr__(self):
        elements = [self.data[i] for i in range(self.size)]
        return f"DynamicArray({elements})"
