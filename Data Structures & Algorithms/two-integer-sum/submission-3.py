class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        index_p = {}
        for i in range(len(nums)):
            if nums[i] not in index_p:
                index_p[nums[i]] = i
            if (target - nums[i]) in index_p and index_p[target - nums[i]] != i:
                return [index_p[target - nums[i]],i]
        

        
        