# Number 4:
# Activity 1:
def total_sum(arr):
    total = 0
    for i in arr:
        total += i
    return total
# Time complexity: 0(n)
# The time complexity of the function is 0(n) because it processes each element in the list exactly once.
# The function starts with a total of zero and then moves through the list item by item, adding each value to the total.
# Since every elemnt must be visited, the amount of time the function increases in direct proportion to the number of elements in the list.
# No extra memory grows with the input size, so the space used stays constant at 0(1). 

#Number 6:
#Question 1:
#What are the key differences between primitive data types and abstract data types?
#Answer:
#First difference: Definition
#  Premitive data types are basic built-in data types provided by a programming language, such as integers, floats, characters, and booleans.
# Abstract data types are user-defined models that specify what operation can be performed, not how they are implemented. Examples include lists, stacks, queues, and trees.
#Second difference: Memory size
#In premitive data type, the memory size is fixed and determined by the data type itself.
#In abstract data type, the memory size can be dynamic and can grow or shrink based on the number of elements stored in the data structure.

#Question 2:
#Why are arrays considered static, and lilnked lists considered dynamic?
#Answer:
#Arrays are considered static because :
# 1: The size is fixed (i.e when you create an array, you must specify its size (e.g 10 elements) and the size cannot change during program execution.)
# 2: Continuous memory allocation: The array elements are stored next to each other in memory, so the system must allocate a large fixed block of memory at once.
# 3: It is difficult to resize.

#Why linked lists are considered dynamic because:
#1: Size can grow or shrink: You can add or remove nodes anytime, and the size adjusts automatically.
#2: New nodes can be stored anywhere in memory.
#3: Easy to insert and delete: no shifting or resizing -just update links. This makes linked lists more flexible.

#Question 3:
# In what situations would you prefer a linked list over an array?
#Answer:
#1: When you need frequent insertions and deletions.
#2: When the size of the data set is unknown or changes frequently.
#3: When memory availability is scattered.

#Question 4:
# Give real-world examples where each of the following would be useful:
#. Stack
#.Queue
# Linked List
#Answer:
# Stack:
# 1: Plate stack in a kitchen
# 2: Undo/Redo in word processors
# 3: Browser back button
# Queue:
# 1: Waiting line at a bank or supermarket
# 2: Bus stop queue
# 3: Customer support call line
# Linked List:
# 1: Music playlist
# 2: Train Coaches (Carriages)
# 3: Web browser history