"""
Two Sum
---------
Pattern: Arrays & Hashing
Difficulty: Easy

Description:
Given an array of integers `nums` and an integer `target`, return the indices
of the two numbers such that they add up to `target`.

You may assume that each input would have exactly one solution, and you may
not use the same element twice. You can return the answer in any order.

Example:
Input: nums = [2,7,11,15], target = 9
Output: [0,1]

Constraints:
- 2 <= len(nums) <= 10^5
- -10^9 <= nums[i] <= 10^9
- -10^9 <= target <= 10^9

Solutions:
- Hash-map (one-pass): store value -> index and check complement while
  iterating. Time O(n), space O(n).
- Brute-force: check all pairs. Time O(n^2), space O(1).

Time complexity: O(n) for hash-map solution.
Space complexity: O(n) extra for the hash-map.
"""


from typing import List, Optional, Tuple


def two_sum(nums: List[int], target: int) -> List[int]:
    """One-pass hash-map solution.

    Returns indices [i, j] such that nums[i] + nums[j] == target.
    Raises ValueError if no solution exists (not expected per problem statement).
    """
    seen = {}
    for i, v in enumerate(nums):
        complement = target - v
        if complement in seen:
            return [seen[complement], i]
        seen[v] = i
    raise ValueError("No two sum solution")


def two_sum_bruteforce(nums: List[int], target: int) -> Optional[List[int]]:
    """Brute-force pair check (useful for tests or verification)."""
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] + nums[j] == target:
                return [i, j]
    return None


if __name__ == "__main__":
    examples = [
        (([2, 7, 11, 15], 9), [0, 1]),
        (([3, 2, 4], 6), [1, 2]),
        (([3, 3], 6), [0, 1]),
    ]

    for (nums, target), expected in examples:
        out = two_sum(nums, target)
        print(f"nums={nums} target={target} -> {out} (expected {expected})")
