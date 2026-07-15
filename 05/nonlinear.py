from pysmt.shortcuts import *
from pysmt.fnode import FNode
from pysmt.solvers.msat import MathSAT5Solver


def MultiSymbols(symbols: str, typename) -> list[FNode]:
    syms = []
    for name in symbols.split(","):
        syms.append(Symbol(name.strip(), typename))
    return syms

x,y,obj = MultiSymbols("x,y,obj",INT)

constraint = []

constraint.append(
    And(
        x >= 0,
        y >= 0,
        (x+y).Equals(9),
        And(0<=obj,obj<=200),
        obj.Equals(x*(y*y))
    )
)


write_smtlib(And(*constraint),"nonlinear.smt2")

lines = []
with open("nonlinear.smt2","r") as f:
    lines = f.readlines()


with open("nonlinear.smt2","w") as f:
    f.write("(set-option :produce-models true)\n")
    for line in lines:
        f.write(line)
    f.write(f"(maximize {to_smtlib(obj)})\n")
    f.write(f"(get-objectives)\n")
    f.write(f"(check-sat)\n")
    f.write(f"(get-model)\n")
