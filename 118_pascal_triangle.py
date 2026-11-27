class Solution(object):
    def generate(self, numRows):
        """
        :type numRows: int
        :rtype: List[List[int]]
        """
        res = [[1]*(i+1) for i in range(numRows)]
        for i in range(2, numRows):
            for n in range(1, i):
                res[i][n] = res[i-1][n-1] + res[i-1][n]
        return res
'''Сложность O(n^2)'''
