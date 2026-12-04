"""
Bot_Fucker — Stats Tracker
A Nukers Territory Tool
"""


class Stats:
    """Mutable stats container for a single operation run."""

    __slots__ = ('pruned', 'prune_fail', 'left', 'leave_fail', 'members_pruned')

    def __init__(self):
        self.reset()

    def reset(self):
        self.pruned = 0
        self.prune_fail = 0
        self.left = 0
        self.leave_fail = 0
        self.members_pruned = 0

    def as_dict(self):
        return {
            'pruned': self.pruned,
            'prune_fail': self.prune_fail,
            'left': self.left,
            'leave_fail': self.leave_fail,
            'members_pruned': self.members_pruned,
        }

    def __repr__(self):
        return (
            f"Stats(pruned={self.pruned}, prune_fail={self.prune_fail}, "
            f"left={self.left}, leave_fail={self.leave_fail}, "
            f"members_pruned={self.members_pruned})"
        )
