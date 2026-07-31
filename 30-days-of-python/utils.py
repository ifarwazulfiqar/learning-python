def find_max(nums):
    maximum = nums[0]
    for num in range(len(nums)):
        if nums[num] > maximum:
            maximum = nums[num]
    print(f"Largest number = {maximum}")
