from pysmt.shortcuts import *
from pysmt.fnode import FNode
from pysmt.solvers.msat import MathSAT5Solver



def isMulti(node,n):
    k = FreshSymbol(INT)
    return Equals(node,k*n)

def MultiSymbols(symbols: str, typename) -> list[FNode]:
    syms = []
    for name in symbols.split(","):
        syms.append(Symbol(name.strip(), typename))
    return syms

d = {}
for i in range(1,6):
    d[i] = Symbol("d{}".format(i),INT)

security = Symbol("security",INT)

def toNum():
    return Plus(
        d[1] * Int(10000),
        d[2] * Int(1000),
        d[3] * Int(100),
        d[4]*Int(10),
        d[5]
    )

def isDigit(node,min_num = 0):
    return And(Int(min_num)<=node,node<=Int(9))

props = []
questions = []


# Define
props.append(And(
    isDigit(d[1], 1),
    isDigit(d[2]),
    isDigit(d[3]),
    isDigit(d[4]),
    isDigit(d[5]),
)
)

questions.append(
    Xor(
        Or(
          d[5].Equals(Int(5)),
            And(d[5].Equals(Int(0)),
                d[4].NotEquals(Int(0)),
                d[3].NotEquals(Int(0)),
                d[2].NotEquals(Int(0)),
                )
        ),
        isMulti(toNum(),3)
    )
)

#Mult of 10
questions.append(
    And(d[5].Equals(Int(0)),
        d[4].NotEquals(Int(0)),
        d[3].NotEquals(Int(0)),
        d[2].NotEquals(Int(0)),
        )
)

#Palindrome
questions.append(
    And(
        Equals(d[1],d[5]),
        Equals(d[2],d[4]),
    )
)

questions.append(
    And(
        d[1]<=d[2],
        d[2]<=d[3],
        d[3]<=d[4],
        d[4]<=d[5]
    )
)

ites = []
for question in questions:
    ites.append(
        Ite(question,Int(1),Int(0))
    )
props.append(
And(
    security.Equals(Plus(ites)),
    security.Equals(Int(2))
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
