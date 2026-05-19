import sys
from scheduler.process import Process
from scheduler.fcfs import run_fcfs
from scheduler.sjf import run_sjf
from scheduler.srtf import run_srtf
from scheduler.priority_np import run_priority_np
from scheduler.priority_p import run_priority_p
from scheduler.round_robin import run_round_robin

def test_algos():
    procs = [
        Process("P1", 0, 5, 2),
        Process("P2", 1, 3, 1),
        Process("P3", 2, 8, 4),
        Process("P4", 3, 6, 3)
    ]
    
    print("Testing FCFS...")
    ps, g = run_fcfs([Process(p.pid, p.arrival_time, p.burst_time, p.priority) for p in procs])
    print("FCFS gantt:", g)

    print("Testing SJF...")
    ps, g = run_sjf([Process(p.pid, p.arrival_time, p.burst_time, p.priority) for p in procs])
    print("SJF gantt:", g)

    print("Testing SRTF...")
    ps, g = run_srtf([Process(p.pid, p.arrival_time, p.burst_time, p.priority) for p in procs])
    print("SRTF gantt:", g)

    print("Testing Priority NP...")
    ps, g = run_priority_np([Process(p.pid, p.arrival_time, p.burst_time, p.priority) for p in procs])
    print("Priority NP gantt:", g)

    print("Testing Priority P...")
    ps, g = run_priority_p([Process(p.pid, p.arrival_time, p.burst_time, p.priority) for p in procs])
    print("Priority P gantt:", g)

    print("Testing Round Robin...")
    ps, g = run_round_robin([Process(p.pid, p.arrival_time, p.burst_time, p.priority) for p in procs], 2)
    print("RR gantt:", g)

if __name__ == "__main__":
    test_algos()
