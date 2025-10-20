class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        maxLen = 0
        skipped = False
        left = 0
        for i in range(len(nums)):
            if nums[i] != 1:
                if skipped:
                    while nums[left] == 1:
                        left+=1
                    left+=1
                else:
                    skipped = True
            maxLen = max(maxLen, i-left)
        return maxLen