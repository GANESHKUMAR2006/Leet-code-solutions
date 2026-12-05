class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        n = len(s)

        for i in range(n):
            if stack:
                cur_char = s[i]
                cur_ascii = ord(cur_char)
                front_char = chr(cur_ascii+1)
                if cur_char == 'z':
                    front_char = 'a'
                back_char = chr(cur_ascii-1)
                if cur_char =='a':
                    back_char = 'z'
                if front_char==stack[-1] or back_char==stack[-1]:
                    stack.pop()
                else:
                    stack.append(cur_char)
            else:
                stack.append(s[i])
                
        return ''.join(stack)