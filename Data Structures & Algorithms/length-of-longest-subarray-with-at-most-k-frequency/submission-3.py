class Solution:
    def maxSubarrayLength(self, nums: List[int], k: int) -> int:
        if k == 0:
            return 0
        l = r = 0
        n = len(nums)
        counts = defaultdict(int)
        res = 0
        while r < n:
            if counts[nums[r]] < k:
                counts[nums[r]] += 1
                r += 1
            res = max(res, r - l)
            while r < n and counts[nums[r]] == k:
                counts[nums[l]] -= 1
                l += 1
            res = max(res, r - l)
        return res