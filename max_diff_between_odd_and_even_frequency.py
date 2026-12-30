class Solution:
    def maxDifference(self, s: str) -> int:
    

        freq = defaultdict(int)

        for string in s:
            
            freq[string] += 1
        

        a1 = 0
        a2 = float('inf')

        for values in freq.values():

            if values % 2 != 0:
                a1 = max(a1, values)
            else:
                a2 = min(a2, values)
        
        return a1 - a2