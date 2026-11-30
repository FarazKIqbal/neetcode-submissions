class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        logic = { ")" : "(", "]" : "[", "}" : "{" }
        for c in s:
            if c in logic:
                if stack and stack[-1] == logic[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
        return True if not stack else False