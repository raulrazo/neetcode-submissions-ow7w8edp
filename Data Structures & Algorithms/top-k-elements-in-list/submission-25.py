class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)

        freqs = [[] for _ in range(len(nums) + 1)]

        for num, cnt in counts.items():
            freqs[cnt].append(num)

        res = []

        for freq in reversed(freqs):
            for i in range(len(freq)):
                res.append(freq[i])
                if len(res) == k:
                    return res