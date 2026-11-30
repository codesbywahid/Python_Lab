from typing import Dict, List, Generic, TypeVar, Optional, Set
from abc import ABC, abstractmethod

V = TypeVar('V')  # variable type
D = TypeVar('D')  # domain type

class Constraint(Generic[V, D], ABC):
    """Abstract base class for a binary/unary constraint."""

    def __init__(self, variables: List[V]) -> None:
        self.variables = variables

    @abstractmethod
    def satisfied(self, assignment: Dict[V, D]) -> bool:
        ...


class CSP(Generic[V, D]):  
    def __init__(self, variables: List[V], domains: Dict[V, List[D]]) -> None:
        self.variables: List[V] = variables
        self.domains: Dict[V, List[D]] = domains
        self.constraints: Dict[V, List[Constraint[V, D]]] = {}
        for variable in self.variables:
            self.constraints[variable] = []
            if variable not in self.domains:
                raise LookupError("Every variable should have a domain assigned to it.")

    def add_constraint(self, constraint: Constraint[V, D]) -> None:
        for variable in constraint.variables:
            if variable not in self.variables:
                raise LookupError("Variable in constraint not in CSP")
            self.constraints[variable].append(constraint)

    def consistent(self, variable: V, assignment: Dict[V, D]) -> bool:
        """Check that all constraints involving `variable` are satisfied."""
        for constraint in self.constraints[variable]:
            if not constraint.satisfied(assignment):
                return False
        return True

    def backtracking_search(self, assignment: Dict[V, D] = {}) -> Optional[Dict[V, D]]:
        # Assignment is complete if every variable is assigned
        if len(assignment) == len(self.variables):
            return assignment

        # Get all variables in the CSP but not in the assignment
        unassigned = [v for v in self.variables if v not in assignment]

        # Get the first unassigned variable (simple variable ordering)
        first: V = unassigned[0]

        for value in self.domains[first]:
            local_assignment = assignment.copy()
            local_assignment[first] = value
            # If we're still consistent, recurse
            if self.consistent(first, local_assignment):
                result = self.backtracking_search(local_assignment)
                if result is not None:
                    return result
        return None


# ---------------------------------------------------------------
# Map-coloring constraint
# ---------------------------------------------------------------
class MapColoringConstraint(Constraint[str, str]):
    def __init__(self, place1: str, place2: str) -> None:
        super().__init__([place1, place2])
        self.place1 = place1
        self.place2 = place2

    def satisfied(self, assignment: Dict[str, str]) -> bool:
        # If either place is not yet assigned, the constraint is trivially satisfied
        if self.place1 not in assignment or self.place2 not in assignment:
            return True
        # Constraint is satisfied only when the two colors differ
        return assignment[self.place1] != assignment[self.place2]


# ---------------------------------------------------------------
# Australia problem setup
# ---------------------------------------------------------------
if __name__ == "__main__":
    variables: List[str] = [
        "Western Australia",
        "Northern Territory",
        "South Australia",
        "Queensland",
        "New South Wales",
        "Victoria",
        "Tasmania",
    ]

    domains: Dict[str, List[str]] = {}
    for variable in variables:
        domains[variable] = ["red", "green", "blue"]

    csp: CSP[str, str] = CSP(variables, domains)

    # Borders between regions (undirected -> one binary constraint each)
    borders = [
        ("Western Australia", "Northern Territory"),
        ("Western Australia", "South Australia"),
        ("Northern Territory", "South Australia"),
        ("Northern Territory", "Queensland"),
        ("South Australia", "Queensland"),
        ("South Australia", "New South Wales"),
        ("South Australia", "Victoria"),
        ("Queensland", "New South Wales"),
        ("New South Wales", "Victoria"),
    ]

    for a, b in borders:
        csp.add_constraint(MapColoringConstraint(a, b))

    solution = csp.backtracking_search()
    if solution is None:
        print("No solution found!")
    else:
        for region, color in solution.items():
            print(f"{region}: {color}")