
from collections import Counter

class Solution:
    def minDeletion(self, s, k):
        freq = sorted(Counter(s).values())

        remove = max(0, len(freq) - k)

        return sum(freq[:remove])
