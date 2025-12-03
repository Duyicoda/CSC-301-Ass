# Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# LinkedList class
class LinkedList:
    def __init__(self):
        self.head = None

    # Insert at beginning
    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    # Insert at end
    def insert_at_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next is not None:
            current = current.next

        current.next = new_node

    # Delete a node by value
    def delete_node(self, key):
        current = self.head

        # If the node to delete is the head
        if current is not None and current.data == key:
            self.head = current.next
            return

        prev = None
        while current is not None and current.data != key:
            prev = current
            current = current.next

        # If key not found
        if current is None:
            print(f"{key} not found in the list.")
            return

        # Unlink the node
        prev.next = current.next

    # Display the linked list
    def display_list(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")


# -------------------------------
# TESTING THE LINKED LIST
# -------------------------------

ll = LinkedList()

# Insert at beginning
ll.insert_at_beginning(30)
ll.insert_at_beginning(20)

# Insert at end
ll.insert_at_end(40)
ll.insert_at_end(50)
ll.insert_at_end(60)

print("Linked List before deletion:")
ll.display_list()

# Delete one value
ll.delete_node(40)

print("Linked List after deletion:")
ll.display_list()


# -------------------------------
# THEORY ANSWERS
# -------------------------------

print("SHORT ANSWERS:")
print("1. Arrays store elements in contiguous memory, while linked lists store elements using nodes connected by pointers.")
print("2. The time complexity of insertion in a linked list is O(1) at the beginning and O(n) at the end.")


#-----------
# DISCUSSION QUESTION
#-----------

# -------------------------------
# Discussion Questions - Data Structures
# -------------------------------

# 1. Key differences between primitive data types and ADTs
"""
Primitive Data Types:
- Basic built-in types like int, float, char, bool
- Directly store values
- Limited operations (+, -, *, /)
- Fixed memory representation

Abstract Data Types (ADTs):
- Logical representation of a data structure (Stack, Queue, LinkedList)
- Encapsulate data and behavior (operations like push, pop, enqueue, dequeue)
- Can have different implementations (array-based, linked-based)
"""

# 2. Why are arrays considered static, and linked lists dynamic?
"""
Arrays:
- Fixed size at creation
- Memory is contiguous
- Resizing requires creating a new array and copying elements

Linked Lists:
- Can grow or shrink at runtime
- Each node is created independently in memory
- No need for contiguous memory or predefined size
"""

# 3. Situations where you would prefer a linked list over an array
"""
- Frequent insertions/deletions in the middle of the list
- Unknown or changing size of data
- Efficient memory usage for dynamic datasets

Example: Implementing a stack or queue where elements are constantly added and removed
"""

# 4. Real-world examples of data structures
"""
Stack:
- Undo/Redo in text editors
- Browser back button
- Call stack in programming

Queue:
- Customer service lines
- Printer job queue
- CPU task scheduling

Linked List:
- Music playlists (dynamic add/remove)
- Blockchain
- Navigation systems (map routes)
"""
