class ArrayStack:
    def __init__(self):          # corrected constructor
        self.data = []

    def push(self, x):
        self.data.append(x)

    def pop(self):
        return None if not self.data else self.data.pop()

    def peek(self):
        return None if not self.data else self.data[-1]

    def is_empty(self):
        return len(self.data) == 0


# Sample usage
s = ArrayStack()
s.push(10)
s.push(20)

print(s.pop())    # Output: 20
print(s.peek())   # Output: 10
