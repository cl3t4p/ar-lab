from pysmt.shortcuts import *
from pysmt.fnode import FNode


def MultiSymbols(symbols: str, typename) -> list[FNode]:
    syms = []
    for name in symbols.split(","):
        syms.append(Symbol(name.strip(), typename))
    return syms

A_N,B_N,C_N = MultiSymbols("A_N,B_N,C_N",INT)
A_H,B_H,C_H = MultiSymbols("A_H,B_H,C_H",INT)

h_cost,n_cost,tot_orders = MultiSymbols("h_cost,n_cost,tot_orders",INT)

A,B,C = MultiSymbols("A,B,C",INT)

conditions = []

conditions.append(
    And(
        A>=0,
        B>=0,
        C>=0
    )
)

conditions.append(
    And(
        A_N.Equals(A*10),
        B_N.Equals(B*15),
        C_N.Equals(C*20),
        A_H.Equals(A*21),
        B_H.Equals(B*18),
        C_H.Equals(C*15),
        tot_orders.Equals(A+B+C),
        n_cost.Equals(A_N+B_N+C_N),
        h_cost.Equals(A_H+B_H+C_H),
    )
)

conditions.append(
    And(Int(100)<=tot_orders,tot_orders<=Int(150))
)





file_name = 'delivery.smt2'

write_smtlib(And(*conditions), file_name)


lines = open(file_name,"r").readlines()
lines.pop()

lines.insert(0,"(set-option :produce-models true)")

lines.extend([
    f"(minmax {to_smtlib(n_cost)} {to_smtlib(h_cost)})"
    "(check-sat)"
    "(get-objectives)"
    "(get-model)"
])


open("delivery.smt2","w").writelines(lines)