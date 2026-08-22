import unittest
from ..01_two_sum import two_sum, two_sum_bruteforce

class TestTwoSum(unittest.TestCase):
    def test_examples(self):
        self.assertCountEqual(two_sum([2,7,11,15], 9), [0,1])
        self.assertCountEqual(two_sum([3,2,4], 6), [1,2])
        self.assertCountEqual(two_sum([3,3], 6), [0,1])

    def test_bruteforce_matches(self):
        cases = [
            ([1,2,3,4,5], 9),
            ([0,4,3,0], 0),
            ([-3,4,3,90], 0),
        ]
        for nums, target in cases:
            expected = two_sum_bruteforce(nums, target)
            self.assertIsNotNone(expected)
            self.assertCountEqual(two_sum(nums, target), expected)

if __name__ == '__main__':
    unittest.main()
