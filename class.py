class ArrayStack:
    def __init__(self):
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


# ----- DEMO -----
s = ArrayStack()
print("Is empty:", s.is_empty())

s.push(10)
s.push(20)
s.push(30)

print("Peek:", s.peek())
print("Pop:", s.pop())
print("Peek after pop:", s.peek())
print("Is empty:", s.is_empty())
