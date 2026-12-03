# Solution: use a stack. if left/opening delimiter, push to stack.  if right, 
# and if it accurately closes the top element of the stack, then pop. 
# if closing char but doesnt accurately close top element, then false. 
# if string is successfully iterated and end result is empty string, then true.

# stack ops allowed: pushback, pop, top (index -1)
class Solution:
    def isValid(self, s: str) -> bool:
        openers, closers, stack = "({[", ")}]", []
        for c in s: 
            if c in openers:
                stack.append(c)
            elif c in closers:
                if len(stack)==0 or stack[-1] != openers[closers.find(c)]:
                    return False
                else: 
                    stack.pop()
        return len(stack) == 0
                
    
if __name__ == "__main__":
    print(Solution().isValid("()"))
    print(Solution().isValid("()[]{}"))
    print(Solution().isValid("(]"))
    print(Solution().isValid("([])"))
    print(Solution().isValid("([)]"))
    print(Solution().isValid("["))