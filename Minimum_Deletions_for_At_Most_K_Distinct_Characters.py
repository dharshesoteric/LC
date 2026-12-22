class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        
        char_freq = defaultdict(int)

        for char in s:
            char_freq[char] += 1


        if len(char_freq) > k:
            
            freq_list = list(char_freq.values()) 
            freq_list.sort()

            freq_deletion = len(char_freq) - k
            deletions = sum(freq_list[:freq_deletion])
            return deletions
        else:
            return 0



