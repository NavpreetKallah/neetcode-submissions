class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        counts = defaultdict(int)
        for num in nums:
            counts[abs(num)] += 1

        res = []
        for i in range(0, 10001):
            if counts[i]:
                res.append([i ** 2] * counts[i])

        return [x for xs in res for x in xs]