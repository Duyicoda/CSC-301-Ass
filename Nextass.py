#Using recurssion get the sum of the first ten numbers
def sum_of_numbers(n):
    if n == 1:
        return 1
    else:
        return n + sum_of_numbers(n - 1)
result = sum_of_numbers(10)
print("The sum of the first ten numbers is:", result)

#Write a program to get a fibonacci series of 8
def fibonacci_series(n):
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    else:
        series = fibonacci_series(n - 1)
        series.append(series[-1] + series[-2])
        return series
fib_series = fibonacci_series(8)
# print("The Fibonacci series of 8 is:", fib_series)

#Inserting 10 into a dynamic array of capacity of 2
class DynamicArray:
    def _init_(self):
        self.capacity = 2
        self.size = 0
        self.array = [None] * self.capacity

    def insert(self, value):
        if self.size == self.capacity:
            self._resize()
        self.array[self.size] = value
        self.size += 1

    def _resize(self):
        self.capacity *= 2
        new_array = [None] * self.capacity
        for i in range(self.size):
            new_array[i] = self.array[i]
        self.array = new_array

    def _str_(self):
        return str([self.array[i] for i in range(self.size)])
dynamic_array = DynamicArray()
for i in range(10):
    dynamic_array.insert(i)
print("Dynamic Array after inserting 10 elements:", dynamic_array)

#Inserting 20 into a dynamic array of capacity of 2
dynamic_array_20 = DynamicArray()
for i in range(20):
    dynamic_array_20.insert(i)
print("Dynamic Array after inserting 20 elements:", dynamic_array_20)


#Inserting 30 into a dynamic array of capacity of 2
dynamic_array_30 = DynamicArray()
for i in range(30):
    dynamic_array_30.insert(i)
print("Dynamic Array after inserting 30 elements:", dynamic_array_30)

#Inserting 40 into a dynamic array of capacity of 2
dynamic_array_40 = DynamicArray()
for i in range(40):
    dynamic_array_40.insert(i)
print("Dynamic Array after inserting 40 elements:", dynamic_array_40)

#Inserting 50 into a dynamic array of capacity of 2
dynamic_array_50 = DynamicArray()
for i in range(50):
    dynamic_array_50.insert(i)
print("Dynamic Array after inserting 50 elements:", dynamic_array_50)

# Perform a linear search on an array with values: 2,5,7,10,14,20. Target is 10
def linear_search(array, target):
    for index, value in enumerate(array):
        if value == target:
            return index
    return -1
array = [2, 5, 7, 10, 14, 20]
target = 10
result = linear_search(array, target)
if result != -1:
    print(f"Target {target} found at index {result}.")
else:
    print(f"Target {target} not found in the array.")
    
    #Trace the binary search on [1,3,5,7,9,11,13]. Trget is 9
def binary_search(array, target):
    left, right = 0, len(array) - 1
    while left <= right:
        mid = (left + right) // 2
        if array[mid] == target:
            return mid
        elif array[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
array = [1, 3, 5, 7, 9, 11, 13]
target = 9
result = binary_search(array, target)
if result != -1:
    print(f"Target {target} found at index {result}.")
else:
    print(f"Target {target} not found in the array.")

    #State the time and space complexity of the above searches
# Linear Search:
# Time Complexity: O(n) - In the worst case, we may have to check each element once.
# Space Complexity: O(1) - We use a constant amount of space.
# Binary Search:
# Time Complexity: O(log n) - The search space is halved with each step.
# Space Complexity: O(1) - We use a constant amount of space.