class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        
        freq = defaultdict(int)

        for letter in arr:

            freq[letter] += 1
        
        counter = 1
        for key, value in freq.items():

            if value == 1:
                if counter == k:
                    return key
                counter += 1
        
        return ""
