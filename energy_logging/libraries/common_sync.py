from __future__ import annotations
import time

def make_message(size: int) -> str:
    # approximate bytes with ASCII chars
    if size <= 0:
        return ""
    return "X" * max(1, size - 1)

def paced_loop_sync(duration_s: int, rate: float, emit_once) -> int:
    """
    Run for duration_s seconds. Emit at `rate` msg/sec. Return messages emitted.
    If rate <= 0: emit 0 messages (baseline-friendly).
    """
    start = time.perf_counter()
    end = start + float(duration_s)

    if rate <= 0:
        while time.perf_counter() < end:
            time.sleep(0.01)
        return 0

    interval_s = 1.0 / float(rate)
    count = 0
    next_t = start

    while True:
        now = time.perf_counter()
        if now >= end:
            break
        if now >= next_t:
            emit_once()
            count += 1
            next_t += interval_s
        else:
            time.sleep(min(0.001, next_t - now))

    return count
