# -----------------------------------------
# ACTIVITY 1: Sum of all elements in a list
# -----------------------------------------

def total_sum(arr):
    total = 0
    for i in arr:
        total += i
    return total


# Time Complexity: O(n)
# Space Complexity: O(1)


# -----------------------------------------
# ACTIVITY 2: Linked List + Head Insertion
# -----------------------------------------

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # Insert at the head (beginning)
    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head     # Step 2: point to old head
        self.head = new_node          # Step 3: update head

    # Display list
    def display(self):
        current = self.head
        while current:
            print(f"{current.data} -> ", end="")
            current = current.next
        print("None")

    # Print text diagram showing insertion
    def show_head_insertion_diagram(self, new_value):
        print("\n--- TRACE OF INSERTION AT HEAD ---")

        # BEFORE insertion
        print("\nBefore insertion:")
        if self.head:
            print(f"head -> {self.head.data} -> ... -> None")
        else:
            print("head -> None (empty list)")

        print("\nStep 1: Create new node")
        print(f"[ {new_value} | next = None ]")

        print("\nStep 2: Point new_node.next to old head")
        if self.head:
            print(f"[ {new_value} | next -> {self.head.data} ]")
        else:
            print(f"[ {new_value} | next -> None ]")

        print("\nStep 3: Update head to new node")
        print(f"head -> {new_value}")

        print("\nFinal List Structure:")
        self.insert_at_beginning(new_value)
        self.display()


# -----------------------------------------
# MAIN PROGRAM
# -----------------------------------------
if __name__ == "__main__":

    # --- Activity 1 Test ---
    numbers = [5, 10, 15, 20]
    print("ACTIVITY 1:")
    print("List:", numbers)
    print("Total Sum:", total_sum(numbers))

    print("\n--------------------------------------")

    # --- Activity 2 Test ---
    print("\nACTIVITY 2:")

    ll = LinkedList()
    ll.insert_at_beginning(30)
    ll.insert_at_beginning(20)
    ll.insert_at_beginning(10)

    print("Current Linked List:")
    ll.display()

    # Show full trace of inserting at head
    ll.show_head_insertion_diagram(5)
