class Solution:
    def replaceDigits(self, s: str) -> str:
        
        s = list(s)

        for i in range(1, len(s), 2):

            value = ord(s[i - 1]) + int(s[i])

            s[i] = chr(value)
        
        return "".join(s)
