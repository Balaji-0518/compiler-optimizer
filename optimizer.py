# optimizer.py
def optimize(lines):
    optimized = []
    repl = {}

    for line in lines:
        lhs, rhs = [x.strip() for x in line.split("=")]
        if "*" in rhs:
            a, b = [x.strip() for x in rhs.split("*")]
            if a.isdigit() and b.isdigit():
                rhs = str(int(a) * int(b))

        if "+" in rhs:
            a, b = [x.strip() for x in rhs.split("+")]
            if a.isdigit() and b.isdigit():
                rhs = str(int(a) + int(b))
        if "*" in rhs:
            a, b = [x.strip() for x in rhs.split("*")]
            if b.isdigit():
                val = int(b)
                if val > 0 and (val & (val - 1)) == 0:  
                    rhs = f"{a} << {val.bit_length()-1}"
        rhs = rhs.replace("* 1", "").replace("1 *", "")
        rhs = rhs.replace("+ 0", "").replace("0 +", "")
        if rhs.isdigit() or rhs.isidentifier():
            repl[lhs] = rhs
        for k, v in repl.items():
            rhs = rhs.replace(k, v)

        optimized.append(f"{lhs} = {rhs}")
    used = set()
    for stmt in optimized:
        if "=" in stmt:
            _, rhs = stmt.split("=")
            for token in rhs.split():
                if token.isidentifier():
                    used.add(token)

    final = []
    for stmt in optimized:
        lhs, rhs = [x.strip() for x in stmt.split("=")]
        if lhs in used or lhs == optimized[-1].split("=")[0].strip():
            final.append(stmt)

    return final


if __name__ == "__main__":
    code = [
        "x = 2 * 8",
        "y = x * 1",
        "z = y + 0"
    ]
    result = optimize(code)
    print("Optimized Code:")
    for line in result:
        print(line)
