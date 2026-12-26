def move_zeroes(nums: list[int]) -> None:
    write = 0

    for read in range(len(nums)):
        if nums[read] != 0:
            nums[write], nums[read] = nums[read], nums[write]
            write += 1


nums = [0, 1, 0, 3, 12]

move_zeroes(nums)

print(nums)