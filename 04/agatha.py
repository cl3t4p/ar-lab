from pysmt.shortcuts import *
from pysmt.fnode import FNode
from pysmt.solvers.msat import MathSAT5Solver


def MultiSymbols(symbols: str, typename) -> list[FNode]:
    syms = []
    for name in symbols.split(","):
        syms.append(Symbol(name.strip(), typename))
    return syms

agatha = Int(1)
butler = Int(2)
charles = Int(3)

killer = Symbol("killer", INT)
hates = Symbol("hates", FunctionType(BOOL,[INT,INT]))
richer = Symbol("richer", FunctionType(BOOL,[INT,INT]))

x,y = MultiSymbols("x,y", INT)


props = []

props.append(
    Or(
        killer.Equals(agatha),
        killer.Equals(butler),
        killer.Equals(charles),
    )
)

props.append(
    And(
        hates(killer, agatha),
        ~richer(killer, agatha),
    )
)

props.append(
    And(
        ForAll([x], hates(agatha, x).Implies(~hates(charles, x))),
        ForAll([x],richer(agatha,x).Implies(hates(butler,x))),
        ForAll([x], hates(agatha, x).Implies(hates(butler, x))),
        ForAll([x],Exists([y],~hates(x,y)))
    )

)

## Hidden contidiont
props.append(
    And(
        ForAll([x],~richer(x,x)),
        ForAll([x,y],richer(x,y).Implies(~richer(y,x))),
    )
)



# Code Here


with Solver("z3") as solver:
    solver: MathSAT5Solver = solver
    for prop in props:
        solver.add_assertion(prop)
    if solver.solve():
        print("sat")
        print("model : ", solver.get_model())
    else:
        print("unsat")
