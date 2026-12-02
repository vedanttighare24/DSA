class Solution(object):
    def topKFrequent(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        freq = {}
        result =[]

        for num in nums:
            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 1
        for key, value in sorted(freq.items(), key=lambda x: x[1], reverse=True):
            if len(result) < k:
                result.append(key)

        return result

        return result            
