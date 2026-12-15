class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        freq={}
        left=0
        max_length=0

        for right in range(len(s)):
            if s[right] in freq and freq[s[right]]>=left:
                left=freq[s[right]]+1
            
            freq[s[right]]=right
            max_length=max(max_length,right-left+1)
        return max_length
        