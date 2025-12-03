class QueueNode:
    def __init__(self, v):      # FIXED
        self.v = v
        self.next = None

class LinkedQueue:
    def __init__(self):         # FIXED
        self.front = None
        self.rear = None

    def enqueue(self, x):
        node = QueueNode(x)
        if not self.rear:       # queue is empty
            self.front = self.rear = node
            return
        self.rear.next = node   # link new node
        self.rear = node        # update rear pointer

    def dequeue(self):
        if not self.front:
            raise IndexError("dequeue from empty queue")
        val = self.front.v
        self.front = self.front.next
        if not self.front:      # queue became empty
            self.rear = None
        return val


# Example usage
        q = LinkedQueue()

        q.enqueue(5)
        q.enqueue(10)
        q.enqueue(15)

        print(q.dequeue())   # Output: 5
        print(q.dequeue())   # Output: 10
        print(q.dequeue())   # Output: 15
