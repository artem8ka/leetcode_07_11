class Solution(object):
    def findDisappearedNumbers(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        seen=set(nums)
        return [n for n in range(1,len(nums)+1) if n not in seen]
'''Сложность O(n)'''
