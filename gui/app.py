import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import csv
import sv_ttk

from scheduler.process import Process
from scheduler.fcfs import run_fcfs
from scheduler.sjf import run_sjf
from scheduler.srtf import run_srtf
from scheduler.priority_np import run_priority_np
from scheduler.priority_p import run_priority_p
from scheduler.round_robin import run_round_robin

class CPUSchedulerApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("CPU Scheduling Simulator & Visualizer")
        self.geometry("950x700")  # More compact default size
        self.minsize(800, 600)    # Don't let it shrink too much
        self.processes = []
        
        # Apply modern SaaS-like theme
        sv_ttk.set_theme("light")
        
        self.create_widgets()

    def create_widgets(self):
        # Configure root to be completely responsive
        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)

        # Main container with Grid layout
        main_container = ttk.Frame(self, padding=15)
        main_container.grid(row=0, column=0, sticky="nsew")
        main_container.columnconfigure(0, weight=1)
        # Give weights to table and chart so they expand to fill extra space
        main_container.rowconfigure(3, weight=2) # Data table
        main_container.rowconfigure(4, weight=3) # Gantt chart

        # --- 1. HEADER ---
        header_frame = ttk.Frame(main_container)
        header_frame.grid(row=0, column=0, sticky="ew", pady=(0, 10))
        header_frame.columnconfigure(0, weight=1)
        
        title_label = ttk.Label(header_frame, text="CPU Scheduling Dashboard", font=("Segoe UI Variable Display", 20, "bold"))
        title_label.grid(row=0, column=0, sticky="w")
        
        theme_btn = ttk.Button(header_frame, text="Toggle Theme", command=sv_ttk.toggle_theme)
        theme_btn.grid(row=0, column=1, sticky="e")

        # --- 2. TOP SECTION (INPUT & SETTINGS) ---
        top_section = ttk.Frame(main_container)
        top_section.grid(row=1, column=0, sticky="ew")
        top_section.columnconfigure(0, weight=3)
        top_section.columnconfigure(1, weight=2)

        # Input Card (Stacked in 2 rows to save horizontal space)
        input_frame = ttk.LabelFrame(top_section, text="Add New Process", padding=10)
        input_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 5))
        input_frame.columnconfigure(1, weight=1)
        input_frame.columnconfigure(3, weight=1)
        
        ttk.Label(input_frame, text="PID:").grid(row=0, column=0, padx=2, pady=2, sticky="e")
        self.pid_entry = ttk.Entry(input_frame, width=8)
        self.pid_entry.grid(row=0, column=1, padx=2, pady=2, sticky="ew")
        self.pid_entry.insert(0, "P1")
        
        ttk.Label(input_frame, text="Arrival Time:").grid(row=0, column=2, padx=2, pady=2, sticky="e")
        self.at_entry = ttk.Entry(input_frame, width=8)
        self.at_entry.grid(row=0, column=3, padx=2, pady=2, sticky="ew")
        
        ttk.Label(input_frame, text="Burst Time:").grid(row=1, column=0, padx=2, pady=2, sticky="e")
        self.bt_entry = ttk.Entry(input_frame, width=8)
        self.bt_entry.grid(row=1, column=1, padx=2, pady=2, sticky="ew")
        
        ttk.Label(input_frame, text="Priority:").grid(row=1, column=2, padx=2, pady=2, sticky="e")
        self.prio_entry = ttk.Entry(input_frame, width=8)
        self.prio_entry.insert(0, "0")
        self.prio_entry.grid(row=1, column=3, padx=2, pady=2, sticky="ew")
        
        btn_frame = ttk.Frame(input_frame)
        btn_frame.grid(row=0, column=4, rowspan=2, padx=10, sticky="ns")
        ttk.Button(btn_frame, text="+ Add", style="Accent.TButton", command=self.add_process).pack(fill="x", pady=2)
        ttk.Button(btn_frame, text="Clear", command=self.clear_processes).pack(fill="x", pady=2)

        # Settings Card
        settings_frame = ttk.LabelFrame(top_section, text="Simulation Settings", padding=10)
        settings_frame.grid(row=0, column=1, sticky="nsew", padx=(5, 0))
        settings_frame.columnconfigure(1, weight=1)
        
        ttk.Label(settings_frame, text="Algorithm:").grid(row=0, column=0, padx=5, pady=2, sticky="w")
        self.algo_var = tk.StringVar()
        self.algo_combo = ttk.Combobox(settings_frame, textvariable=self.algo_var, state="readonly")
        self.algo_combo['values'] = ("FCFS", "SJF (Non-Preemptive)", "SRTF (Preemptive)", "Priority (Non-Preemptive)", "Priority (Preemptive)", "Round Robin")
        self.algo_combo.current(0)
        self.algo_combo.grid(row=0, column=1, padx=5, pady=2, sticky="ew")
        
        # Auto-run simulation when a new algorithm is selected from the dropdown
        self.algo_combo.bind("<<ComboboxSelected>>", lambda e: self.run_simulation() if self.processes else None)
        
        ttk.Label(settings_frame, text="Quantum (RR):").grid(row=1, column=0, padx=5, pady=2, sticky="w")
        self.tq_entry = ttk.Entry(settings_frame, width=6)
        self.tq_entry.insert(0, "2")
        self.tq_entry.grid(row=1, column=1, padx=5, pady=2, sticky="w")

        run_btn = ttk.Button(settings_frame, text="▶ Run Sim", style="Accent.TButton", command=self.run_simulation)
        run_btn.grid(row=0, column=2, rowspan=2, padx=10, sticky="ns")

        # --- 3. METRICS KPI CARDS ---
        kpi_frame = ttk.Frame(main_container)
        kpi_frame.grid(row=2, column=0, sticky="ew", pady=10)
        kpi_frame.columnconfigure(0, weight=1)
        kpi_frame.columnconfigure(1, weight=1)
        
        self.avg_wt_var = tk.StringVar(value="0.00 ms")
        self.avg_tat_var = tk.StringVar(value="0.00 ms")
        
        wt_card = ttk.LabelFrame(kpi_frame, text="Average Waiting Time", padding=5)
        wt_card.grid(row=0, column=0, sticky="ew", padx=(0, 5))
        ttk.Label(wt_card, textvariable=self.avg_wt_var, font=("Segoe UI Variable Display", 16, "bold"), foreground="#4F46E5").pack(pady=2)
        
        tat_card = ttk.LabelFrame(kpi_frame, text="Average Turnaround Time", padding=5)
        tat_card.grid(row=0, column=1, sticky="ew", padx=(5, 10))
        ttk.Label(tat_card, textvariable=self.avg_tat_var, font=("Segoe UI Variable Display", 16, "bold"), foreground="#0D9488").pack(pady=2)
        
        export_btn = ttk.Button(kpi_frame, text="Export CSV", command=self.export_csv)
        export_btn.grid(row=0, column=2, sticky="e")

        # --- 4. DATA TABLE ---
        table_frame = ttk.Frame(main_container)
        table_frame.grid(row=3, column=0, sticky="nsew")
        
        tree_scroll = ttk.Scrollbar(table_frame)
        tree_scroll.pack(side="right", fill="y")
        
        # Reduced height to prevent vertical overflow
        self.tree = ttk.Treeview(table_frame, columns=("PID", "AT", "BT", "Prio", "CT", "TAT", "WT", "RT"), show='headings', height=4, yscrollcommand=tree_scroll.set)
        for col in self.tree['columns']:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=50, anchor=tk.CENTER) # Narrower columns
        self.tree.pack(side="left", fill="both", expand=True)
        tree_scroll.config(command=self.tree.yview)

        # --- 5. GANTT CHART ---
        self.chart_frame = ttk.LabelFrame(main_container, text="Gantt Chart Visualization", padding=5)
        self.chart_frame.grid(row=4, column=0, sticky="nsew", pady=(10, 0))
        self.canvas = None

        # --- 6. EXPLANATION SECTION ---
        explanation_frame = ttk.LabelFrame(main_container, text="Step-by-Step Execution Justification", padding=5)
        explanation_frame.grid(row=5, column=0, sticky="nsew", pady=(10, 0))
        main_container.rowconfigure(5, weight=2)
        
        self.explanation_text = tk.Text(explanation_frame, height=5, wrap="word", font=("Consolas", 10))
        self.explanation_text.pack(side="left", fill="both", expand=True)
        
        expl_scroll = ttk.Scrollbar(explanation_frame, command=self.explanation_text.yview)
        expl_scroll.pack(side="right", fill="y")
        self.explanation_text.config(yscrollcommand=expl_scroll.set)
        self.explanation_text.insert(tk.END, "Add processes and run a simulation to see the step-by-step justification here.")
        self.explanation_text.config(state=tk.DISABLED)

    def add_process(self):
        try:
            pid = self.pid_entry.get().strip()
            at = int(self.at_entry.get())
            bt = int(self.bt_entry.get())
            prio = int(self.prio_entry.get())
            
            if not pid or bt <= 0 or at < 0:
                raise ValueError
                
            self.processes.append(Process(pid, at, bt, prio))
            self.update_table()
            
            self.pid_entry.delete(0, tk.END)
            self.pid_entry.insert(0, f"P{len(self.processes) + 1}")
            self.at_entry.delete(0, tk.END)
            self.bt_entry.delete(0, tk.END)
            self.prio_entry.delete(0, tk.END)
            self.prio_entry.insert(0, "0")
            
        except ValueError:
            messagebox.showerror("Input Error", "Please enter valid process data.\n- AT, BT, Prio must be integers.\n- Burst Time must be > 0.\n- Arrival Time must be >= 0.")

    def clear_processes(self):
        self.processes = []
        self.update_table()
        if self.canvas:
            self.canvas.get_tk_widget().destroy()
            self.canvas = None
        self.avg_wt_var.set("0.00 ms")
        self.avg_tat_var.set("0.00 ms")

    def update_table(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        for p in self.processes:
            self.tree.insert("", tk.END, values=(
                p.pid, p.arrival_time, p.burst_time, p.priority, 
                p.completion_time, p.turnaround_time, p.waiting_time, p.response_time
            ))

    def run_simulation(self):
        if not self.processes:
            messagebox.showwarning("Warning", "No processes available.")
            return
            
        algo = self.algo_var.get()
        procs = [Process(p.pid, p.arrival_time, p.burst_time, p.priority) for p in self.processes]
        gantt = []
        
        try:
            log = ""
            if algo == "FCFS":
                self.processes, gantt, log = run_fcfs(procs)
            elif algo == "SJF (Non-Preemptive)":
                self.processes, gantt, log = run_sjf(procs)
            elif algo == "SRTF (Preemptive)":
                self.processes, gantt, log = run_srtf(procs)
            elif algo == "Priority (Non-Preemptive)":
                self.processes, gantt, log = run_priority_np(procs)
            elif algo == "Priority (Preemptive)":
                self.processes, gantt, log = run_priority_p(procs)
            elif algo == "Round Robin":
                tq = int(self.tq_entry.get())
                if tq <= 0: raise ValueError("Time Quantum must be > 0")
                self.processes, gantt, log = run_round_robin(procs, tq)
                
            self.update_table()
            self.draw_gantt(gantt)
            
            # Update Explanation Text
            self.explanation_text.config(state=tk.NORMAL)
            self.explanation_text.delete(1.0, tk.END)
            self.explanation_text.insert(tk.END, log)
            self.explanation_text.config(state=tk.DISABLED)
            
            avg_wt = sum(p.waiting_time for p in self.processes) / len(self.processes)
            avg_tat = sum(p.turnaround_time for p in self.processes) / len(self.processes)
            self.avg_wt_var.set(f"{avg_wt:.2f} ms")
            self.avg_tat_var.set(f"{avg_tat:.2f} ms")
            
        except Exception as e:
            messagebox.showerror("Error", f"Simulation failed:\n{str(e)}")

    def draw_gantt(self, gantt):
        if self.canvas:
            self.canvas.get_tk_widget().destroy()
            
        # Thinner figure for smaller screens
        fig, ax = plt.subplots(figsize=(8, 1.5))
        
        cmap = plt.get_cmap('Set3')
        unique_pids = list(set([p.pid for p in self.processes]))
        color_map = {pid: cmap(i / len(unique_pids) if len(unique_pids)>0 else 0) for i, pid in enumerate(unique_pids)}
        color_map["Idle"] = "#E5E7EB"
        
        y = 10
        height = 5
        
        for segment in gantt:
            pid, start, end = segment
            duration = end - start
            color = color_map.get(pid, "#E5E7EB")
            
            hatch = '///' if pid == "Idle" else ''
            
            ax.broken_barh([(start, duration)], (y, height), facecolors=color, edgecolor='#4B5563', linewidth=1, hatch=hatch)
            
            text_color = '#111827'
            ax.text(start + duration/2, y + height/2, pid, ha='center', va='center', color=text_color, fontweight='bold', fontsize=9)
            
        ax.set_ylim(5, 20)
        ax.set_xlim(0, gantt[-1][2] + 2 if gantt else 10)
        ax.set_xlabel('Time Units', fontsize=9, color='#374151')
        ax.set_yticks([])
        
        xticks = [segment[1] for segment in gantt] + [gantt[-1][2]] if gantt else []
        ax.set_xticks(sorted(list(set(xticks))))
        ax.tick_params(colors='#374151', labelsize=8)
        
        ax.grid(True, axis='x', linestyle='--', alpha=0.3, color='#9CA3AF')
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        ax.spines['left'].set_visible(False)
        ax.spines['bottom'].set_color('#D1D5DB')
        
        fig.patch.set_alpha(0.0)
        ax.patch.set_alpha(0.0)
        
        fig.tight_layout()
        
        self.canvas = FigureCanvasTkAgg(fig, master=self.chart_frame)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill="both", expand=True)

    def export_csv(self):
        if not self.processes: 
            messagebox.showwarning("Warning", "No results to export. Run a simulation first.")
            return
        try:
            # Let the user choose where to save the file
            file_path = filedialog.asksaveasfilename(
                defaultextension=".csv",
                filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
                title="Save Results As",
                initialfile=f"results_{self.algo_var.get().replace(' ', '_').replace('(', '').replace(')', '')}.csv"
            )
            
            if not file_path:
                return # User cancelled the save dialog
                
            with open(file_path, "w", newline="") as f:
                writer = csv.writer(f)
                
                # Add a header with the algorithm name
                writer.writerow(["Algorithm:", self.algo_var.get()])
                writer.writerow([]) # Empty row
                
                writer.writerow(["PID", "AT", "BT", "Prio", "CT", "TAT", "WT", "RT"])
                for p in self.processes:
                    writer.writerow([p.pid, p.arrival_time, p.burst_time, p.priority, p.completion_time, p.turnaround_time, p.waiting_time, p.response_time])
                
                # Write averages
                writer.writerow([])
                writer.writerow(["Average Waiting Time", self.avg_wt_var.get()])
                writer.writerow(["Average Turnaround Time", self.avg_tat_var.get()])
                
            messagebox.showinfo("Success", f"Results successfully saved to:\n{file_path}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save file:\n{str(e)}")
