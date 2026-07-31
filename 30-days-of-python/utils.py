def find_max(nums):
    max = nums[0]
    for num in range(len(nums)):
        if nums[num] > max:
            max = nums[num]
    print(f"Largest number = {max}")