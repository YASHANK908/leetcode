class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels="aeiou"
        left=0
        vow=0
        maxvow=0
        for right in range(len(s)):
            if s[right] in vowels:
                vow+=1
            if right-left+1==k:
                maxvow=max(maxvow,vow)

           
            if right-left+1>k:
                
                if s[left] in vowels:
                    vow-=1
                left+=1  
            maxvow=max(maxvow,vow)
        return maxvow
        