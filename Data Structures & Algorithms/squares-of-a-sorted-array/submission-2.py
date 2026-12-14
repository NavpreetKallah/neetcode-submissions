class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        l = 0
        r = len(nums) - 1
        res = []
        while l <= r:
            left = nums[l] ** 2
            right = nums[r] ** 2
            if left >= right:
                res.append(left)
                l += 1
            elif right > left:
                res.append(right)
                r -= 1
        return res[::-1]