class Solution:
    def isArraySpecial(self, nums: List[int]) -> bool:
        for i in range(len(nums)-1):
            r = i+1
            if (nums[i] + nums[r])%2 == 0:
                return False
        return True
