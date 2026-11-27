class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        res = (len(set(nums))!=len(nums))
        return res
'''Сложность O(n)'''
