class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        count = 0
        for i in range(len(nums)):
            if nums[i] == val:
                nums[i] = 101
                count += 1

        l = 0
        r = len(nums) - 1

        while l < r:
            if nums[l] != 101:
                l += 1
            elif nums[r] == 101:
                r -= 1
            else:
                nums[r], nums[l] = nums[l], nums[r]
                l += 1
                r -= 1

        return len(nums) - count