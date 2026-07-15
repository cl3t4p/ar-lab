from pysmt.shortcuts import *
from pysmt.fnode import FNode
from pysmt.solvers.msat import MathSAT5Solver


def MultiSymbols(symbols: str, typename) -> list[FNode]:
    syms = []
    for name in symbols.split(","):
        syms.append(Symbol(name.strip(), typename))
    return syms

def init_variables():
    grid = {}
    for x in range(1, 6):
        for y in range(1, 6):
            key = x*10+y
            grid[key] = Symbol(f"grid_{x}_{y}",BOOL)
    return grid

g = init_variables()

def get_key(row,col):
    return row*10+col

def consecutive_in_row(row: int, length: int):
    values = []
    for start in range(1, 6 - length + 1):
        ands = []
        for col in range(1, 6):
            key = get_key(row, col)
            if start <= col < start + length:
                ands.append(g[key])
            else:
                ands.append(Not(g[key]))
        values.append(And(ands))
    return Or(values)

def consecutive_in_col(col: int, length: int):
    values = []
    for start in range(1, 6 - length + 1):
        ands = []
        for row in range(1, 6):
            key = get_key(row, col)
            if start <= row < start + length:
                ands.append(g[key])
            else:
                ands.append(Not(g[key]))
        values.append(And(ands))
    return Or(values)


props = []
props.append(
    And(
        consecutive_in_col(1,2),
        consecutive_in_col(2,3),
        consecutive_in_col(3,4),
        consecutive_in_col(4,2),
        consecutive_in_col(5,2),
    )
)
props.append(
    And(
        consecutive_in_row(1,2),
        consecutive_in_row(2, 3),
        consecutive_in_row(3, 3),
        Or(
            consecutive_in_row(4,1),
            consecutive_in_row(3,1),
        ),
        consecutive_in_row(5, 1),
    )
)





with Solver("msat") as solver:
    solver: MathSAT5Solver = solver
    for prop in props:
        solver.add_assertion(prop)
    if solver.solve():
        print("sat")
        print("model : ", solver.get_model())
    else:
        print("unsat")
