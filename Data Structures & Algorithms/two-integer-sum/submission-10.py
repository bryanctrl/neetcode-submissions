class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        output = []

        for i in range(len(nums)):
            goal = target - nums[i]
            if goal not in seen:
                seen[nums[i]] = i
                continue
            if goal in seen:
                output.extend([i, seen[goal]])

        return sorted(output)

            