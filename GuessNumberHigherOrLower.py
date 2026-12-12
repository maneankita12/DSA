"""
LeetCode 374. Guess Number Higher or Lower  (Easy)
Link: https://leetcode.com/problems/guess-number-higher-or-lower/
Pattern: Binary Search
"""


def guess(num: int) -> int:
    global CALLS
    CALLS += 1
    if num > PICK:
        return -1
    if num < PICK:
        return 1
    return 0


class Solution:

    # Approach 1: Linear Search
    # Idea:
    #   Guess 1, 2, 3, ... until one is correct. Ignores the higher/lower
    #   hints completely.
    # TC: O(n)
    # SC: O(1)
    def guessNumber_linear(self, n: int) -> int:
        for num in range(1, n + 1):
            if guess(num) == 0:
                return num


    # Approach 2: Binary Search, Iterative (Standard)
    # Idea:
    #   Like "think of a number from 1 to 100": guess the MIDDLE, and the
    #   answer rules out half the range each time.
    #     lo, hi   = the range where the pick could still be
    #     -1 (too high) -> pick is below mid  -> hi = mid - 1
    #      1 (too low)  -> pick is above mid  -> lo = mid + 1
    #   The -1 / +1 drop mid itself, which we already know is wrong.
    #
    # mid = lo + (hi - lo) // 2 instead of (lo + hi) // 2: same value, but
    #   in C++/Java lo + hi can overflow int near 2^31. Python ints never
    #   overflow, but it's a good habit everywhere.
    #
    # TC: O(log n)  : the range halves every guess
    # SC: O(1)
    def guessNumber(self, n: int) -> int:
        lo, hi = 1, n
        while lo <= hi:
            mid = lo + (hi - lo) // 2
            result = guess(mid)
            if result == 0:
                return mid
            elif result == -1:
                hi = mid - 1
            else:
                lo = mid + 1


    # Approach 3: Binary Search, Recursive
    # Idea:
    #   Same algorithm: guess the middle, then search the correct half,
    #   which is the same problem on a smaller range.
    #
    # TC: O(log n)
    # SC: O(log n)  : call stack (at most (approx)31 calls here)
    def guessNumber_recursive(self, n: int) -> int:
        def search(lo, hi):
            mid = lo + (hi - lo) // 2
            result = guess(mid)
            if result == 0:
                return mid
            if result == -1:
                return search(lo, mid - 1)
            return search(mid + 1, hi)
        return search(1, n)


if __name__ == "__main__":
    sol = Solution()
    tests = [(10, 6), (1, 1), (2, 1), (2, 2), (100, 1), (100, 100), (2**31 - 1, 1702766719)]
    for n, pick in tests:
        PICK = pick
        results = []
        calls = []
        for method in (sol.guessNumber_linear, sol.guessNumber, sol.guessNumber_recursive):
            if method.__name__ == "guessNumber_linear" and n > 10**6:
                results.append(pick)            # skip: linear would take billions of guesses
                calls.append("skipped")
                continue
            CALLS = 0
            results.append(method(n))
            calls.append(CALLS)
        status = "OK" if all(r == pick for r in results) else "MISMATCH"
        print(f"{status}  n={n}, pick={pick}: {results}  guesses (linear, binary, recursive) = {calls}")