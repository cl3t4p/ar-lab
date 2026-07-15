from pysmt.shortcuts import *
from pysmt.fnode import FNode


def MultiSymbols(symbols: str, typename) -> list[FNode]:
    syms = []
    for name in symbols.split(","):
        syms.append(Symbol(name.strip(), typename))
    return syms

tot_customer,pos_rating,tot_cost,tot_time = MultiSymbols("tot_customer,pos_rating,tot_cost,tot_time",INT)

p, p_cost, p_time = MultiSymbols("p,p_cost,p_time",INT)

t,t_cost,t_time = MultiSymbols("t,t_cost,t_time",INT)


constraints = []

constraints.append(
    And(
        tot_customer >= Int(16),
        pos_rating >= Int(28),
        t >= 0,
        p >= 0,
    )
)

constraints.append(
    And(
        p_cost.Equals(p*500),
        p_time.Equals(p*2),
        t_cost.Equals(t*2000),
        t_time.Equals(t*2),

        tot_customer.Equals((t*2)+(p*2)),
        pos_rating.Equals((t*1)+(p*5)),

        tot_cost.Equals(t_cost+p_cost),
        tot_time.Equals(t_time+p_time),
    )
)

write_smtlib(And(constraints),"media_preferences.smt2")

lines = open("media_preferences.smt2", "r").readlines()
# Remove (check-sat)
lines.pop()

with open("media_preferences.smt2", "w") as f:
    f.write("(set-option :opt.priority box)\n")
    f.write("(set-option :produce-models true)\n")
    for line in lines:
        f.write(line)
    f.write(f"(minimize {to_smtlib(tot_cost)})\n")
    f.write(f"(minimize {to_smtlib(tot_time)})\n")
    f.write("(get-objectives)\n")
    f.write("(check-sat)\n")
    f.write("(get-model)\n")