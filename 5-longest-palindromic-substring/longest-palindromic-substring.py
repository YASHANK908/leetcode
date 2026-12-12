class Solution:
    def longestPalindrome(self, s: str) -> str:
        result=""
        def expand(left,right):
            nonlocal result
            while left>=0 and right<len(s) and s[left]==s[right]:
                left-=1
                right+=1
            start=left+1
            end=right-1

            substring=s[start:end+1]
            if len(substring)>len(result):
                result=substring
        for i in range(len(s)):
            expand(i,i)
            expand(i,i+1)
        return result