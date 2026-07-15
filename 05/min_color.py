from pysmt.shortcuts import *
from pysmt.fnode import FNode

def MultiSymbols(symbols: str, typename) -> list[FNode]:
    syms = []
    for name in symbols.split(","):
        syms.append(Symbol(name.strip(), typename))
    return syms

#Min this
n_color = Symbol("n_color",INT)


A,B,C,D,E,F,G,H,I,J,L,K = MultiSymbols("A,B,C,D,E,F,G,H,I,J,L,K",INT)

zones = [A,B,C,D,E,F,G,H,I,J,L,K]

def isValid(node):
    return And(Int(1)<=node,node<=n_color)

constraints = []

constraints.append(
    And(
        1<=n_color,
        And(
            [isValid(n) for n in zones],
        )
    )
)

def nq(node_a,*nodes):
    ands = []
    for n in nodes:
        ands.append(node_a.NotEquals(n))
    return And(*ands)

constraints.append(
    And(
        nq(A,B,D),
        nq(B,A,C,E),
        nq(C,F,B),
        nq(D,G,H,A,E),
        nq(E,B,D,F,J),
        nq(F,C,E),
        nq(G,H,I,D),
        nq(H,I,G,J),
        nq(I,H,K),
        nq(J,H,E,K),
        nq(L,K),
        nq(K,J,L,I)
    )
)

write_smtlib(And(*constraints),"min_color.smt2")

lines = []

with open("min_color.smt2","r") as f:
    for l in f.readlines():
        if not "(check-sat)" in l:
            lines.append(l)


with open("min_color.smt2","w") as f:
    f.write(f"(set-option :produce-models true)\n")
    for l in lines:
        f.write(l)
    f.write(f"(minimize {to_smtlib(n_color)})\n")
    f.write(f"(get-objectives)\n")
    f.write(f"(check-sat)\n")
    f.write(f"(get-model)\n")
