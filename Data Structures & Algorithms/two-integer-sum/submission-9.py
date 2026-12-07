class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        result = []
        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in nums[i+1:]:
                result.append(i)
                result.append(nums.index(diff, i + 1))
                break
        
        return result
