class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        maj = nums[0]
        count = 0
        for i in nums:
            if i == maj:
                count+=1 
            else:
                count -= 1
            
            if count < 0:
                count += 2
                maj = i
        
        return maj

            
            

        