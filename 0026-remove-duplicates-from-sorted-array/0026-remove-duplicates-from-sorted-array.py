class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
             

    #   approach 1
        # k=0
        # res=[]
        # for i in range(len(nums)):
        #    if nums[i] not in res:
        #        res.append(nums[i])
        #        k+=1
        # nums[:]=res[:]       
        # return k       

    # approach2
        k=0
        for i in range(len(nums)):
            if(i==0):
                nums[k]=nums[i]
                k+=1
            elif(nums[k-1]!=nums[i]):
                nums[k]=nums[i]
                k+=1
            
        nums[:k]=nums[:k]        
        return k            