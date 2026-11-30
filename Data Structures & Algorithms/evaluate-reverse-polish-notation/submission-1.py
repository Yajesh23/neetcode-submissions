class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack=[]
        operands=['+', '-', '*', '/']
        for c in tokens:
            if c==operands[0]:
                stack.append(stack.pop()+stack.pop())
            elif c==operands[1]:
                a,b=stack.pop(),stack.pop()
                stack.append(b-a)
            elif c==operands[2]:
                stack.append(stack.pop()*stack.pop())
            elif c==operands[3]:
                a,b=stack.pop(),stack.pop()
                stack.append(int(b/a))
            else:
                stack.append(int(c))
        return stack[0]
        
        