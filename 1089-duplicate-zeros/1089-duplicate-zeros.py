class Solution:
    def duplicateZeros(self, arr: list[int]) -> None:
        """
        Do not return anything, modify arr in-place instead.
        """
        n=len(arr)
        def rotate(start,temp):
            idx=start
            while(idx<len(arr)):
                s_temp=arr[idx]
                arr[idx]=temp
                temp=s_temp
                idx+=1
        i=0        
        while i<n:
            if(arr[i]==0):
                if i+1<n:
                   temp=arr[i+1]
                   arr[i+1]=0
                   
                   rotate(i+2,temp)
                i+=2   
            else:
                i+=1  