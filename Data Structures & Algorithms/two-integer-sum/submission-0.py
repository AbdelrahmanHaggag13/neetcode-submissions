class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen={}
        for i,value in enumerate(nums):
            remain=target-value
            if remain in seen :
                return [seen[remain],i]
            seen[value]=i
