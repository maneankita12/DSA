"""
LeetCode 2390. Removing Stars From a String  (Medium)
Link: https://leetcode.com/problems/removing-stars-from-a-string/

Problem: A string has letters and stars '*'. Each star removes ITSELF and
the closest non-removed letter to its LEFT. Return the final string.
The input guarantees every star has a letter to remove.
"""


class Solution:

    # Approach 1: Brute Force (simulate the deletions)
    # Idea:
    #   Find the FIRST star and slice out it and the letter before it.
    #   Repeat until no stars are left.
    #   The leftmost star only has letters before it, so s[i - 1] is
    #   always a real letter, never another star.
    #
    # TC: O(n^2)  : up to n/2 stars, each index() and slice is O(n)
    # SC: O(n)    : each slice builds a new string
    def removeStars_bruteforce(self, s: str) -> str:
        while '*' in s:
            i = s.index('*')
            s = s[:i - 1] + s[i + 1:]
        return s

    # Approach 2: Stack (Standard)
    # Idea:
    #   Type the string into a box: letters are pushed, each star is a
    #   backspace that pops the most recent letter. Whatever is left in
    #   the stack at the end is the answer.
    #
    # No empty stack check before pop(): the problem guarantees every star
    #   has a letter to remove (unlike Valid Parentheses, where invalid
    #   input was possible).
    #
    # TC: O(n)  : each character pushed or popped once
    # SC: O(n)  : the stack
    def removeStars(self, s: str) -> str:
        stack = []
        for c in s:
            if c == '*':
                stack.pop()
            else:
                stack.append(c)
        return "".join(stack)

if __name__ == "__main__":
    sol = Solution()
    tests = [
        ("leet**cod*e", "lecoe"),
        ("erase*****", ""),
        ("abc", "abc"),
        ("ab*c*", "a"),
        ("a*b*c", "c"),
    ]
    for s, expected in tests:
        results = (
            sol.removeStars_bruteforce(s),
            sol.removeStars(s),
        )
        status = "OK" if all(r == expected for r in results) else "MISMATCH"
        print(f"{status}  {s!r}: {results}  expected {expected!r}")