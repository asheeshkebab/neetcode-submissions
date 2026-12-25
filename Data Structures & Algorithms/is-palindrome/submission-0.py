class Solution:
    def isPalindrome(self, s: str) -> bool:
            cleanText = "".join(char.lower() for char in s if char.isalnum())

            for index in range(len(cleanText) // 2):
                if cleanText[index] != cleanText[- 1 - index]:
                    return False
                    
            
            return True

        