class Solution:
    def topKFrequent(self, nums: List[int], k: int):
        count = defaultdict(int)
        frequency = [[] for _ in range(len(nums) + 1)]

        for n in nums:
            count[n] += 1

        for num, freq in count.items():
            frequency[freq - 1].append(num)

        res = []
        for i in range(len(frequency) - 1 , -1, -1):
            for n in frequency[i]:
                res.append(n)
                if len(res) == k:
                    return res
