from pysmt.shortcuts import *
from pysmt.fnode import FNode
from pysmt.solvers.msat import MathSAT5Solver


def IsEven(x):
    k = FreshSymbol(INT)
    return Equals(x, Times(Int(2), k))

def IsOdd(x):
    return Not(IsEven(x))

def MultiSymbols(symbols: str, typename) -> list[FNode]:
    syms = []
    for name in symbols.split(","):
        syms.append(Symbol(name.strip(), typename))
    return syms

def isDigit(node):
    return And(Int(0)<=node, node<=Int(9))

d={}
for i in range(1, 6):
    d[i] = Symbol("d"+str(i),INT)


props = []

all_nodes = [d[1],d[2],d[3],d[4],d[5]]


def diff(node,second):
    ands = []
    for other in all_nodes:
        if second==other or node == other:
            continue
        ands.append(
            node.NotEquals(other)
        )
    return Implies(node.Equals(second),And(
        ands
    ))


for nod in all_nodes:
    props.append(isDigit(nod))

# 1st and last digits, differ as do the 2nd and 3rd
props.append(
    And(
        d[1].NotEquals(d[5]),
        d[2].NotEquals(d[3])
    )
)

# 2nd digits is twice the 1st, and the 4th is one less than the last
props.append(
    And(
        (d[2]).Equals(d[1]*Int(2)),
        (d[4].Equals(d[5]-Int(1)))
    )
)



# No digit appears more than twice
props.append(
    And(
        diff(d[1],d[2]),
        diff(d[1],d[3]),
        diff(d[1],d[4]),
        diff(d[1],d[5]),
        diff(d[2],d[3]),
        diff(d[2],d[4]),
        diff(d[2],d[5]),
        diff(d[3],d[4]),
        diff(d[3],d[5]),
        diff(d[4],d[5]),
    )
)

# The password cannot be sorted
props.append(
    Not(
        Or(
            And(d[1] <= d[2], d[2] <= d[3], d[3] <= d[4], d[4] <= d[5]),
            And(d[1] >= d[2], d[2] >= d[3], d[3] >= d[4], d[4] >= d[5])
        )
    )
)

# The 1st and last digits are odd, others are even
props.append(
    And(
        IsOdd(d[1]),
        IsOdd(d[5]),
        IsEven(d[2]),
        IsEven(d[3]),
        IsEven(d[4]),
    )
)

# The digit sum equals the 4th digit plus twice the 3rd
props.append(
    (d[1]+d[2]+d[3]+d[4]+d[5]).Equals(d[4]+(d[3]*Int(2)))
)

props.append(
    And(
        d[1].NotEquals(Int(1)),
        d[2].NotEquals(Int(2)),
        d[3].NotEquals(Int(6)),
        d[4].NotEquals(Int(2)),
        d[5].NotEquals(Int(3)),
    )
)

# Only solution


with Solver("msat") as solver:
    solver: MathSAT5Solver = solver
    for prop in props:
        solver.add_assertion(prop)
    if solver.solve():
        print("sat")
        print("model : ", solver.get_model())
    else:
        print("unsat")
