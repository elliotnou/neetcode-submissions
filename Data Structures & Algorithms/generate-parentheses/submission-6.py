class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        # maintain a stack, and add when we have n open parentheses that are all closed, i.e. open == closed == n
        # if at any depth, open < n, we can add anotehr ( to that
        # ALSO, if closed < open, we can add a closed

        stack = []
        open = closed = 0
        ret = []
        def dfs(open, closed):
            if open == closed == n:
                ret.append("".join(stack))

                return
            
            if open < n:
                stack.append("(")
                dfs(open+1, closed)
                stack.pop()
            if closed < open:
                stack.append(")")
                dfs(open, closed+1)
                stack.pop()
        
        dfs(0, 0)
        return ret
