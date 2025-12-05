def bubble_sort(arr):
    n = len(arr)
    
    for i in range(n):
        for j in range(0, n - i - 1):

            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                
input_str = input("Enter the elements of the array separated by spaces: ")

input_list = input_str.split()
arr = []
for val in input_list:
    arr.append(int(val))

print("Original array:", arr)

bubble_sort(arr)

print("Sorted array:", arr)
