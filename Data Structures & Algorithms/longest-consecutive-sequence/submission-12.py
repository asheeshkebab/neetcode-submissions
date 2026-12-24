class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        #is there a recursive solution here?
        #how do we identify the start of sequences?
        #idea: create a map where each key maps to the numbers present
        currStreak = 0
        maxStreak = 1
        if not nums:
            return 0 

        numSet = set(nums)

        for num in numSet:
            if not num - 1 in numSet:
                length = 1
                while num + length in numSet:
                    length = length + 1
                if length > maxStreak:
                    maxStreak = length
        
        return maxStreak

        


        