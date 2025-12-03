# <!-- Name: OLALEYE INIOLUWA EMMANUEL
# Matriculation Number: 230502047
# Department: Computer Science
# College: CONAS
# Course Code: CSC 301
# Course Title: Data Structure 

# 			ASSIGNMENT 2 (SOLUTIONS)
# 1)	Difference between Queue and Stack?

# Solution

# 1. Order of Processing:
# •	Stack: Uses LIFO (Last In, First Out)
# •	Queue: Uses FIFO (First In, First Out)

# 2. Insertion and Removal Points:
# •	Stack: Both insert (push) and remove (pop) from the same end (top).
# •	Queue: Insert (enqueue) at the rear and remove (dequeue) from the front.

# 3. Structure Behaviour:
# •	Stack: Behaves like a stack of plates — last placed is first to be removed.
# •	Queue: Behaves like a line of people — first person in line is served first.

# 4. Main Operations:
# •	Stack: push, pop, peek.
# •	Queue: enqueue, dequeue, front, rear.

# 5. Applications:
# •	Stack: Used for function calls, undo operations, expression evaluation.
# •	Queue: Used for scheduling tasks, managing requests, printing jobs, buffering.


# 2)	Time Complexity of Stack and Queue?

# Solution

# 1. Stack
# Operations:
# 1.	Push (add an element)
# o	Array-based stack:
# 	Usually O(1) if there is space.
# 	If array needs resizing, worst-case O(n), but amortized O(1).
# o	Linked-list stack:
# 	Always O(1) because you just add a node at the head.
# 2.	Pop (remove top element)
# o	Array-based: O(1)
# o	Linked-list: O(1)
# 3.	Peek/Top (view top element)
# o	Both O(1)


# Summary for Stack:
# Operation	Array-based	Linked-list
# Push	O(1) amortized	O(1)
# Pop	O(1)	O(1)
# Peek	O(1)	O(1)


# 2. Queue
# Operations:
# 1.	Enqueue (add element at rear)
# o	Array-based queue:
# 	If using a simple array and shifting elements: O(n) (because of shifting).
# 	If using circular array, O(1).
# o	Linked-list queue:
# 	O(1) (just add node at rear pointer).
# 2.	Dequeue (remove element from front)
# o	Array-based queue:
# 	Simple array: O(n) (shift elements).
# 	Circular array: O(1)
# o	Linked-list queue:
# 	O(1) (just remove node from front pointer).
# 3.	Peek/Front (view front element)
# o	Both O(1)


# Summary for Queue:
# Operation	Array-based (circular)	Linked-list
# Enqueue	O(1)	O(1)
# Dequeue	O(1)	O(1)
# Peek	O(1)	O(1)
#  -->
