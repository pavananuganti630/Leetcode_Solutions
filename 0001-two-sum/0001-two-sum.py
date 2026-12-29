class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        # res=[]
        # found=False
        # for i in range(0,len(nums)-2):
        #     for j in range(i+1,len(nums)):
        #         if(nums[i]+nums[j]==target):
        #             res.append(i,j)
        #             found=True
        #             break
        # if(found==True):
        #     return res    


        # two pointers
        res=[]
        left=0
        right=len(nums)-1
        nums=sorted((num,i)for i,num in enumerate(nums))
        while(left<right):
            total=nums[left][0]+nums[right][0]
            if(total==target):
                res=[nums[left][1],nums[right][1]]
                return res
            elif(total<target):
                left+=1
            else:
                right-=1 

        return []              
