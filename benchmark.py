"""
Benchmark script for Artemis Discovery.
Writes artemis_results.json to the project root after each run.
Artemis picks this file up automatically to track custom metrics.
Modified to test the agent.
"""

import json
import time
from data_processor import process_numbers, process_text


def run_benchmark():
    results = []

    for size in [200, 500, 1000]:
        t0 = time.perf_counter()
        process_numbers(size)
        numbers_time = time.perf_counter() - t0

        t0 = time.perf_counter()
        process_text(300)
        text_time = time.perf_counter() - t0

        results.append({
            "numbers_time_ms": round(numbers_time * 1000, 3),
            "text_time_ms":    round(text_time * 1000, 3),
            "total_time_ms":   round((numbers_time + text_time) * 1000, 3),
        })
        print(f"size={size:4d}  numbers={numbers_time * 1000:.1f}ms  text={text_time * 1000:.1f}ms")

    with open("artemis_results.json", "w") as f:
        json.dump(results, f, indent=2)

    print(f"\nartemis_results.json written ({len(results)} measurements)")


if __name__ == "__main__":
    run_benchmark()
