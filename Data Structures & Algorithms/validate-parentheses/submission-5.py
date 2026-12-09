class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]

        for i in s:
            if i in ["[","(","{"]:
                stack.append(i)
            else:
                curr = stack.pop()
                if (curr+i) in ["[]","{}","()"]:
                    return True
        return False
        