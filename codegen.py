# codegen.py
def generate(expr):
    stack = []
    ops = {"+": "ADD", "-": "SUB", "*": "MUL", "/": "DIV"}

    def to_postfix(expr):
        prec = {'+':1, '-':1, '*':2, '/':2}
        output, opstack = [], []
        tokens = []
        num = ""
        for c in expr:
            if c.isalnum():
                num += c
            else:
                if num:
                    tokens.append(num)
                    num = ""
                if c.strip():
                    tokens.append(c)
        if num:
            tokens.append(num)

        for t in tokens:
            if t.isalnum():
                output.append(t)
            elif t in prec:
                while opstack and opstack[-1] in prec and prec[opstack[-1]] >= prec[t]:
                    output.append(opstack.pop())
                opstack.append(t)
            elif t == '(':
                opstack.append(t)
            elif t == ')':
                while opstack and opstack[-1] != '(':
                    output.append(opstack.pop())
                opstack.pop()
        while opstack:
            output.append(opstack.pop())
        return output

    postfix = to_postfix(expr)
    code = []
    for t in postfix:
        if t in ops:
            code.append(ops[t])
        else:
            code.append(f"PUSH {t}")
    return code


if __name__ == "__main__":
    expr = "(a+b)*c"
    code = generate(expr)
    print("Stack Machine Code:")
    for c in code:
        print(c)
