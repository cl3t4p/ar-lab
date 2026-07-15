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

A,B,C,D,E = MultiSymbols("A,B,C,D,E",INT)

def isValid(node):
    return And(Int(1)<=node,node<=Int(5))

props = [
    isValid(A),
    isValid(B),
    isValid(C),
    isValid(D),
    isValid(E),
    AllDifferent(A,B,C,D,E)
]

quests = {}
quests["A"] = {
    Or(A.Equals(Int(1)),A.Equals(Int(2)))
}
quests["B"] = {
    IsEven(B)
}
quests["C"] = {
    C.Equals(Int(1))
}
quests["D"] = {
    IsEven(D)
}
quests["E"] = {
    Or(A.Equals(Int(1)), A.Equals(Int(5)))
}

# Code Here


with Solver("msat",unsat_cores_mode="named") as solver:
    solver: MathSAT5Solver = solver
    for prop in props:
        solver.add_assertion(prop,"Req")

    for key in quests.keys():
        solver.push()
        solver.add_assertion(And(*quests[key]),key)
    if solver.solve():
        print("sat")
        print("model : ", solver.get_model())
    else:
        print("unsat")
        print("model : \n",solver.get_named_unsat_core())