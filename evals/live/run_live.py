"""Ask each question with and without the skill, with live web search, in clean Codex sessions.

    python evals/live/run_live.py <output folder> [--codex PATH] --model NAME [--effort medium]
        [--questions holdout.json] [--arms baseline=3 skill=3 skill-exa=2 short=3]

Uses the local Codex sign-in and its usage. Each run gets its own temporary home holding a copy of that sign-in and no
skills, rules or memories; the copy is deleted when the run ends. Only the answers, the questions, token counts and
timings are written out, because traces hold local paths. Arms are name=repeats: baseline has no skill, skill is the
packaged one, skill-exa is the same with Exa's public search server in place of the built-in search, and short is
short-candidate.md. This measures live pages, so results change as they do.
"""
import argparse, hashlib, json, pathlib, shutil, subprocess, tempfile, time
from concurrent.futures import ThreadPoolExecutor

HERE = pathlib.Path(__file__).resolve().parent
SKILL = HERE.parents[1] / "skills/advise-project-approach/SKILL.md"
SOURCES = {"skill": SKILL, "skill-exa": SKILL, "short": HERE / "short-candidate.md"}
OFF = ("shell_tool", "unified_exec", "plugins", "apps", "multi_agent", "skill_search")


def run(args, question, arm, repeat):
    with tempfile.TemporaryDirectory() as temp:
        home, work, answer = pathlib.Path(temp) / "home", pathlib.Path(temp) / "work", pathlib.Path(temp) / "answer.txt"
        home.mkdir(mode=0o700), work.mkdir()
        shutil.copy(pathlib.Path.home() / ".codex/auth.json", home / "auth.json")
        exa = arm == "skill-exa"
        (home / "config.toml").write_text('[mcp_servers.exa]\nurl = "https://mcp.exa.ai/mcp"\n' if exa else "")
        command = [args.codex, "exec", "--json", "--ephemeral", "--ignore-rules", "--skip-git-repo-check", "--sandbox", "read-only",
                   "--model", args.model, "-c", f'model_reasoning_effort="{args.effort}"', "-c", 'approval_policy="never"',
                   "-c", f'web_search="{"disabled" if exa else "live"}"', "--enable", "skip_host_skill_discovery"]
        for feature in OFF:
            command += ["--disable", feature]
        text = "Web search is available.\n\n"
        if arm != "baseline":
            text += "Use these active skill instructions:\n\n" + SOURCES[arm].read_text() + "\n\n"
        start = time.monotonic()
        try:
            done = subprocess.run(command + ["-C", str(work), "-o", str(answer), "-"], input=text + "User request:\n" + question["prompt"],
                                  text=True, capture_output=True, timeout=900, env={"PATH": "/usr/bin:/bin:/usr/local/bin:/opt/homebrew/bin", "HOME": str(temp), "CODEX_HOME": str(home)})
            code, trace, error = done.returncode, done.stdout, done.stderr[-400:]
        except subprocess.TimeoutExpired:
            code, trace, error = None, "", "timeout"
        events = [json.loads(line) for line in trace.splitlines() if line.startswith("{")]
        kinds = [e["item"].get("type") for e in events if e.get("type") == "item.completed"]
        usage = next((e["usage"] for e in reversed(events) if e.get("type") == "turn.completed"), {})
        name = f"{question['id']}--{arm}--{repeat}"
        body = answer.read_text() if answer.exists() else ""
        (args.out / "answers").mkdir(parents=True, exist_ok=True)
        (args.out / "answers" / f"{name}.md").write_text(body)
        result = {"run": name, "exit": code, "seconds": round(time.monotonic() - start), "words": len(body.split()),
                  "searches": kinds.count("web_search") + kinds.count("mcp_tool_call"), "tokens": usage}
        if code != 0 or not body:
            result["error"] = error
        print(json.dumps(result), flush=True)
        return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=pathlib.Path)
    parser.add_argument("--codex", default="codex")
    parser.add_argument("--model", required=True)
    parser.add_argument("--effort", default="medium")
    parser.add_argument("--questions", default="questions.json")
    parser.add_argument("--arms", nargs="+", default=["baseline=3", "skill=3"])
    parser.add_argument("--only")
    args = parser.parse_args()
    suite = json.loads((HERE / args.questions).read_text())
    arms = [(name, int(count)) for name, count in (arm.split("=") for arm in args.arms)]
    jobs = [(q, arm, n) for n in range(1, 99) for q in suite["questions"] for arm, count in arms
            if n <= count and args.only in (None, q["id"])]
    with ThreadPoolExecutor(6) as pool:
        results = list(pool.map(lambda job: run(args, *job), jobs))
    (args.out / "runs.json").write_text(json.dumps({"model": args.model, "effort": args.effort, "questions": args.questions,
                                                    "skills_sha256": {a: hashlib.sha256(SOURCES[a].read_bytes()).hexdigest() for a, _ in arms if a in SOURCES},
                                                    "questions_sha256": hashlib.sha256((HERE / args.questions).read_bytes()).hexdigest(), "runs": results}, indent=1))


if __name__ == "__main__":
    main()
