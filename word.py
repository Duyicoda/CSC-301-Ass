#                          ASSIGNMENT 

 

# NAME : ABOHI THEOPHILUS 

# LEVEL : 300 LEVEL 

# DEPARTMENT: COMPUTER SCIENCE 

# MATRIC NUMBER: 230502001 

# COURSE: CSC 301 

                

#                                   (5) 

 

# 4i. Difference between array and linked lists? 

# Arrays have a fixed sixe and store elements in contiguous memory for fast access, while linked lists use scattered nodes with pointers, allowing dynamic size and faster insertions or deletions. 

# ii . What is the time complexity of insertion in a linked list? 

# The time complexity of insertion in a linked list is O(1) when inserting at the beginning (head), but O(n) if you must first traverse the list to find the insertion position. 

 

 

 

          

 

 

#                        (6) 

 

# 1.  What are the key differences between primitive data types and ADTs? 

# Primitive data types store simple values with fixed memories and bulit-in operations, while ADTs define higher-level data models with a set of operations without specifying how the data is stored or implemented. 

 

# 2.   Why are arrays considered static, and linked lists dynamic? 

# Arrays are static because their size is fixed at creation and cannot change, while linked lists are dynamic bacause nodes can be added or removed at runtime, allowing the structure to grow or shrink. 

 

# 3.  In what situation would you prefer a linked list over an array? 

# You prefer a linked list when you need frequent insertions or deletions, when memory availablity is unpredictable, or when the size of the data cannot be known in advance and needs to grow dynamically. 

 

# 4.  Give real-world examples where each of the following would be useful: 

# a. Stack 

# .   Browser back/forward navigation 

# .   Undo/redo in microsoft word 

# . Call stack in program execution 

 

 

# b. Queue 

# .  Waiting line at a bank 

# . Print spooling (printing documents in order) 

# . Task scheduling in operating systems 

 

# c. Linked List 

# . Music playlist where songs can be added/removed 

# . Navigation through images in a photo viewer 

# .  Implementation of adjacency lists in graphs 

  #  3
class Node:
    def _init_(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def _init_(self):
        self.head = None


# 4
 
 class LinkedList:
    def _init_(self):
        self.head = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return

        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node

    def delete_node(self, key):
        temp = self.head

        # If head is the node to delete
        if temp and temp.data == key:
            self.head = temp.next
            return

        # Search for the key
        prev = None
        while temp and temp.data != key:
            prev = temp
            temp = temp.next

        if temp:
            prev.next = temp.next

    def display_list(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")

        # 5

        lst = LinkedList()

# Insert 5 values
lst.insert_at_beginning(10)
lst.insert_at_end(20)
lst.insert_at_end(30)
lst.insert_at_beginning(5)
lst.insert_at_end(40)

print("Before deletion:")
lst.display_list()

# Delete a value
lst.delete_node(20)

print("After deletion:")
lst.display_list()11`|`


 

 

 

 

 

 

 