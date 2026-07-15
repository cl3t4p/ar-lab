from pathlib import Path

from pysmt.shortcuts import *
from pysmt.typing import INT



def MultiSymbols(symbols: str, typename):
    syms = []
    for name in symbols.split(","):
        syms.append(Symbol(name.strip(), typename))
    return syms

n = Symbol("n", INT)

constraints = And(
)

objective = (50+n)*(800-n*10)

filename = "problem.smt2"

write_smtlib(constraints, filename)

# Read the generated SMT-LIB file
lines = Path(filename).read_text().splitlines()

# Add OptiMathSAT-specific commands
lines.extend(
    [
        f"(maximize {to_smtlib(objective)})",
        "(check-sat)",
        "(get-objectives)",
        "(get-model)",
        "(exit)",
    ]
)

Path(filename).write_text("\n".join(lines) + "\n")

print(f"Generated {filename}")