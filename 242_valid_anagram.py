class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        if len(s)!=len(t):
            return False
        letters = dict()
        for letter in s:
            letters[letter] = letters.get(letter, 0) + 1
        for letter in t:
            letters[letter] = letters.get(letter, 0) - 1
        return all(i==0 for i in letters.values())
'''Сложность O(n)'''
