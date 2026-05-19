def run_fcfs(processes):
    procs = sorted(processes, key=lambda p: p.arrival_time)
    current_time = 0
    gantt_chart = []
    log = ["=== First Come First Serve (FCFS) ===", "Rule: Processes are executed strictly in the order they arrive in the ready queue.\n"]
    
    for p in procs:
        p.reset_stats()
        if current_time < p.arrival_time:
            log.append(f"⏱ Time {current_time} to {p.arrival_time}: CPU is Idle (waiting for {p.pid}).")
            gantt_chart.append(("Idle", current_time, p.arrival_time))
            current_time = p.arrival_time
            
        p.response_time = current_time - p.arrival_time
        p.first_start_time = current_time
        start_time = current_time
        
        log.append(f"▶ Time {current_time}: {p.pid} starts executing (Burst Time: {p.burst_time}).")
        current_time += p.burst_time
        
        p.completion_time = current_time
        p.turnaround_time = p.completion_time - p.arrival_time
        p.waiting_time = p.turnaround_time - p.burst_time
        gantt_chart.append((p.pid, start_time, current_time))
        log.append(f"✅ Time {current_time}: {p.pid} finished execution.")
        
    return procs, gantt_chart, "\n".join(log)
