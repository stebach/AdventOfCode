"""
Run all solve_YYYY_DD.py scripts one by one and measure how long each takes.

Usage:
    python3 timeall.py                  # all years
    python3 timeall.py 2024 2025        # only these years
    python3 timeall.py 2024/05          # a single day
    python3 timeall.py --timeout 60     # kill scripts running longer than 60s
    python3 timeall.py --slowest 20     # show the 20 slowest in the summary
    python3 timeall.py --runs 3         # run each script 3 times instead of 12

Each script is run 12 times (--runs); the fastest and slowest run are dropped and the
remaining times are averaged. If a run fails or times out, the script is not repeated.

Results are written to RUNTIMES.md. When only a subset is run, only those days are
updated there; all other days keep their previous times and the totals are recalculated.

The first successful time of each day is kept as its "original" time and is never
overwritten; later runs only update the current time and the diff to the original. To start
over with new originals, delete RUNTIMES.md and run everything again.
Failed days have no diff and are left out of the time totals.

The goal is at most 0.1 seconds per day (SLOW_LIMIT); slower days get the status "slow".
"""

import argparse
import os
import re
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.abspath(__file__))
SCRIPT_RE = re.compile(r'^solve_(\d{4})_(\d{2})\.py$')
RUNTIMES_FILE = os.path.join(ROOT, "RUNTIMES.md")
SLOW_LIMIT = 0.1  # seconds; every day should be at or below this
YEAR_HEADER_RE = re.compile(r'^## (\d{4})\s*$')
DAY_ROW_RE = re.compile(r'^\|\s*\d{2}\s*\|')


def find_scripts(filters):
    """Return sorted (year, day, path) tuples, optionally limited by YYYY or YYYY/DD filters."""
    scripts = []
    years_dir = os.path.join(ROOT, "years")
    for dirpath, _, files in os.walk(years_dir):
        for file in files:
            match = SCRIPT_RE.match(file)
            if match:
                scripts.append((match.group(1), match.group(2), os.path.join(dirpath, file)))
    scripts.sort()
    if filters:
        scripts = [s for s in scripts
                   if s[0] in filters or f"{s[0]}/{s[1]}" in filters]
    return scripts


def run_one(path, timeout):
    """Run a script, return (seconds, status, output)."""
    start = time.perf_counter()
    try:
        result = subprocess.run([sys.executable, path], cwd=os.path.dirname(path),
                                capture_output=True, text=True, timeout=timeout, check=False)
    except subprocess.TimeoutExpired:
        return time.perf_counter() - start, "TIMEOUT", ""
    elapsed = time.perf_counter() - start
    if result.returncode != 0:
        return elapsed, "ERROR", result.stderr
    return elapsed, "ok", result.stdout


def time_script(path, timeout, runs):
    """Run a script `runs` times, return (trimmed mean seconds, status, output of last run)."""
    times = []
    for _ in range(runs):
        elapsed, status, output = run_one(path, timeout)
        times.append(elapsed)
        if status != "ok":
            return elapsed, status, output
        print(".", end="", flush=True)
    if len(times) > 2:
        times = sorted(times)[1:-1]
    return sum(times) / len(times), "ok", output


def fmt(seconds):
    """Human readable duration."""
    if seconds < 1:
        return f"{seconds * 1000:7.0f} ms"
    if seconds < 60:
        return f"{seconds:7.2f} s "
    return f"{int(seconds // 60):4d}m{seconds % 60:02.0f} s"


def fmt_diff(original, current):
    """Human readable signed difference with percentage, e.g. '-1.50 s (-25.0%)'."""
    diff = current - original
    return f"{'-' if diff < 0 else '+'}{fmt(abs(diff)).strip()} ({fmt_percent(original, current)})"


def fmt_percent(original, current):
    """Signed change relative to the original time."""
    return f"{(current - original) / original * 100:+.1f}%" if original else "-"


def is_slow(entry):
    """True if a successful day is over SLOW_LIMIT (at the precision stored in RUNTIMES.md)."""
    return entry[2] == "ok" and round(entry[1], 3) > SLOW_LIMIT


def sum_times(entries):
    """Return (original, current) totals of all successful entries."""
    entries = [e for e in entries if e[2] == "ok"]
    return sum(e[0] for e in entries), sum(e[1] for e in entries)


def updated_entry(previous, elapsed, status):
    """Build the new (original, current, status) entry, keeping an existing original time."""
    original = previous[0] if previous else None
    if original is None and status == "ok":
        original = elapsed
    return original, elapsed, status


def load_runtimes():
    """
    Read RUNTIMES.md into {(year, day): (original, current, status)}.
    The original is None for days that never ran successfully.
    """
    runtimes = {}
    if not os.path.exists(RUNTIMES_FILE):
        return runtimes
    year = None
    with open(RUNTIMES_FILE, "r", encoding="utf-8") as f:
        for line in f:
            header = YEAR_HEADER_RE.match(line)
            if header:
                year = header.group(1)
            elif year and DAY_ROW_RE.match(line):
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                if len(cells) == 3:
                    # old format without original times: the recorded time becomes the original
                    day, current, status = cells
                    original = current if status == "ok" else "-"
                else:
                    day, original, current, _, _, status = cells
                if status == "slow":
                    status = "ok"  # "slow" is derived from the time when writing
                runtimes[(year, day)] = (None if original == "-" else float(original),
                                         float(current), status)
    return runtimes


def write_runtimes(runtimes):
    """Write all runtimes to RUNTIMES.md: totals first, then one table per year."""
    years = sorted({year for year, _ in runtimes}, reverse=True)
    lines = ["# Runtimes", "",
             "Generated by `timeall.py`. Times are wall clock seconds per script, "
             "including Python startup: each script is run several times (default 12), the fastest and slowest "
             "run are dropped and the rest averaged.", "",
             "Original is the first recorded time of a day, current the latest one. "
             "Failed days are not included in the time totals.", "",
             f"Goal: at most {SLOW_LIMIT} s per day. Slower days are marked as `slow`.", "",
             "## Totals", "",
             "| Year | Days | Slow | Failed | Original (s) | Current (s) | Diff (s) | Diff % "
             "| Original | Current | Diff |",
             "|------|-----:|-----:|-------:|-------------:|------------:|---------:|-------:"
             "|---------:|--------:|-----:|"]

    def total_cells(name, entries):
        original, current = sum_times(entries)
        diff = current - original
        failed = sum(1 for e in entries if e[2] != "ok")
        return [name, str(len(entries)), str(sum(map(is_slow, entries))), str(failed),
                f"{original:.3f}", f"{current:.3f}", f"{diff:+.3f}", fmt_percent(original, current),
                fmt(original).strip(), fmt(current).strip(),
                ("-" if diff < 0 else "+") + fmt(abs(diff)).strip()]

    for year in years:
        cells = total_cells(year, [e for (y, _), e in runtimes.items() if y == year])
        lines.append(f"| {' | '.join(cells)} |")
    cells = total_cells("all", list(runtimes.values()))
    lines.append(f"| {' | '.join(f'**{c}**' for c in cells)} |")

    for year in years:
        lines += ["", f"## {year}", "",
                  "| Day | Original (s) | Current (s) | Diff (s) | Diff % | Status |",
                  "|-----|-------------:|------------:|---------:|-------:|--------|"]
        for (y, day), entry in sorted(runtimes.items()):
            if y == year:
                original, current, status = entry
                original_cell = "-" if original is None else f"{original:.3f}"
                diff = percent = "-"
                if status == "ok":
                    diff = f"{current - original:+.3f}"
                    percent = fmt_percent(original, current)
                status_cell = "slow" if is_slow(entry) else status
                lines.append(f"| {day} | {original_cell} | {current:.3f} | {diff} | {percent} "
                             f"| {status_cell} |")

    with open(RUNTIMES_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def main():
    parser = argparse.ArgumentParser(description="Time all Advent of Code solutions.")
    parser.add_argument("filters", nargs="*", help="years (YYYY) or single days (YYYY/DD)")
    parser.add_argument("--timeout", type=float, default=None, help="timeout per script in seconds")
    parser.add_argument("--runs", type=int, default=12,
                        help="runs per script; fastest and slowest are dropped (default 12)")
    parser.add_argument("--slowest", type=int, default=10, help="how many slowest scripts to list")
    args = parser.parse_args()

    scripts = find_scripts(set(args.filters))
    if not scripts:
        print("No scripts found.")
        return

    runtimes = load_runtimes()
    if not args.filters:
        # full run: forget days whose script no longer exists
        existing = {(year, day) for year, day, _ in scripts}
        runtimes = {key: entry for key, entry in runtimes.items() if key in existing}

    results = []
    for year, day, path in scripts:
        print(f"{year}/{day} ", end="", flush=True)
        elapsed, status, output = time_script(path, args.timeout, max(1, args.runs))
        results.append((year, day, elapsed, status))
        entry = updated_entry(runtimes.get((year, day)), elapsed, status)
        runtimes[(year, day)] = entry
        if status == "ok":
            print(f" {fmt(entry[0])} -> {fmt(elapsed)}  {fmt_diff(entry[0], elapsed)}"
                  f"{'  <-- slow' if is_slow(entry) else ''}")
        else:
            print(f" {fmt(elapsed)}  <-- {status}")
        if status == "ERROR" and output.strip():
            print("    " + output.strip().splitlines()[-1])

    write_runtimes(runtimes)
    print(f"\nUpdated {os.path.basename(RUNTIMES_FILE)}")

    print("\n=== Per year (this run): original -> current ===")
    entries = [(year, runtimes[(year, day)]) for year, day, _, _ in results]
    for year in sorted({year for year, _ in entries}):
        original, current = sum_times(e for y, e in entries if y == year)
        print(f"{year}: {fmt(original)} -> {fmt(current)}  {fmt_diff(original, current)}")
    original, current = sum_times(e for _, e in entries)
    print(f"total: {fmt(original)} -> {fmt(current)}  {fmt_diff(original, current)}"
          f"  ({len(results)} scripts)")

    print(f"\n=== {args.slowest} slowest ===")
    for year, day, elapsed, _ in sorted(results, key=lambda r: -r[2])[:args.slowest]:
        print(f"{year}/{day}: {fmt(elapsed)}")

    problems = [r for r in results if r[3] != "ok"]
    if problems:
        print("\n=== Problems ===")
        for year, day, _, status in problems:
            print(f"{year}/{day}: {status}")


if __name__ == "__main__":
    main()
