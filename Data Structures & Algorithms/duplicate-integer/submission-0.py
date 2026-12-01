class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums = sorted(nums)
        length = len(nums)
        for i in range(length):
            if i >= length-1:
                break
            if nums[i] == nums[i+1]:
                return True
        return False
        