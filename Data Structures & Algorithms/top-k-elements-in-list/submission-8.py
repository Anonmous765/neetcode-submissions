class Solution:
    def topKFrequent(self, nums: List[int], k: int):
        count = defaultdict(int)
        for num in nums:
            count[num] += 1

        return [item[0] for item in sorted(count.items(), key=lambda item: item[1], reverse=True)[:k]]

