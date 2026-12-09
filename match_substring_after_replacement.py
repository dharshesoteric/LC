class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        
        lookup = defaultdict(set)

        for i in range(len(mappings)):

            lookup[mappings[i][0]].add(mappings[i][1])
        
        length = len(sub)

        i = 0
        for k in range(length, len(s) + 1):

            substring = s[i : k]

            for ind in range(length):

                if substring[ind] == sub[ind]:
                    continue
                elif substring[ind] != sub[ind] and sub[ind] in lookup and substring[ind] in lookup[sub[ind]]:
                    continue
                else:
                    break
                         
            else:
                return True
            
            i += 1

        return False
            


