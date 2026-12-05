class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        

        min_length = len(min(strs, key = len))

        res = ""

        for _ in range(min_length):

            lookup = strs[0][_]

            for i in range(len(strs)):

                if strs[i][_] == lookup:
                    continue
                else:
                    return res
            
            res += strs[0][_]
        
        return res



