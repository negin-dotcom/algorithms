class HashTable:
    def __init__(self, capacity: int = 8):
        if capacity <= 0:
            raise ValueError("Capacity must be positive")
        
        self.storage = [[] for _ in range(capacity)]
        self.size = 0

    def _hash(self, key: object) -> int:
        # between 0 and self.capacity - 1
        index = hash(key) % len(self.storage)

        return index

    def put(self, key: object, value: object) -> None:
        index = self._hash(key)
        bucket = self.storage[index]

        for i, (existing_key, existing_value) in enumerate(bucket):
            if key == existing_key:
                bucket[i] = (key, value)
                return 

        # do automatic resizing when exceeding threshold
        if (self.size + 1) / len(self.storage) > 0.75:
            self.resize(len(self.storage) * 2)

        index = self._hash(key)
        bucket = self.storage[index]
            
        bucket.append((key, value))
        self.size += 1

    def get(self, key: object) -> object:
        index = self._hash(key)
        bucket = self.storage[index]

        for existing_key, existing_value in bucket:
            if existing_key == key:
                return existing_value

        raise KeyError(key)

    def remove(self, key: object) -> object:
        index = self._hash(key)
        bucket = self.storage[index]

        for i, (existing_key, existing_value) in enumerate(bucket):
            if key == existing_key:
                bucket.pop(i)
                self.size -= 1
                return existing_value

        raise KeyError(key)

    def contains(self, key: object) -> bool:
        index = self._hash(key)
        bucket = self.storage[index]

        for existing_key, existing_value in bucket:
            if existing_key == key:
                return True 
            
        return False

    def __contains__(self, key: object) -> bool:
        return self.contains(key)

    def __len__(self) -> int:
        return self.size

    @property
    def load_factor(self) -> float:
        return self.size / len(self.storage)

    def resize(self, new_capacity: int) -> None:
        if new_capacity <= 0:
            raise ValueError("Capacity must be positive")

        old_storage = self.storage
        self.storage = [[] for _ in range(new_capacity)]

        for bucket in old_storage:
            for key, value in bucket:
                new_index = self._hash(key)
                self.storage[new_index].append((key, value))
