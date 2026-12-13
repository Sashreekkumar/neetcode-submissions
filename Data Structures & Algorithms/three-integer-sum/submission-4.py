class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        res =[]
        for i in range(len(nums)):
            if nums[i]>0:
                break
            
            r =len(nums)-1
            l = i+1
            target = abs(nums[i])
            while l<r:
                if (nums[l] + nums[r]) > target:
                    r-=1
                elif (nums[l] + nums[r]) < target:
                    l+=1
                else:
                    curr_res = [nums[i], nums[l],nums[r]]
                    
                    if curr_res not in res:
                        res.append(curr_res)

                    l+=1
                    r-=1

        return res

