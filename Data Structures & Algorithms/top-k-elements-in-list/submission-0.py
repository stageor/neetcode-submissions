class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for n in nums:
            if n in count:
                count[n] += 1
            else:
                count[n] = 1
        buckets = []
        for i in range(len(nums) + 1):
            buckets.append([])
        for n in count:
            buckets[count[n]].append(n)
        result = []
        for c in range(len(nums), 0, -1):
            for n in buckets[c]:
                result.append(n)
                if len(result) == k:
                    return result
        return result