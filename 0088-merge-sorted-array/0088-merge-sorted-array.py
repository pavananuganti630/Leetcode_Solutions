class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        i=0
        j=0
        nums3=[]
        
        while(i<m and j<n):
            if(nums1[i]==nums2[j]):
                nums3.append(nums1[i])
                nums3.append(nums2[j])
                i+=1
                j+=1
                
            elif(nums1[i]<nums2[j]):
                nums3.append(nums1[i])
                i+=1
                  
            elif(nums2[j]<nums1[i]):
                nums3.append(nums2[j])
                j+=1
        nums3.extend(nums1[i:m])
        nums3.extend(nums2[j:n])
        nums1[:]=nums3  
        return  nums1    
