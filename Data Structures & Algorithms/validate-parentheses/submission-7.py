class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]

        for i in s:
            if i in ["[","(","{"]:
                stack.append(i)
            elif stack:
                curr = stack.pop()
                if (curr+i) not in ["[]","{}","()"]:
                    return False
            else:
                return False
        return len(stack)==0
        