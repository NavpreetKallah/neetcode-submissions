class Solution:
    def findContentChildren(self, g: List[int], s: List[int]) -> int:
        g.sort(reverse=True)
        s.sort(reverse=True)

        res = 0
        largest = 0
        for child in g:
            if largest < len(s) and child <= s[largest]:
                res += 1
                largest += 1

        return res

