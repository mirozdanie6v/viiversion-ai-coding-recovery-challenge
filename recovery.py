#!/usr/bin/env python3
"""Original minimal educational recovery demo. No accounts, network, or paid tools."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent / "challenge-workspace"
MARKER = "feature: demo complete"
STATE = "checkpoint.json"
PROJECT = "project.txt"


def git(*args):
    p = subprocess.run(
        ["git", "-C", str(ROOT), *args], capture_output=True, text=True,
        encoding="utf-8", check=True, timeout=20,
    )
    return p.stdout.strip()


def commit(message):
    git("-c", "user.name=Recovery Demo", "-c", "user.email=demo@example.invalid",
        "commit", "-m", message)
    return git("rev-parse", "HEAD")


def digest(data: bytes):
    return hashlib.sha256(data).hexdigest()


def start():
    if ROOT.exists():
        raise RuntimeError(f"Workspace already exists: {ROOT.name}. Use resume; no files were overwritten.")
    ROOT.mkdir()
    git("init", "-b", "demo")
    git("config", "core.autocrlf", "false")
    (ROOT / PROJECT).write_bytes(b"Tiny sample project\n")
    git("add", PROJECT)
    commit("Demo: initial project")
    # Complete a single harmless task, then checkpoint the real result.
    with (ROOT / PROJECT).open("ab") as f:
        f.write((MARKER + "\n").encode("utf-8"))
    git("add", PROJECT)
    evidence_sha = commit("DEMO-01: implement sample feature")
    state = {
        "completed": {"id": "DEMO-01", "status": "done",
                      "commit": evidence_sha, "path": PROJECT,
                      "content_sha256": digest((ROOT / PROJECT).read_bytes())},
        "next": {"id": "DEMO-02", "status": "pending",
                 "instruction": "Review the sample feature; do not redo DEMO-01."}
    }
    (ROOT / STATE).write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
    git("add", STATE)
    checkpoint_sha = commit("Demo: record verified completion and next task")
    print("DEMO-01: DONE")
    print("Actual evidence commit:", evidence_sha)
    print("Checkpoint commit:", checkpoint_sha)
    print("Close this session. Later, run: python recovery.py resume")


def validate():
    if not ROOT.is_dir() or not (ROOT / STATE).is_file():
        raise RuntimeError("No demo workspace or checkpoint. Run start first.")
    state = json.loads((ROOT / STATE).read_text(encoding="utf-8"))
    done, nxt = state["completed"], state["next"]
    if (done["id"], done["status"], done["path"], nxt["id"], nxt["status"]) != (
        "DEMO-01", "done", PROJECT, "DEMO-02", "pending"
    ):
        raise RuntimeError("Checkpoint contract changed; stop and inspect.")
    sha = done["commit"]
    if len(sha) not in {40, 64} or any(c not in "0123456789abcdef" for c in sha):
        raise RuntimeError("Invalid evidence SHA.")
    git("merge-base", "--is-ancestor", sha, "HEAD")
    file_at_commit = subprocess.run(
        ["git", "-C", str(ROOT), "show", f"{sha}:{PROJECT}"],
        capture_output=True, check=True, timeout=20,
    ).stdout
    current = (ROOT / PROJECT).read_bytes()
    if digest(file_at_commit) != done["content_sha256"] or digest(current) != done["content_sha256"]:
        raise RuntimeError("Evidence does not match current content. Do not retry blindly.")
    if current.decode("utf-8").splitlines().count(MARKER) != 1:
        raise RuntimeError("Marker missing or repeated; stop and inspect.")
    if git("status", "--porcelain"):
        raise RuntimeError("Uncommitted changes: inspect before resuming.")
    return state


def resume(repeat=False):
    state = validate()
    print("Verified completed task:", state["completed"]["id"], "| done")
    print("Evidence:", state["completed"]["commit"])
    print("Next:", state["next"]["id"], "| pending")
    print("Next instruction:", state["next"]["instruction"])
    if repeat:
        print("NO-OP: DEMO-01 was already verified. No new commit or duplicate change.")
    else:
        print("Recovery PASS: continue from the checkpoint, not the old chat.")
    print("Current HEAD:", git("rev-parse", "HEAD"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("start", "resume", "repeat"))
    args = parser.parse_args()
    try:
        if args.command == "start":
            start()
        else:
            resume(args.command == "repeat")
    except (RuntimeError, subprocess.CalledProcessError, OSError, KeyError, ValueError) as e:
        print(f"STOP: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
