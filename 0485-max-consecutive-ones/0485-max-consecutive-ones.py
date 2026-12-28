class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        count=0
        res=[]
        for i in range(len(nums)):
           
            if(nums[i]==1 ):
                count+=1
                if(i==len(nums)-1):
                    res.append(count)
                continue
            res.append(count)
            count=0
        t= max(res)  
        return t      


        