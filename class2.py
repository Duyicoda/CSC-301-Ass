class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class LinkedStack:
    def __init__(self):
        self.top = None

    def push(self, x):
        node = Node(x)
        node.next = self.top
        self.top = node      # O(1)

    def pop(self):
        if not self.top:
            raise IndexError("pop from empty stack")
        val = self.top.value
        self.top = self.top.next
        return val

    def peek(self):
        return None if not self.top else self.top.value


# ----- DEMO -----
s = LinkedStack()
print("Is empty? ", s.peek() is None)

s.push(5)
s.push(10)
s.push(15)

print("Peek:", s.peek())     
print("Pop:", s.pop())       
print("Peek after pop:", s.peek())
s.push(20)
print("Peek after pushing 20:", s.peek())
