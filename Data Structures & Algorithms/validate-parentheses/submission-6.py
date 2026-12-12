import math
class Solution:
    def isValid(self, s: str) -> bool:

        closing = [")","}","]"]

        if len(s)==1 or s[0] in closing:
            return False

        
        result = []
        def check_mirror(left: str,right: str):
            if left == '(' and right == ')':
                return True
            elif  left == '[' and right == ']':
                return True
            elif left == '{' and right == '}':
                return True
            else:
                return False
        
        for p in s:
            if p in closing:
                if len(result) > 0 and check_mirror(result[-1],p):
                    del result[-1]
                else:
                    return False
            else:
                result.append(p)
        if result:
            return False
        else:
            return True