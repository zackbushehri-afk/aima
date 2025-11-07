from problem import Problem
from state import State
import copy

class HanoiState(State):
    def __init__(self, pegs):
        # pegs is a list of lists, e.g. [[3,2,1], [], []]
        self.pegs = [list(peg) for peg in pegs]

    def is_goal(self, goal_state):
        return self.pegs == goal_state.pegs

    def get_successors(self):
        successors = []
        for i in range(3):  # from peg i
            if not self.pegs[i]:
                continue
            disk = self.pegs[i][-1]
            for j in range(3):  # to peg j
                if i == j:
                    continue
                if not self.pegs[j] or self.pegs[j][-1] > disk:
                    new_pegs = copy.deepcopy(self.pegs)
                    new_pegs[j].append(new_pegs[i].pop())
                    successors.append(HanoiState(new_pegs))
        return successors

    def __eq__(self, other):
        return isinstance(other, HanoiState) and self.pegs == other.pegs

    def __hash__(self):
        return hash(tuple(tuple(peg) for peg in self.pegs))

    def __repr__(self):
        return str(self.pegs)


class TowerOfHanoiProblem(Problem):
    def __init__(self, num_disks):
        initial_state = HanoiState([list(range(num_disks, 0, -1)), [], []])
        goal_state = HanoiState([[], [], list(range(num_disks, 0, -1))])
        super().__init__(initial_state, goal_state)

    def successor_function(self, state):
        return state.get_successors()

    def goal_test(self, state):
        return state.is_goal(self.goal_state)

    def result(self, state, action):
        # in this case, action = resulting state
        return action
