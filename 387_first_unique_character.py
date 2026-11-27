class Solution(object):
    def firstUniqChar(self, s):
        """
        :type s: str
        :rtype: int
        """
        letters = dict()
        indexes = dict()
        for i in range(len(s)):
            letters[s[i]] = letters.get(s[i],0) + 1
            indexes[s[i]] = i
        for i in range(len(s)):
            if letters[s[i]]==1:
                return indexes[s[i]]
        return -1
'''Сложность O(n)'''
