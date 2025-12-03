class ArrayStack:
    def _init_(self):
        self.data = []

    def push(self, x):
        self.data.append(x)   # amortized O(1)

    def pop(self):
        if not self.data:
            raise IndexError("pop from empty stack")
        return self.data.pop()

    def peek(self):
        return None if not self.data else self.data[-1]

    def is_empty(self):
        return len(self.data) == 0