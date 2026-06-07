from typing import List, Dict
from dataclasses import dataclass

@dataclass
class PrintJob:
    id: str
    volume: float
    priority: int
    print_time: int

@dataclass
class PrinterConstraints:
    max_volume: float
    max_items: int

def optimize_printing(print_jobs: List[Dict], constraints: Dict) -> Dict:
    """
    Optimizes the 3D printing queue according to printer priorities and limitations.
    
    1) Stable sorts jobs by priority (1 is highest).
    2) Forms batches matching max_volume and max_items restrictions.
    3) Calculates batch process duration as max(print_time) within that batch.
    """
    if not isinstance(print_jobs, list):
        raise TypeError("print_jobs should be a list")
        
    max_volume = float(constraints["max_volume"])
    max_items = int(constraints["max_items"])

    jobs: List[PrintJob] = []
    for j in print_jobs:
        job = PrintJob(
            id=str(j["id"]),
            volume=float(j["volume"]),
            priority=int(j["priority"]),
            print_time=int(j["print_time"]),
        )
        if job.volume <= 0 or job.print_time <= 0 or job.priority not in (1, 2, 3):
            raise ValueError(f"Invalid parameters found inside job task: {job.id}")
        jobs.append(job)

    jobs_sorted = sorted(jobs, key=lambda x: x.priority)

    print_order: List[str] = []
    total_time = 0

    current_batch: List[PrintJob] = []
    current_volume = 0.0
    current_max_time = 0

    for job in jobs_sorted:
        if job.volume > max_volume:
            raise ValueError(f"Job {job.id} volume exceeds total printer capacity.")

        can_add_by_volume = (current_volume + job.volume) <= max_volume
        can_add_by_items = (len(current_batch) + 1) <= max_items

        if current_batch and (not can_add_by_volume or not can_add_by_items):
            total_time += current_max_time
            current_batch.clear()
            current_volume = 0.0
            current_max_time = 0

        current_batch.append(job)
        current_volume += job.volume
        current_max_time = max(current_max_time, job.print_time)
        print_order.append(job.id)

    if current_batch:
        total_time += current_max_time

    return {
        "print_order": print_order,
        "total_time": total_time
    }


def test_printing_optimization():
    test1_jobs = [
        {"id": "M1", "volume": 100, "priority": 1, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 1, "print_time": 150}
    ]

    test2_jobs = [
        {"id": "M1", "volume": 100, "priority": 2, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 3, "print_time": 150}
    ]

    test3_jobs = [
        {"id": "M1", "volume": 250, "priority": 1, "print_time": 180},
        {"id": "M2", "volume": 200, "priority": 1, "print_time": 150},
        {"id": "M3", "volume": 180, "priority": 2, "print_time": 120}
    ]

    constraints = {
        "max_volume": 300,
        "max_items": 2
    }

    print("Test 1 (equal priority):")
    result1 = optimize_printing(test1_jobs, constraints)
    print(f"Print order: {result1['print_order']}")
    print(f"Total time: {result1['total_time']} minutes")

    print("\nTest 2 (different priorities):")
    result2 = optimize_printing(test2_jobs, constraints)
    print(f"Print order: {result2['print_order']}")
    print(f"Total time: {result2['total_time']} minutes")

    print("\nTest 3 (exceeding limits):")
    result3 = optimize_printing(test3_jobs, constraints)
    print(f"Print order: {result3['print_order']}")
    print(f"Total time: {result3['total_time']} minutes")


if __name__ == "__main__":
    print("\n--- Task 2 Execution ---")
    test_printing_optimization()