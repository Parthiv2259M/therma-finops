import os
from dotenv import load_dotenv

load_dotenv()


def main():
    from tracker import PerformanceTracker
    from local_monitor import monitor_and_run
    from offload_decision import evaluate_and_offload

    tasks = [f"task_batch_{i}" for i in range(1, 11)]
    tracker = PerformanceTracker()
    monitor_and_run(tasks, evaluate_and_offload, tracker)
    tracker.display_report()


if __name__ == "__main__":
    main()
