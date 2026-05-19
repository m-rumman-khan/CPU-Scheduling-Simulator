import sys
import os

# Ensure the subdirectories are in the python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from gui.app import CPUSchedulerApp

def main():
    print("Starting CPU Scheduling Simulator...")
    app = CPUSchedulerApp()
    app.mainloop()

if __name__ == "__main__":
    main()
