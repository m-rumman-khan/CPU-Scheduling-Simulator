def run_round_robin(processes, time_quantum):
    procs = processes.copy()
    procs.sort(key=lambda p: p.arrival_time)
    for p in procs: p.reset_stats()
    current_time = 0
    completed = 0
    n = len(procs)
    gantt_chart = []
    ready_queue = []
    is_in_queue = {p.pid: False for p in procs}
    
    log = [f"=== Round Robin (Time Quantum: {time_quantum}) ===", "Rule: Each process gets a max of 1 Time Quantum before moving to the back of the queue.\n"]
    
    for p in procs:
        if p.arrival_time <= current_time and p.remaining_time > 0:
            ready_queue.append(p)
            is_in_queue[p.pid] = True
            
    while completed != n:
        if not ready_queue:
            next_arrival = min([p.arrival_time for p in procs if p.remaining_time > 0])
            log.append(f"⏱ Time {current_time} to {next_arrival}: CPU is Idle.")
            gantt_chart.append(("Idle", current_time, next_arrival))
            current_time = next_arrival
            for p in procs:
                if p.arrival_time <= current_time and p.remaining_time > 0 and not is_in_queue[p.pid]:
                    ready_queue.append(p)
                    is_in_queue[p.pid] = True
            continue
            
        current_process = ready_queue.pop(0)
        is_in_queue[current_process.pid] = False
        
        if current_process.first_start_time == -1:
            current_process.first_start_time = current_time
            current_process.response_time = current_time - current_process.arrival_time
            
        start_time = current_time
        exec_time = min(time_quantum, current_process.remaining_time)
        
        log.append(f"▶ Time {current_time}: {current_process.pid} takes CPU for {exec_time} units (Remaining: {current_process.remaining_time}).")
        
        current_process.remaining_time -= exec_time
        current_time += exec_time
        gantt_chart.append((current_process.pid, start_time, current_time))
        
        for p in procs:
            if p.arrival_time <= current_time and p.arrival_time > start_time and p.remaining_time > 0 and not is_in_queue[p.pid]:
                ready_queue.append(p)
                is_in_queue[p.pid] = True
                
        if current_process.remaining_time > 0:
            ready_queue.append(current_process)
            is_in_queue[current_process.pid] = True
            log.append(f"⏸ Time {current_time}: {current_process.pid} preempted (moved to back of queue).")
        else:
            current_process.completion_time = current_time
            current_process.turnaround_time = current_process.completion_time - current_process.arrival_time
            current_process.waiting_time = current_process.turnaround_time - current_process.burst_time
            completed += 1
            log.append(f"✅ Time {current_time}: {current_process.pid} finished execution.")
            
    return procs, gantt_chart, "\n".join(log)
