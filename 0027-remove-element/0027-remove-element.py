class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        
        # res=[]
        # for num in nums:
        #     if(num==val):
        #         continue
        #     else:
        #         res.append(num)
        # k=len(res)        
        # nums[:k]=res     
        # return k 

        #approach 2      
        k=0
        
        for num in nums:
            if(num!=val):
                nums[k]=num
                k+=1
              
        return k            