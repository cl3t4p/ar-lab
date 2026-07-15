from pysmt.shortcuts import *
from pysmt.fnode import FNode
from pysmt.solvers.msat import MathSAT5Solver


def MultiSymbols(symbols: str, typename) -> list[FNode]:
    syms = []
    for name in symbols.split(","):
        syms.append(Symbol(name.strip(), typename))
    return syms


# (x,y,number)
def init_i():
    sudoku_num = {}
    for row in range(1, 10):
        for column in range(1, 10):
            for number in range(1, 10):
                key_principal = row * 100 + column * 10 + number
                sudoku_num[key_principal] = Symbol(f"i_({row},{column})_{number}", BOOL)
    return sudoku_num


i = init_i()

props = []

def LinesRule(y : int):
    rules = []
    for x in range(1, 10):
        for num in range(1, 10):
            key = x*100 + y * 10 + num
            rules.append(i[key])
    return ExactlyOne(rules)

def ColRule(x : int):
    rules = []
    for y in range(1, 10):
        for num in range(1, 10):
            key = x*100 + y * 10 + num
            rules.append(i[key])
    return ExactlyOne(rules)


def SquareRule(base : tuple):
    base_x = base[0]
    base_y = base[1]
    rules = []
    for x in range(base_x,base_x+3):
        for y in range(base_y,base_y+3):
            for num in range(1, 10):
                key = x * 100 + y * 10 + num
                rules.append(i[key])
    return ExactlyOne(rules)

def diag_normal_rule():
    rules = []
    for x in range(1, 10):
        y = x
        for num in range(1, 10):
            key = x * 100 + y * 10 + num
            rules.append(i[key])
    return ExactlyOne(rules)

def diag_normal_invert_rule():
    rules = []
    for x in range(1, 10):
        y = 10 - x
        for num in range(1, 10):
            key = x * 100 + y * 10 + num
            rules.append(i[key])
    return ExactlyOne(rules)


# x , y
square_rules = [
    (1,1),(4,1),(7,1),
    (1,4),(4,4),(7,4),
    (1,7),(4,7),(7,7)
]
# Square Rules
for square in square_rules:
    props.append(SquareRule(square))


# Line Rules
for line in range(1, 10):
    props.append(LinesRule(line))

# Column Rules
for col in range(1, 10):
    props.append(ColRule(col))

props.append(diag_normal_rule())
props.append(diag_normal_invert_rule())






with Solver("msat") as solver:
    solver: MathSAT5Solver = solver
    for prop in props:
        solver.add_assertion(prop)
    if solver.solve():
        print("sat")
        for values in i.values():
            if solver.get_py_value(values):
                print("val : true"  )

    else:
        print("unsat")
