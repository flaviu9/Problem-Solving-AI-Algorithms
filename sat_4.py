from itertools import combinations
from pysat.solvers import Glucose3
from pysat.formula import IDPool

positions = [1, 2, 3, 4]

dresses = ["black", "orange", "purple", "yellow"]
names   = ["Alice", "Grace", "Rachel", "Wendy"]
gifts   = ["board game", "doll", "earrings", "puzzle"]
ages    = ["6", "7", "10", "12"]

vpool = IDPool()
solver = Glucose3()

def v(pos, category, value):
    """Boolean variable: girl at position pos has (category=value)"""
    return vpool.id(f"{pos}_{category}_{value}")

def add_exactly_one(vars_list):
    # at least one
    solver.add_clause(vars_list)
    # at most one
    for a, b in combinations(vars_list, 2):
        solver.add_clause([-a, -b])

# 1) Each position has exactly one dress/name/gift/age
for p in positions:
    add_exactly_one([v(p, "dress", d) for d in dresses])
    add_exactly_one([v(p, "name",  n) for n in names])
    add_exactly_one([v(p, "gift",  g) for g in gifts])
    add_exactly_one([v(p, "age",   a) for a in ages])

# 2) Each value used at exactly one position (all different)
for category, values in [
    ("dress", dresses),
    ("name",  names),
    ("gift",  gifts),
    ("age",   ages),
]:
    for val in values:
        for p1, p2 in combinations(positions, 2):
            solver.add_clause([-v(p1, category, val),
                               -v(p2, category, val)])

# Helper: next to (symmetric adjacency)
def link_next_to(cat1, val1, cat2, val2):
    for i in positions:
        for j in positions:
            if abs(i - j) != 1:
                solver.add_clause([-v(i, cat1, val1), -v(j, cat2, val2)])

# Helper: A is immediately after B  => pos(A) = pos(B) + 1
def link_immediately_after(catA, valA, catB, valB):
    # A can't be first, B can't be last
    solver.add_clause([-v(1, catA, valA)])
    solver.add_clause([-v(4, catB, valB)])

    # B at i -> A at i+1
    for i in range(1, 4):
        solver.add_clause([-v(i, catB, valB), v(i + 1, catA, valA)])

    # A at j -> B at j-1
    for j in range(2, 5):
        solver.add_clause([-v(j, catA, valA), v(j - 1, catB, valB)])

# Helper: A is somewhere to the right of B  => pos(A) > pos(B)
def right_of(catA, valA, catB, valB):
    for pA in positions:
        for pB in positions:
            if pA <= pB:
                solver.add_clause([-v(pA, catA, valA), -v(pB, catB, valB)])

# Helper: tie A <-> B on same person
def tie_same_pos(cat1, val1, cat2, val2):
    for p in positions:
        solver.add_clause([-v(p, cat1, val1), v(p, cat2, val2)])
        solver.add_clause([-v(p, cat2, val2), v(p, cat1, val1)])

# 1. The 10-year-old girl is in the second position.
solver.add_clause([v(2, "age", "10")])

# 2. The girl who brought the Board game is in the first position.
solver.add_clause([v(1, "gift", "board game")])

# 3. Rachel is in the third position.
solver.add_clause([v(3, "name", "Rachel")])

# 4. The girl who brought Earrings is 6 years old.
tie_same_pos("gift", "earrings", "age", "6")

# 5. The girl in the Purple dress is immediately after Alice.
link_immediately_after("dress", "purple", "name", "Alice")

# 6. The girl who brought the Puzzle is immediately after the 7-year-old girl.
link_immediately_after("gift", "puzzle", "age", "7")

# 7. The 12-year-old girl is immediately after Wendy.
link_immediately_after("age", "12", "name", "Wendy")

# 8. The girl in the Black dress is 12 years old.
tie_same_pos("dress", "black", "age", "12")

# 9. Grace is somewhere to the right of the girl in the Black dress.
right_of("name", "Grace", "dress", "black")

# 10. The girl who brought the Doll is immediately before the girl in the Orange dress.
#     Doll immediately before Orange  <=> Orange immediately after Doll
link_immediately_after("dress", "orange", "gift", "doll")

# ----- Solve and print -----
if solver.solve():
    model = solver.get_model()

    def is_true(lit):
        return lit in model

    for p in positions:
        name  = next(n for n in names   if is_true(v(p, "name",  n)))
        dress = next(d for d in dresses if is_true(v(p, "dress", d)))
        gift  = next(g for g in gifts   if is_true(v(p, "gift",  g)))
        age   = next(a for a in ages    if is_true(v(p, "age",   a)))
        print(f"Girl #{p}: {name:6s} | {dress:6s} | {gift:10s} | {age} years")
else:
    print("No solution (clauses are contradictory).")