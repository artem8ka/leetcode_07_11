class Solution(object):
    def intersect(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        dict1 = dict()
        dict2 = dict()
        res = []
        for i in range(len(nums1)):
            dict1[nums1[i]] = dict1.get(nums1[i],0) +1
        for i in range(len(nums2)):
            dict2[nums2[i]] = dict2.get(nums2[i],0) +1
        for i in dict1:
            res += [i]*min(dict1[i],dict2.get(i,0))
        return res
'''Сложность O(n)'''
