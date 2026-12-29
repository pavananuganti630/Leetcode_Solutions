class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # n=len(nums)
        # if n==0:
        #     return
        # new_nums=[0]*n
        
        # k=k % n
        # i=n-k
        # for j in range(k):
        #     new_nums[j]=nums[i]
        #     i+=1
            
        # i=0
        # for j in range(k,n):
        #     new_nums[j]=nums[i]
        #     i+=1
        # nums[:]=new_nums

            # approac 2 using modulo
        # n=len(nums)
        # k=k%n   
        # arr=[]  
        # for i in range(n-k,n):
        #     arr.append(nums[i])
        # for i in range(0,n-k):
        #     arr.append(nums[i])
        
        # nums[:]=arr[:]    

      #approch 3 using rev fun
        n=len(nums)
        k=k%n
        nums[:n]=reversed(nums[:n])
        nums[:k]=reversed(nums[:k])
        nums[k:n]=reversed(nums[k:n])
        return nums



