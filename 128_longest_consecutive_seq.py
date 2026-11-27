class Solution(object):
    def longestConsecutive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        res = 0
        seen = set(nums)
        for x in seen:
            if x-1 not in seen:
                k=x
                c=0
                while k in seen:
                    c+=1
                    k+=1
                res = max(c,res)
        return res
'''Сложность O(n)'''
