class Solution(object):
    def isHappy(self, n):
        """
        :type n: int
        :rtype: bool
        """
        seen = set()
        while n != 1:
            summ = 0
            while n:
                summ+= (n%10)**2
                n = n//10
            n = summ
            if n in seen:
                return False
            seen.add(n)
        return True
'''Сложность O(log n)'''
