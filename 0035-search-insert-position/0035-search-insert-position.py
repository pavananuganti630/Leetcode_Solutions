class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        for i in range(0,len(nums)-1):
            if(nums[i]>=target):
                return i
          
            if(nums[i]<target<nums[i+1]):
                return i+1   
        return len(nums) if target>nums[-1] else len(nums)-1
                    