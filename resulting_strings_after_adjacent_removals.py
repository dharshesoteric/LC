class Solution:
    def resultingString(self, s: str) -> str:
        
        stack = []

        for string in s:

            if not stack:

                stack.append(string)
            
            elif abs(ord(stack[-1]) - ord(string)) == 1 or abs(ord(stack[-1]) - ord(string)) == 25:

                stack.pop()

            else:
                stack.append(string)
        
        return "".join(stack)
