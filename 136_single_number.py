class Solution(object):
    def singleNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        res = 2*sum(set(nums)) - sum(nums)
        return res
'''Сложность O(n)'''
