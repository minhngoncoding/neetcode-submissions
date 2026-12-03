class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}

        for num in nums:
            count[num] = count.get(num,0) + 1

        bucket = [[] for _ in range(len(nums) + 1)]

        for num, count_value in count.items():
            bucket[count_value].append(num)

        j = len(nums)
        result = []

        while k > 0:
        
            for value in bucket[j]:
                result.append(value)
                k -= 1
                if k == 0:
                    break
            j -= 1

        return result