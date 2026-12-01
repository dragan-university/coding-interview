# Remove more than two duplicates 
# [1, 1, 1, 2, 2, 3] -> [1, 1, 2, 2, 3]
#
# Client: Apple

def ai_remove_duplicates(nums):
    if not nums:
        return 0

    write_index = 1
    count = 1

    for read_index in range(1, len(nums)):
        if nums[read_index] == nums[read_index - 1]:
            count += 1
        else:
            count = 1

        if count <= 2:
            nums[write_index] = nums[read_index]
            write_index += 1

    return write_index

def remove_duplicates(nums):
    num_count = {}

    index = 0
    count = len(nums)
    while index < count:
        num = nums[index]
        print(f"Processing {num}[{index}]: {nums}")
        if num in num_count:
            if num_count[num] < 2:
                num_count[num] += 1
            else:
                nums.pop(index)
                index -= 1  # Adjust index after removal
                count -= 1  # Decrease count since we removed an element
                print(f"Removed duplicate {num}[{index + 1}]: {nums}")
        else:
            num_count[num] = 1

        index += 1


def test_driver(nums, expected):
    print(f"Input: {nums}")
    remove_duplicates(nums)
    print(f"Output: {nums}")
    assert nums == expected, f"Expected: {expected}, but got: {nums}"
    print("Test passed!")

#test_driver([1, 1, 1, 2, 2, 3], [1, 1, 2, 2, 3])
test_driver([0, 3, 1, 1, 2, 3, 1, 1, 0, 3], [0, 3, 1, 1, 2, 3, 0])