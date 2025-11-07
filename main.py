from hanoi_problem import TowerOfHanoiProblem

def dfs(problem, state, visited):
    if problem.goal_test(state):
        return [state]
    visited.add(state)
    for next_state in problem.successor_function(state):
        if next_state not in visited:
            path = dfs(problem, next_state, visited)
            if path:
                return [state] + path
    return None

if __name__ == "__main__":
    hanoi = TowerOfHanoiProblem(3)
    print("Initial:", hanoi.initial_state)
    solution = dfs(hanoi, hanoi.initial_state, set())
    if solution:
        print("\nSolution path:")
        for step in solution:
            print(step)
    else:
        print("No solution found.")
