class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        #O(1) space indicates no data structure needed
        #so we need to be clever about how we traverse the strings

        #

        if len(s) != len(t):
            return False

        s = sorted(s)
        t = sorted(t)

        for i in range(len(s)):

            if s[i] != t[i]:
                return False

        
        return True

        
        