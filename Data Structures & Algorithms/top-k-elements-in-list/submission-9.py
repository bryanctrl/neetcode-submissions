class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        buckets = [[] for i in range(len(nums) + 1)]
        output = []

        for n in nums:
            counts[n] = 1 + counts.get(n, 0)
        
        for num, freq in counts.items():
            buckets[freq].append(num)

        for i in range(len(buckets) - 1, 0, -1):
            for num in buckets[i]:
                output.append(num)
            
                if len(output) == k:
                    return output