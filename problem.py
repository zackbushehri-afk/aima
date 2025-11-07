from abc import ABC, abstractmethod

class Problem(ABC):
    """Abstract class representing a general search problem."""

    def __init__(self, initial_state, goal_state=None):
        self.initial_state = initial_state
        self.goal_state = goal_state

    @abstractmethod
    def successor_function(self, state):
        """Return all possible successor states from the given state."""
        pass

    @abstractmethod
    def goal_test(self, state):
        """Check if the given state satisfies the goal condition."""
        pass

    @abstractmethod
    def result(self, state, action):
        """Return the resulting state after applying an action to a state."""
        pass
