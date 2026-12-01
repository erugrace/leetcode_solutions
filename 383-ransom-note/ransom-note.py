class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        if len(magazine) < len(ransomNote):
            return False
        mdict = {}
        for s in magazine:
            if s not in mdict:
                mdict[s] = 1
            else:
                mdict[s] +=1

        for s in ransomNote:
            if s not in mdict or mdict[s] == 0:
                return False
            else:
                mdict[s] -=1 
        return True

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna