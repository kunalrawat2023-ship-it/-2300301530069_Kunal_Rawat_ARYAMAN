def search_nearly_sorted(arr, key):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == key:
            return mid
        if mid - 1 >= low and arr[mid - 1] == key:
            return mid - 1

        if mid + 1 <= high and arr[mid + 1] == key:
            return mid + 1

        if key < arr[mid]:
            high = mid - 2
        else:
            low = mid + 2

    return -1
arr = [10, 3, 40, 20, 50, 80, 70]
key = 40
result=search_nearly_sorted(arr, key)
print(result)