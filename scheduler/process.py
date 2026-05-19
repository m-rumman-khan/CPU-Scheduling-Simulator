class Process:
    """
    Represents a single process in the CPU scheduling simulation.
    """
    def __init__(self, pid: str, arrival_time: int, burst_time: int, priority: int = 0):
        self.pid = pid
        self.arrival_time = arrival_time
        self.burst_time = burst_time
        self.priority = priority
        
        # Performance Metrics
        self.completion_time = 0
        self.turnaround_time = 0
        self.waiting_time = 0
        self.response_time = -1
        
        # State variables for preemptive algorithms
        self.remaining_time = burst_time
        self.first_start_time = -1

    def reset_stats(self):
        """Resets the calculated metrics so the process can be reused in another simulation."""
        self.completion_time = 0
        self.turnaround_time = 0
        self.waiting_time = 0
        self.response_time = -1
        self.remaining_time = self.burst_time
        self.first_start_time = -1

    def __repr__(self):
        return f"Process({self.pid}, AT={self.arrival_time}, BT={self.burst_time}, Prio={self.priority})"
