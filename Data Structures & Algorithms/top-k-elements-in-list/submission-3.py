class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = defaultdict(int)

        for num in nums:
            frequency[num] += 1

        sorted_items = sorted(frequency.items(), key=lambda x: x[1], reverse=True)

        result = [num[0] for num in sorted_items]
        return result[0:k]