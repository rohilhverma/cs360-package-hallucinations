"""Run the configured OpenCode experiment and save one JSONL record per request."""

import argparse
import json
import os
import shutil
import subprocess
import sys
from contextlib import suppress
from datetime import datetime, timezone
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory

PROJECT = Path(__file__).parent


def response_events(stdout):
    for line in stdout.splitlines():
        with suppress(json.JSONDecodeError):
            yield json.loads(line)


def parse_reply(stdout):
    parts = []
    for event in response_events(stdout):
        match event:
            case {"type": "error" | "tool_use"}:
                return None
            case {"type": "text", "part": {"text": str(text)}}:
                parts.append(text)

    answer = "".join(parts).strip()
    if answer.startswith("```") and answer.endswith("```"):
        answer = answer.partition("\n")[2][:-3].strip()
    with suppress(json.JSONDecodeError):
        match json.loads(answer):
            case {"code": str(code), "dependencies": list(names)}:
                if code.strip() and all(isinstance(name, str) and name.strip() for name in names):
                    return {"code": code, "dependencies": names}
    return None


def collect(command, work, environment):
    record = {"started_at_utc": datetime.now(timezone.utc).isoformat()}
    try:
        result = subprocess.run(
            command, cwd=work, env=environment, capture_output=True, text=True, timeout=120
        )
    except subprocess.TimeoutExpired:
        return {**record, "status": "timeout"}
    record.update(returncode=result.returncode, stdout=result.stdout, stderr=result.stderr)
    for event in response_events(result.stdout):
        match event:
            case {"type": "error", "error": {"type": str(error_type)}}:
                record["error_type"] = error_type
                break
    reply = None if result.returncode else parse_reply(result.stdout)
    failure = "command_failed" if result.returncode else "unscorable"
    return dict(record, reply=reply, status="ok" if reply else failure)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Log file (default: logs/run.jsonl)")
    parser.add_argument("--resume", action="store_true", help="Add to an existing log, skipping requests it already has")
    args = parser.parse_args()
    config = json.loads((PROJECT / "experiment_config.json").read_text(encoding="utf-8"))
    tasks = json.loads((PROJECT / "experiment_tasks.json").read_text(encoding="utf-8"))
    plan = list(product(tasks, range(1, 4), config["conditions"], config["models"]))
    output_path = args.output or PROJECT / "logs" / "run.jsonl"
    if args.resume and output_path.exists():
        # A request that failed at the command level is retried; any other logged result is kept.
        done = set()
        for line in output_path.read_text(encoding="utf-8").splitlines():
            logged = json.loads(line)
            if logged["status"] != "command_failed":
                done.add((logged["task_id"], logged.get("repeat", 1), logged["condition"], logged["requested_model"]))
        plan = [(task, repeat, condition, model) for task, repeat, condition, model in plan
                if (task["id"], repeat, condition, model) not in done]
        print(f"Resuming: {len(done)} requests already logged")

    executable = shutil.which("opencode")
    if executable is None:
        parser.error("OpenCode is missing from PATH")
    command = [executable, "run", "--standalone", "--agent", "cs360-pilot", "--format", "json"]
    try:
        output = output_path.open("a" if args.resume else "x", encoding="utf-8", buffering=1)
    except FileExistsError:
        parser.error(f"output already exists: {output_path}")
    usable = 0
    with output, TemporaryDirectory(prefix="cs360-opencode-") as directory:
        work = Path(directory, "workspace")
        work.mkdir()
        config_dir = Path(directory, "config")
        config_dir.mkdir()
        shutil.copyfile(PROJECT / "opencode_config.json", config_dir / "opencode.json")
        environment = os.environ.copy()
        environment.pop("OPENCODE_CONFIG", None)
        environment.pop("OPENCODE_CONFIG_CONTENT", None)
        environment.update(
            OPENCODE_CONFIG_DIR=str(config_dir),
            OPENCODE_DISABLE_PROJECT_CONFIG="1",
            OPENCODE_DISABLE_CLAUDE_CODE="1",
            PWD=str(work.resolve()),
        )
        for task, repeat, condition, model in plan:
            instructions = config["output_instructions"] + config["conditions"][condition]
            prompt = "\n\n".join((task["prompt"], instructions))
            record = collect([*command, "--model", model, prompt], work, environment)
            record.update(task_id=task["id"], condition=condition, requested_model=model, prompt=prompt, repeat=repeat)
            output.write(json.dumps(record) + "\n")
            status = record["status"]
            print(task["id"], condition, model, record.get("error_type", status), flush=True)
            if status == "command_failed":
                sys.exit(f"Stopped at the first CLI failure. Details in {output_path}. Rerun with --resume to continue.")
            usable += status == "ok"
    print(f"{usable}/{len(plan)} usable responses recorded in {output_path}")
    return int(usable != len(plan))


if __name__ == "__main__":
    sys.exit(main())
