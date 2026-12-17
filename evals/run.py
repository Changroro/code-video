"""Run eval tasks: a fresh agent gets only this skill and one task, then review.py measures what it made.

    uv run python evals/run.py <task-id>... [-- <extra claude arguments>]
    uv run python evals/run.py all -- --model sonnet --max-budget-usd 10

Tasks are in evals/tasks.json. Each runs `claude -p` in <skill>/_workspace/evals/<stamp>/<task-id>/ and must leave
out.mp4 there; up to EVAL_PARALLEL (6) tasks run at the same time. Prints one row per task (made, minutes, cost, turns, FAIL and
LOOK counts) and writes summary.md. Judge the look from review/overview.png, and for a task with a "reference" from
compare.jpg, which puts the original's frames above this video's. A task costs real tokens and takes several minutes.
"""
import concurrent.futures
import json
import os
import pathlib
import subprocess
import sys
import time

SKILL = pathlib.Path(__file__).resolve().parent.parent
TOOLS = ["Bash", "Read", "Write", "Edit", "Glob", "Grep", "WebSearch", "WebFetch", "Agent"]


def run_task(task, root, extra):
    work = root / task["id"]
    work.mkdir(parents=True)
    # a short request, as a user would type it: the style guide has to carry the look
    prompt = (f"Make a video about {task['topic']} in this style: {task['design']}. Format: {task['video']}.\n"
              f"Use the skill at {SKILL}/SKILL.md: read that file and follow it. Use no installed skill.\n"
              f"Nobody can answer questions in this run: ask nothing, treat your plan as approved, and finish.\n"
              f"Work only inside {work} and write the final video to {work}/out.mp4.")
    start = time.time()
    # safe mode: none of this machine's CLAUDE.md, plugins, hooks, or MCP servers reach the agent, only the skill it is pointed at
    p = subprocess.run(["claude", "-p", prompt, "--output-format", "json", "--safe-mode", "--strict-mcp-config",
                        "--add-dir", str(SKILL), "--disallowedTools", "Skill", "AskUserQuestion",
                        "--allowedTools", *TOOLS, *extra], cwd=work, capture_output=True, text=True)
    (work / "log.json").write_text(p.stdout or p.stderr)
    try:
        log = json.loads(p.stdout)
    except ValueError:
        log = {}
    row = {"id": task["id"], "made": (work / "out.mp4").exists(), "minutes": round((time.time() - start) / 60, 1),
           "cost_usd": log.get("total_cost_usd"), "turns": log.get("num_turns"), "fail": None, "look": None}
    if row["made"]:
        r = subprocess.run(["uv", "run", "-q", "--with", "numpy", "--with", "pillow", "python", str(SKILL / "scripts/review.py"),
                            "out.mp4", "review", str(task["seconds"])], cwd=work, capture_output=True, text=True)
        (work / "review.txt").write_text(r.stdout + r.stderr)
        row["fail"] = sum(line.startswith("FAIL") for line in r.stdout.splitlines())
        row["look"] = sum("LOOK" in line for line in r.stdout.splitlines())
        if task.get("reference"):   # the original's frames above this video's, to judge whether the look arrived
            subprocess.run(["uv", "run", "-q", "--with", "pillow", "python", str(SKILL / "scripts/reference_sheet.py"),
                            task["reference"], "out.mp4", "compare.jpg"], cwd=work, check=True)
    return row


def main(argv):
    extra = argv[argv.index("--") + 1:] if "--" in argv else []
    ids = argv[:argv.index("--")] if "--" in argv else argv
    tasks = json.loads((SKILL / "evals/tasks.json").read_text())
    picked = tasks if ids == ["all"] else [t for t in tasks if t["id"] in ids]
    if not picked or (ids != ["all"] and len(picked) != len(ids)):
        raise SystemExit(f"{__doc__}\ntasks: {', '.join(t['id'] for t in tasks)}")
    root = SKILL / "_workspace/evals" / time.strftime("%Y%m%d-%H%M%S")
    lines = ["| task | made | minutes | cost $ | turns | FAIL | LOOK |", "|---|---|---|---|---|---|---|"]
    with concurrent.futures.ThreadPoolExecutor(int(os.environ.get("EVAL_PARALLEL", 6))) as pool:
        rows = list(pool.map(lambda task: run_task(task, root, extra), picked))
    for row in rows:
        lines.append("| " + " | ".join("-" if v is None else str(v) for v in row.values()) + " |")
        print(lines[-1], flush=True)
    (root / "summary.md").write_text("\n".join(lines) + "\n")
    print(root / "summary.md")


if __name__ == "__main__":
    main(sys.argv[1:])
