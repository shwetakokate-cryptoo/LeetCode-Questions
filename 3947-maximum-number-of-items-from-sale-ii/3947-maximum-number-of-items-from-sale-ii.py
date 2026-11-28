
class Solution:
    def maximumSaleItems(self, items, budget):
        n = len(items)

        max_factor = max(f for f, p in items)
        freq = [0] * (max_factor + 1)

        for f, p in items:
            freq[f] += 1

        gain = [0] * (max_factor + 1)

        for f in range(1, max_factor + 1):
            for j in range(f, max_factor + 1, f):
                gain[f] += freq[j]

            gain[f] -= freq[f] > 0

        min_price = min(p for f, p in items)

        candidates = []

        for f, p in items:
            if gain[f] > 0 and p < 2 * min_price:
                candidates.append((p, gain[f]))

        candidates.sort()

        ans = 0

        for price, count in candidates:
            take = min(count, budget // price)
            ans += 2 * take
            budget -= take * price

        ans += budget // min_price

        return ans
