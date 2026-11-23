"""
Problem: Every element in nums appears exactly TWICE except for one,
which appears once. Find that single one.
Requirement: O(n) time and O(1) extra space.
"""

from functools import reduce
import operator


class Solution:

    # Approach 1: Brute Force (count each number)
    #   For each number, count how many times it appears in the whole
    #   list. nums.count(x) scans the entire list, so this is a loop
    #   inside a loop.
    # TC: O(n^2)  : n numbers, each count is O(n)
    # SC: O(1)
    def singleNumber_bruteforce(self, nums: list[int]) -> int:
        for x in nums:
            if nums.count(x) == 1:
                return x

    # Approach 2: Sort, then check pairs
    #   After sorting, each pair sits side by side: [1,1,2,2,4].
    #   Step two at a time. The first pair that doesn't match starts with
    #   the single number. If every pair matches, it's the last element.
    # TC: O(n log n)  : the sort
    # SC: O(1) extra
    def singleNumber_sort(self, nums: list[int]) -> int:
        nums.sort()
        for i in range(0, len(nums) - 1, 2):
            if nums[i] != nums[i + 1]:
                return nums[i]
        return nums[-1]


    # Approach 3: Hash Map Count
    #   Count every number (same as Top K Frequent), then return the one
    #   whose count is 1.
    #
    # TC: O(n)
    # SC: O(n)  : the dict
    def singleNumber_hashmap(self, nums: list[int]) -> int:
        count = {}
        for x in nums:
            count[x] = count.get(x, 0) + 1
        for x, c in count.items():
            if c == 1:
                return x

    # Approach 4: Set (add on first sighting, remove on second)
    #   Each paired number goes in once and comes out once. The only
    #   number left in the set at the end is the single one.
    # TC: O(n)
    # SC: O(n)  : the set
    def singleNumber_set(self, nums: list[int]) -> int:
        seen = set()
        for x in nums:
            if x in seen:
                seen.remove(x)
            else:
                seen.add(x)
        return seen.pop()


    # Approach 5: Math Trick
    #   set(nums) keeps one copy of each number. Doubling its sum counts
    #   every number twice, one more time than the single number really
    #   appears. Subtracting the real sum leaves just that number.
    # TC: O(n)
    # SC: O(n)  : the set
    def singleNumber_math(self, nums: list[int]) -> int:
        return 2 * sum(set(nums)) - sum(nums)


    # Approach 6: XOR (Optimal, meets the requirement)
    #   XOR every number into result. Pairs cancel (x ^ x = 0), order
    #   doesn't matter, and 0 ^ x = x, so only the single number remains.
    #
    # Trace [4,1,2,1,2] in binary:
    #   000 ^ 100 = 100 (4)
    #   100 ^ 001 = 101 (5)
    #   101 ^ 010 = 111 (7)
    #   111 ^ 001 = 110 (6)
    #   110 ^ 010 = 100 (4)   -> 4
    #   Regrouped: 4 ^ (1^1) ^ (2^2) = 4 ^ 0 ^ 0 = 4
    #
    # TC: O(n)  : one pass
    # SC: O(1)  : one variable
    def singleNumber(self, nums: list[int]) -> int:
        result = 0
        for x in nums:
            result ^= x
        return result

    # Approach 7: XOR One liner
    #
    # TC: O(n)
    # SC: O(1)
    def singleNumber_oneliner(self, nums: list[int]) -> int:
        return reduce(operator.xor, nums)


if __name__ == "__main__":
    sol = Solution()
    tests = [
        ([2, 2, 1], 1),
        ([4, 1, 2, 1, 2], 4),
        ([1], 1),
        ([-1, 3, -1], 3),
        ([0, 7, 7], 0),
    ]
    for nums, expected in tests:
        results = (
            sol.singleNumber_bruteforce(list(nums)),
            sol.singleNumber_sort(list(nums)),       # copy: sort changes the list
            sol.singleNumber_hashmap(list(nums)),
            sol.singleNumber_set(list(nums)),
            sol.singleNumber_math(list(nums)),
            sol.singleNumber(list(nums)),
            sol.singleNumber_oneliner(list(nums)),
        )
        status = "OK" if all(r == expected for r in results) else "MISMATCH"
        print(f"{status}  nums={nums}: {results}  expected {expected}")