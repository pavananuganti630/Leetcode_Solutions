class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        k=len(nums)
        res=[]
        for num in nums:
            if(num==val):
                continue
            else:
                res.append(num)
        k=len(res)        
        nums[:k]=res     
        return k       