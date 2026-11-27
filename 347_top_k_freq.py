class Solution(object):
    def topKFrequent(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        dict1=dict()
        list1 = [[] for i in range(len(nums) + 1)]
        res = []
        for i in nums:
            dict1[i] = dict1.get(i,0) + 1
        for i in dict1:
            list1[dict1[i]].append(i)
        for i in range(len(list1)-1, 0, -1):
            res.extend(list1[i][:k])
            k -= len(list1[i])
            if k == 0:
                return res
'''Сложность O(n)'''
