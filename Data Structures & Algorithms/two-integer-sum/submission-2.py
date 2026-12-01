class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        present_or_not = dict()
        length = len(nums)
        for i in range(length):
            present_or_not[nums[i]] = i 
        for j in range(length):
            diff = target - nums[j]
            if present_or_not.get(diff) and j != present_or_not.get(diff):
                return [j, present_or_not.get(diff)]