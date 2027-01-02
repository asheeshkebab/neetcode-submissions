class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        #to keep track of letters we've encountered, we 
        #can use a set
        #to scan through the word to find the longest
        #substring, we can have a left pointer and right pointer
        #add the left and right pointers to the set
        # if the right is not in the set, then we add it and
        #increment the right pointer
        #if the right is in the set: we remove the left from the set
        #and increment the left until the right is no longer in the set
        #then we add the right to the set
        #along the way we keep track of the length of the longest
        #substring and return the length of the max

        if not s:
            return 0

        if len(s) == 1:
            return 1

        right = 1
        left = 0
        maxLen = 0
        currLen = 0
        collection = set()

        collection.add(s[left])
        

        while right < len(s):

            currLen = len(collection)
            if currLen > maxLen:
                maxLen = currLen

            if s[right] not in collection:
                collection.add(s[right])
                right += 1
                currLen = len(collection)
                if currLen > maxLen:
                    maxLen = currLen

            else:
                while s[right] in collection:
                    collection.remove(s[left])
                    left += 1
        
        return maxLen




        