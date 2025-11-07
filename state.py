from abc import ABC, abstractmethod

class State(ABC):
    """Abstract base class for a state in a search space."""

    @abstractmethod
    def is_goal(self, goal_state) -> bool:
        """Check if this state equals the goal state."""
        pass

    @abstractmethod
    def get_successors(self):
        """Return a list of successor states."""
        pass

    @abstractmethod
    def __eq__(self, other):
        """Equality comparison between two states."""
        pass

    @abstractmethod
    def __hash__(self):
        """Allow state to be used in sets or as dict keys."""
        pass
