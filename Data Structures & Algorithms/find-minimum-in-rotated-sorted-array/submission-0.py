class Solution:
    def findMin(self, nums: List[int]) -> int:

        result =[]
        for num in nums:
            if len(result)>0 and num < result[-1]:
                return num
            else:
                result.append(num)

        print(result)
        return result[0]
        