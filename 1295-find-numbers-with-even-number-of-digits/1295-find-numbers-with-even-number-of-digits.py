class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        even=0
        odd=0
        for i in range(len(nums)):
            count=0
            while(nums[i]>0):
                rem=nums[i]%10
                count+=1
                nums[i]=nums[i]//10
            if(count % 2==0):
                even+=1
            else:
                odd+=1        
        return even