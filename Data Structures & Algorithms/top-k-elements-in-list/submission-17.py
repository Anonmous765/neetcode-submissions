from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = defaultdict(int)

        for num in nums:
            frequency[num] += 1

        
        buckets = [[] for _ in range(len(nums))]

        for num, count in frequency.items():
            buckets[count-1].append(num)
        
        k_values = []
        length = 0
        for i in reversed(range(len(buckets))):
            if buckets[i] != []:
                for num in buckets[i]:
                    k_values.append(num)
                    length += 1
                    if length == k:
                        return k_values

            

