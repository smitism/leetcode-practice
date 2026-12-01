class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        seen = set()
        duplicate = 0
        for i in nums :
            if i in seen:
                duplicate = i
            seen.add(i)

        missing = sum(range(1,len(nums)+1)) - ( sum(nums) - duplicate )

        return [duplicate,missing]