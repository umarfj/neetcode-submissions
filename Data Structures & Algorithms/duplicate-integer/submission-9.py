class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        empty_array = []
        for num in nums:
            if num in empty_array:
                return True
            else:
                empty_array.append(num)
        return False