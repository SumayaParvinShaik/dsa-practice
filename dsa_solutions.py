# Simple Sorting & Searching Examples

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

def main():
    numbers = [64, 25, 12, 22, 11]
    print("Original:", numbers)

    sorted_list = bubble_sort(numbers.copy())
    print("Bubble Sorted:", sorted_list)

    target = 22
    print("Linear Search of", target, ":", linear_search(numbers, target))
    print("Binary Search of", target, "in sorted list:", binary_search(sorted_list, target))

if __name__ == "__main__":
    main()
