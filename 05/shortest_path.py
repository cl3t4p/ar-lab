from pysmt.shortcuts import *
from pysmt.fnode import FNode
from pysmt.solvers.msat import MathSAT5Solver


def MultiSymbols(symbols: str, typename) -> list[FNode]:
    syms = []
    for name in symbols.split(","):
        syms.append(Symbol(name.strip(), typename))
    return syms

A,B,C,D,E,F,H = MultiSymbols("A,B,C,D,E,F,H",INT)
G = Int(0)

constraints = []

constraints.append(
    Or(
        A.Equals(B+4),
        A.Equals(D+2)
    )
)
constraints.append(
    Or(
        B.Equals(A+4),
        B.Equals(C+4),
        B.Equals(E+6),
    )
)

constraints.append(
    Or(
        C.Equals(B+4),
        C.Equals(E+7),
    )
)

constraints.append(
    Or(
        D.Equals(A+2),
        D.Equals(D+5),
        D.Equals(E+3),
    )
)

constraints.append(
    Or(
        E.Equals(H+8),
        E.Equals(D+3),
        E.Equals(B+6),
        E.Equals(C+7),
    )
)

constraints.append(
    Or(
        F.Equals(G+9),
        F.Equals(D+5)
    )
)


constraints.append(
    Or(
        H.Equals(G+3),
        H.Equals(E+8)
    )
)



write_smtlib(And(*constraints),"short.smt2")

with open("short.smt2","a") as f:
    f.write(f"(minimize {to_smtlib(B)})\n")
    f.write("(get-objectives)\n")