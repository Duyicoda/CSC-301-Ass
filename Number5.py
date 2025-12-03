#Number 5
#Node class
class Node:
    def __init__(self, data):
        self.data = data 
        self.next =None 
    #Linkedlist class
class LinkedList:
    def __init__ (self):
        self.head = None
        self.tail = None
        #Insert at beginning
    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
            #Insert at end 
    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            self.tail = new_node 
        self.tail.next = new_node 
        self.tail = new_node
            #Delete a node by value
    def delete_node(self, key):
        current = self.head 
        #If the node to delete is the head
        if current is not None and current.data == key:
            self.head = current.next
            return     
        prev = None
        while current is not None and current.data != key:
            prev = current
            current = current.next
            #If key not found
            if current is None:
                print(f"{key} not found in the list")
                return
            #Unlink the node
            prev.next = current.next
            #Display the linked list
    def display_list(self):
        current = self.head
        while current:
            print(current.data, end="->") 
            current = current.next
            print("None")      
            # Testing the linked list

ll = LinkedList()

# Insert at beginning
#ll.insert_at_beginning(30)
#ll.insert_at_beginning(20)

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

