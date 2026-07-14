# Time: read/update O(1), traverse/max O(n), insert O(n)
arr_marks=[70,80,60,90,75]
print("Before",arr)

# Read a value at a given index 
def read_value(arr, index):
    return arr[index]

# Update a value at a given index
def update_value(arr, index, value):
    arr[index] = value

# Traverse and print all values
def print_all(arr):
    for mark in arr:
        print(mark, end=" ")
    print() 

# Find the maximum value
def find_max(arr):
    max_value = arr[0]
    for mark in arr:
        if mark > max_value:
            max_value = mark
        
    return max_value

# Insert a value at a given index
def insert_value(arr, index, value):
    arr.append(None)
    for i in range(len(arr) - 1, index, -1):
        arr[i] = arr[i - 1]
    arr[index] = value



print("Read index 2", read_value(arr_marks, 2))

print("array before update", arr_marks)
update_value(arr_marks, 2, 70)

print_all(arr_marks)

print("Max mark", find_max(arr_marks))

print("Before insertion")
print_all(arr_marks)
insert_value(arr_marks, 1, 99)
print("After")
print_all(arr_marks)
