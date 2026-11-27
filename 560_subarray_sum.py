class Solution(object):
    def subarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        res = 0
        total = 0
        seen = {0: 1}
        for i in nums:
            total += i
            res += seen.get(total - k, 0)
            seen[total] = seen.get(total, 0) + 1
        return res
'''Сложность O(n)'''
