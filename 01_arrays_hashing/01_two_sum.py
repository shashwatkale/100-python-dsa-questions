"""
Problem #1 — Two Sum (Boilerplate)

Pattern: Arrays & Hashing
Difficulty: Easy

LeetCode: https://leetcode.com/problems/two-sum/

Problem description
-------------------
Given an array of integers `nums` and an integer `target`, return the indices
of the two numbers such that they add up to `target`.

You may assume each input has exactly one solution and you may not use the
same element twice. Return indices in any order.

Example
-------
Input:
nums = [2, 7, 11, 15]
target = 9

Output:
[0, 1]

Constraints
-----------
- 2 <= len(nums) <= 10^5
- -10^9 <= nums[i] <= 10^9
- -10^9 <= target <= 10^9

Instructions
------------
- This file contains the problem statement and a function signature only.
- Do NOT include solution code in this file unless explicitly asked.
- Use the tests/ folder to add unit tests when you are ready to validate a
  solution.

Boilerplate
-----------
Fill `two_sum` with your implementation. Keep the function signature
unchanged so tests can import it.
"""


def two_sum(nums, target):
    """
    Return indices of two numbers whose sum equals target.
    TODO: implement solution when you are ready to solve this problem.
    """
    # TODO: implement solution
    pass


if __name__ == "__main__":
    # Simple ad-hoc runner — used only for quick manual checks.
    test_cases = [
        ([2, 7, 11, 15], 9),
    ]

    for nums, target in test_cases:
        print(f"nums={nums}, target={target} -> {two_sum(nums, target)}")
