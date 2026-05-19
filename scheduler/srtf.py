def run_srtf(processes):
    procs = processes.copy()
    for p in procs: p.reset_stats()
    current_time = 0
    completed = 0
    n = len(procs)
    gantt_chart = []
    last_pid = None
    start_time = 0
    
    log = ["=== Shortest Remaining Time First (Preemptive) ===", "Rule: If a new process arrives with a shorter remaining time than the current process, it is preempted.\n"]
    
    while completed != n:
        ready_queue = [p for p in procs if p.arrival_time <= current_time and p.remaining_time > 0]
        
        if not ready_queue:
            if last_pid is not None:
                gantt_chart.append((last_pid, start_time, current_time))
                last_pid = None
            next_arrival = min([p.arrival_time for p in procs if p.remaining_time > 0])
            log.append(f"⏱ Time {current_time} to {next_arrival}: Ready queue empty. CPU is Idle.")
            gantt_chart.append(("Idle", current_time, next_arrival))
            current_time = next_arrival
            start_time = current_time
            continue
            
        ready_queue.sort(key=lambda p: (p.remaining_time, p.arrival_time))
        current_process = ready_queue[0]
        
        if current_process.pid != last_pid:
            if last_pid is not None:
                gantt_chart.append((last_pid, start_time, current_time))
                log.append(f"⏸ Time {current_time}: {last_pid} is preempted. Remaining time: {[p.remaining_time for p in procs if p.pid == last_pid][0]}.")
            rq_str = ", ".join([f"{r.pid}(RT:{r.remaining_time})" for r in ready_queue])
            log.append(f"▶ Time {current_time}: Ready queue -> [{rq_str}]. {current_process.pid} takes CPU.")
            start_time = current_time
            last_pid = current_process.pid
            
        if current_process.first_start_time == -1:
            current_process.first_start_time = current_time
            current_process.response_time = current_time - current_process.arrival_time
            
        current_process.remaining_time -= 1
        current_time += 1
        
        if current_process.remaining_time == 0:
            current_process.completion_time = current_time
            current_process.turnaround_time = current_process.completion_time - current_process.arrival_time
            current_process.waiting_time = current_process.turnaround_time - current_process.burst_time
            completed += 1
            log.append(f"✅ Time {current_time}: {current_process.pid} finished execution.")
            
    if last_pid is not None:
        gantt_chart.append((last_pid, start_time, current_time))
        
    return procs, gantt_chart, "\n".join(log)
