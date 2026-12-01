class Solution(object):
    def topKFrequent(self, nums, k):
        dic = {}
        for n in nums:
            dic[n] = 1 + dic.get(n,0)
        arr = []
        for n, freq in dic.items():
            arr.append([freq,n])   
        arr.sort()
        res = []
        while len(res) < k:
            res.append(arr.pop()[1])  
        return res     
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        