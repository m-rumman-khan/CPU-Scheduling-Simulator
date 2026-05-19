def run_sjf(processes):
    procs = processes.copy()
    for p in procs: p.reset_stats()
    current_time = 0
    completed = 0
    n = len(procs)
    gantt_chart = []
    is_completed = {p.pid: False for p in procs}
    
    log = ["=== Shortest Job First (Non-Preemptive) ===", "Rule: Executes the process with the shortest burst time currently in the ready queue.\n"]
    
    while completed != n:
        ready_queue = [p for p in procs if p.arrival_time <= current_time and not is_completed[p.pid]]
        
        if not ready_queue:
            next_arrival = min([p.arrival_time for p in procs if not is_completed[p.pid]])
            log.append(f"⏱ Time {current_time} to {next_arrival}: Ready queue empty. CPU is Idle.")
            gantt_chart.append(("Idle", current_time, next_arrival))
            current_time = next_arrival
            continue
            
        ready_queue.sort(key=lambda p: (p.burst_time, p.arrival_time))
        p = ready_queue[0]
        
        rq_str = ", ".join([f"{r.pid}(BT:{r.burst_time})" for r in ready_queue])
        log.append(f"▶ Time {current_time}: Ready queue -> [{rq_str}]. Selected {p.pid} due to shortest burst time.")
        
        p.response_time = current_time - p.arrival_time
        p.first_start_time = current_time
        start_time = current_time
        current_time += p.burst_time
        
        p.completion_time = current_time
        p.turnaround_time = p.completion_time - p.arrival_time
        p.waiting_time = p.turnaround_time - p.burst_time
        
        gantt_chart.append((p.pid, start_time, current_time))
        is_completed[p.pid] = True
        completed += 1
        log.append(f"✅ Time {current_time}: {p.pid} finished execution.")
        
    return procs, gantt_chart, "\n".join(log)
