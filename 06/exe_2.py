from pysmt.shortcuts import *
from pysmt.fnode import FNode
from pysmt.solvers.msat import MathSAT5Solver


def MultiSymbols(symbols: str, typename) -> list[FNode]:
    syms = []

    for name in symbols.split(","):
        syms.append(Symbol(name.strip(), typename))

    return syms


# True means A, False means B
p = {}

for i in range(1, 11):
    p[i] = Symbol(f"p{i}", BOOL)


def calculateScore(ans: str):
    score_terms = []

    for i in range(1, 11):
        guess = Bool(ans[i - 1] == "A")

        score_terms.append(
            Ite(
                guess.Iff(p[i]),
                Int(10),
                Int(0),
            )
        )

    return Plus(*score_terms)


props = []

props.append(
    And(
        calculateScore("BBABABBABB").Equals(Int(70)),
        calculateScore("BAAABABAAA").Equals(Int(50)),
        calculateScore("BAAABBBABA").Equals(Int(30)),
    )
)


john = "BBAAABBAAA"


def read_solution(solver):
    true_values = []
    score = 0

    for i in range(1, 11):
        correct_answer = solver.get_py_value(p[i])
        john_answer = john[i - 1] == "A"

        true_values.append(correct_answer)

        if john_answer == correct_answer:
            score += 10

    answer_key = "".join(
        "A" if value else "B"
        for value in true_values
    )

    return true_values, answer_key, score


with Solver("msat") as solver:
    solver: MathSAT5Solver = solver

    for prop in props:
        solver.add_assertion(prop)

    if not solver.solve():
        print("unsat")

    else:
        print("sat")

        first_values, first_key, first_score = read_solution(solver)

        print("First answer key:", first_key)
        print("John's score:", first_score)

        # At least one answer must differ from the first model.
        different_answer_key = Or(
            *[
                Not(p[i]) if first_values[i - 1] else p[i]
                for i in range(1, 11)
            ]
        )

        solver.add_assertion(different_answer_key)

        if solver.solve():
            second_values, second_key, second_score = read_solution(solver)

            print("\nThe answer key is not unique.")
            print("Second answer key:", second_key)
            print("John's score:", second_score)

        else:
            print("\nThe answer key is unique.")