def longest_consecutive(nums):
    nums = list(set(nums))
    nums.sort()
    longest = count = 1
    for i in range(1, len(nums)):
        if nums[i] == nums[i-1] + 1:
            count += 1
            longest = max(longest, count)
        else:
            count = 1
    return longest

nums = list(map(int, input("Enter numbers separated by space:\n").split()))
print("Longest Consecutive Sequence Length:", longest_consecutive(nums))
