def first_position(nums, target):
    low, high = 0, len(nums) - 1
    ans = -1

    while low <= high:
        mid = (low + high) // 2

        if nums[mid] == target:
            ans = mid
            high = mid - 1  
        elif nums[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return ans


def last_position(nums, target):
    low, high = 0, len(nums) - 1
    ans = -1

    while low <= high:
        mid = (low + high) // 2

        if nums[mid] == target:
            ans = mid
            low = mid + 1    
        elif nums[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return ans


def searchRange(nums, target):
    return [first_position(nums, target), last_position(nums, target)]

nums = [1, 2, 2, 2, 3, 4, 5]
target = 2

print(searchRange(nums, target))