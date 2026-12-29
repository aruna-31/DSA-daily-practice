class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        read = 1
        write = 0
        
        for read in range(len(nums)):
            if nums[read] != nums[write]:

               nums[write+1] = nums[read] 
               write+=1
            
            else:
                continue
                
        return write+1
            
            
                

        