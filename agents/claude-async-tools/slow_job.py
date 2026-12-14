"""Stand-in for a slow job (CI run, sequencing QC, report export).

Sleeps for a while, then prints a small QC summary. Replace it with your
real command in async_agent.py (JOB_COMMAND).
"""

import argparse
import random
import time


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seconds", type=int, default=20, help="how long the job takes")
    args = parser.parse_args()

    time.sleep(args.seconds)

    random.seed(42)  # deterministic output for the example
    samples = ["S1", "S2", "S3", "S4"]
    print("sample\treads_M\tpct_q30\tpct_dup")
    for s in samples:
        reads = round(random.uniform(18, 42), 1)
        q30 = round(random.uniform(82, 95), 1)
        dup = round(random.uniform(5, 35), 1)
        print(f"{s}\t{reads}\t{q30}\t{dup}")


if __name__ == "__main__":
    main()
