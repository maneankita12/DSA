"""
LeetCode 1768. Merge Strings Alternately

Problem: Merge word1 and word2 by taking letters in turn, starting with
word1. If one word is longer, add its remaining letters to the end.
"""

from itertools import zip_longest


class Solution:
    # Approach 1: Two Pointers
    # Idea:
    #   One pointer per word. Each round, take a letter from word1 if it
    #   has any left, then from word2 if it has any left. Loop while EITHER
    #   word has letters (`or`); once the shorter word runs out, its `if`
    #   stops firing and the longer word's letters keep being added.
    #
    # TC: O(m + n)  : every letter added once
    # SC: O(m + n)  : the output
    def mergeAlternately_twopointers(self, word1: str, word2: str) -> str:
        i = j = 0
        result = []
        while i < len(word1) or j < len(word2):
            if i < len(word1):
                result.append(word1[i])
                i += 1
            if j < len(word2):
                result.append(word2[j])
                j += 1
        return "".join(result)

    # Approach 2: One Index 
    # Idea:
    #   In Approach 1, i and j are always equal, so one index is enough.
    #   Loop up to the LONGER length and skip a word once i passes its end.
    #
    # TC: O(m + n)
    # SC: O(m + n)
    def mergeAlternately(self, word1: str, word2: str) -> str:
        result = []
        for i in range(max(len(word1), len(word2))):
            if i < len(word1):
                result.append(word1[i])
            if i < len(word2):
                result.append(word2[i])
        return "".join(result)

    # Approach 3: zip + Leftovers
    # Idea:
    #   zip(word1, word2) pairs letters by position and STOPS at the
    #   shorter word, which handles the alternating part. Then add the
    #   tails: word1[len(word2):] and word2[len(word1):]. At most one of
    #   them is non-empty; the other is "", so adding both is safe.
    #
    # TC: O(m + n)
    # SC: O(m + n)
    def mergeAlternately_zip(self, word1: str, word2: str) -> str:
        merged = "".join(a + b for a, b in zip(word1, word2))
        return merged + word1[len(word2):] + word2[len(word1):]


    # Approach 4: zip_longest One-Liner
    # Idea:
    #   zip_longest keeps going until the LONGER word runs out, filling
    #   gaps with fillvalue="". For "ab", "pqrs":
    #   ("a","p"), ("b","q"), ("","r"), ("","s") -> "apbqrs"
    #
    # TC: O(m + n)
    # SC: O(m + n)
    def mergeAlternately_oneliner(self, word1: str, word2: str) -> str:
        return "".join(a + b for a, b in zip_longest(word1, word2, fillvalue=""))


# Quick local test (LeetCode ignores this part)
if __name__ == "__main__":
    sol = Solution()
    tests = [
        ("abc", "pqr", "apbqcr"),
        ("ab", "pqrs", "apbqrs"),
        ("abcd", "pq", "apbqcd"),
        ("a", "b", "ab"),
        ("x", "yzw", "xyzw"),
    ]
    for w1, w2, expected in tests:
        results = (
            sol.mergeAlternately_twopointers(w1, w2),
            sol.mergeAlternately(w1, w2),
            sol.mergeAlternately_zip(w1, w2),
            sol.mergeAlternately_oneliner(w1, w2),
        )
        status = "OK" if all(r == expected for r in results) else "MISMATCH"
        print(f"{status}  {w1!r} + {w2!r}: {results}  expected {expected!r}")