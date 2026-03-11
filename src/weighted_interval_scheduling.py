from __future__ import annotations

from bisect import bisect_right
from dataclasses import dataclass


@dataclass(frozen=True)
class Job:
    start: int
    end: int
    weight: int
    name: str = ""


@dataclass(frozen=True)
class ScheduleResult:
    total_weight: int
    selected_jobs: tuple[Job, ...]


def compute_optimal_schedule(jobs: list[Job]) -> ScheduleResult:
    """
    Compute an optimal non-overlapping schedule with maximum total weight.

    Time complexity: O(n log n)
    Space complexity: O(n)
    """
    if not jobs:
        return ScheduleResult(total_weight=0, selected_jobs=())

    _validate_jobs(jobs)

    sorted_jobs = sorted(jobs, key=lambda job: job.end)
    end_times = [job.end for job in sorted_jobs]
    predecessor = _build_predecessor_table(sorted_jobs, end_times)

    # dp[i] is the best weight using the first i jobs from sorted_jobs.
    dp = [0] * (len(sorted_jobs) + 1)
    take = [False] * (len(sorted_jobs) + 1)

    for i in range(1, len(sorted_jobs) + 1):
        job = sorted_jobs[i - 1]
        include_weight = job.weight + dp[predecessor[i - 1] + 1]
        exclude_weight = dp[i - 1]
        if include_weight >= exclude_weight:
            dp[i] = include_weight
            take[i] = True
        else:
            dp[i] = exclude_weight

    selected: list[Job] = []
    i = len(sorted_jobs)
    while i > 0:
        if take[i]:
            chosen = sorted_jobs[i - 1]
            selected.append(chosen)
            i = predecessor[i - 1] + 1
        else:
            i -= 1

    selected.reverse()
    return ScheduleResult(total_weight=dp[-1], selected_jobs=tuple(selected))


def _build_predecessor_table(sorted_jobs: list[Job], end_times: list[int]) -> list[int]:
    predecessor: list[int] = []
    for job in sorted_jobs:
        # Right-most job ending at or before current start.
        pred_idx = bisect_right(end_times, job.start) - 1
        predecessor.append(pred_idx)
    return predecessor


def _validate_jobs(jobs: list[Job]) -> None:
    for idx, job in enumerate(jobs):
        if job.end <= job.start:
            raise ValueError(f"job[{idx}] has non-positive duration: {job}")
        if job.weight < 0:
            raise ValueError(f"job[{idx}] has negative weight: {job}")
