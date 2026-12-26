SAME DIRECTION TWO POINTERS

Recognition:
- Sorted array with duplicates
- In-place filtering or modification
- O(1) auxiliary space required

Pattern:
write = 0
for read in range(1, len(nums)):
    if nums[read] != nums[write]:
        write += 1
        nums[write] = nums[read]
return write + 1

Handle empty input first.

Complexity: O(n) time, O(1) auxiliary space.

Common mistakes:
- Returning write instead of write + 1
- Forgetting empty input
- Moving write for duplicates
- Assuming elements after k must be removed

Interview recall:
Read pointer explores; write pointer stores valid elements.
In-place modification avoids proportional extra storage.