class Solution:
    def isValid(self, s: str) -> bool:
        closetoopen = {")":"(", "]":"[", "}":"{"}

        stack = []
        for c in s:
            if c in closetoopen.values():
                stack.append(c)
            else:
                if stack and stack[-1] == closetoopen[c]:
                    stack.pop()
                else:
                    return False
        
        if stack:
            return False
        else:
            return True




