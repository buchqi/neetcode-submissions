class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums.sort()
        for i in range(len(nums) - 1):
            num = nums[i]
            if num == nums[i+1]:
                return True
        return False