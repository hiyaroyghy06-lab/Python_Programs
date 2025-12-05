def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    
    pivot = arr[-1]
    
    less_than_pivot = []
    equal_to_pivot = []
    greater_than_pivot = []
    
    for x in arr:
        if x < pivot:
            less_than_pivot.append(x)
        elif x == pivot:
            equal_to_pivot.append(x)
        else:
            greater_than_pivot.append(x)

    return quick_sort(less_than_pivot) + equal_to_pivot + quick_sort(greater_than_pivot)

if __name__ == "__main__":
    
    input_str = input("Enter the elements of the array: ")

    input_list = input_str.split()
    arr = []
    for val in input_list:
        arr.append(int(val))

    print("Original array:", arr)

    sorted_arr = quick_sort(arr)

    print("Sorted array:", sorted_arr)
