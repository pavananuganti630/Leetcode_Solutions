class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        nums1=[]
        for i in range(len(nums)):
            if len(nums1)<2:
                nums1.append(nums[i])
            elif nums[i]!=nums1[-2]:
                nums1.append(nums[i])
        k=len(nums1)
        nums[:k]=nums1
        return k            

       

            
        