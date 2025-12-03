# Five difference between queue and stack and find out the time complexity of both
# 1:
#  Stack works with a last in first out order (LIFO) or first in last out(FILO) order
# While
#  Queue works with a first in first out order (FIFO) or last in last out order (LILO)
# 2:
# Insertion operation in stack is called push (i.e the elements are added to the top of the structure)
#While
# Insertion operation in queue is called enqueue (i.e the elements are added to the rear of the structure)
# 3:
# Deletion operation in stack is called pop (i.e the elements are removed from the top of the structure)
#While
# Deletion operation in queue is called dequeue (i.e the elements are removed from the front of the structure)
# 4:
# In stack, insertion and deletion operations are performed at one end only (top)
#While
# In queue, insertion is performed at the rear end and deletion is performed at the front
# 5:
# Stack is used in undo operations, function calls, back tracking, e.t.c
#While
# Queue is used in scheduling processes, printing jobs, e.t.c
# Time Complexity:
# For Stack:
# 1. Push operation: O(1)
# 2. Pop operation: O(1)
# 3. Peek/Top operation: O(1)
# For Queue:
# 1. Enqueue operation: O(1)
# 2. Dequeue operation: O(1)
# 3. Peek/Front operation: O(1)
#Space Complexity:
# Both stack and queue have a space complexity of O(n), where n is the number of elements stored in the data structure.