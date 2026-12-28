class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        # fir_ele=nums[0]
        # last_ele=nums[len(nums)-1]
        # size=len(nums)
        # i=0
        # while(fir_ele<=last_ele):
        #     nums[i]=fir_ele
        #     i+=1
        #     fir_ele+=1
        # j=i
        # for j in range(i,size):
        #     nums[j]= _
        # return nums       

    #   approach 2
        k=0
        res=[]
        for i in range(len(nums)):
           if nums[i] not in res:
               res.append(nums[i])
               k+=1
        nums[:]=res[:]       
        return k       

        