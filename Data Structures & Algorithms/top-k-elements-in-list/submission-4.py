from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        hashmap = {}
        for num in nums:
            hashmap[num] = hashmap.get(num,0) + 1

        
        sorted_hash = sorted(hashmap.items(), key = lambda x: x[1], reverse = True)
        
        result = [pair [0] for pair in sorted_hash]

        return result[:k]
        