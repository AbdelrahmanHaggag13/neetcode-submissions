class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        m = {')': '(', '}': '{', ']': '['}

        for i in s:
            if i in m:
                if not stack:
                    return False
                elif stack.pop() != m[i]:
                    return False
            else:
                stack.append(i)

        return not stack