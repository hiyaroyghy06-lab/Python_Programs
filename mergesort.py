def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left_half = merge_sort(arr[:mid])
    right_half = merge_sort(arr[mid:])

    return merge(left_half, right_half)

def merge(left, right):
    sorted_array = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            sorted_array.append(left[i])
            i += 1
        else:
            sorted_array.append(right[j])
            j += 1

    sorted_array.extend(left[i:])
    sorted_array.extend(right[j:])
    
    return sorted_array

if __name__ == "__main__":
    input_s = input("Enter the elements of the array: ")

    input_list = input_s.split()

    arr = []
    for val in input_list:
        arr.append(int(val))

    print("Original array:", arr)

    sorted_arr = merge_sort(arr)

    print("Sorted array:", sorted_arr)

