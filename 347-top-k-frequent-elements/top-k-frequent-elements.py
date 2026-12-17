class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        nums = sorted(nums)
        counts = dict()
        for i in nums:
            counts[i] = counts.get(i, 0) + 1
        
        counts = dict(sorted(counts.items(), key = lambda item: item[1], reverse = True))

        top_ele = list(counts)
        return top_ele[0:k]
        # return (counts.values()[0:k])

        

        