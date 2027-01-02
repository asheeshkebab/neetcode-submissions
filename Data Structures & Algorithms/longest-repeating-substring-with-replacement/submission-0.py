class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = {}
        left = 0
        max_freq = 0
        max_len = 0

        for right in range(len(s)):
            # 1. Always add the right character and update max_freq
            char = s[right]
            freq[char] = freq.get(char, 0) + 1
            max_freq = max(max_freq, freq[char])

            # 2. Shrink from the left if replacements needed > k
            while (right - left + 1) - max_freq > k:
                freq[s[left]] -= 1
                left += 1

            # 3. Record the valid window size
            max_len = max(max_len, right - left + 1)

        return max_len


         