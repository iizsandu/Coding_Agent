# AI Coding Agent

A command-line agent that can read, write, and run code on its own. You give it a plain-English task, and it figures out which actions to take, runs them, and keeps going until the task is done.

This was built as a learning project to understand how tools like Claude Code or Cursor's agent mode actually work under the hood — not by using a framework, but by wiring up the pieces directly: an LLM, a set of functions it's allowed to call, and a loop that lets it act on its own results.

## What it can do

The agent has four abilities, all scoped to a single working directory so it can't touch anything outside it:

- **List files** in a directory
- **Read a file's** contents
- **Write or overwrite a file**
- **Run a Python file** and see its output

Given a prompt like "run the tests" or "what's in the pkg folder", the agent decides which of these to use, calls it, looks at the result, and either takes another action or gives you a final answer — up to 20 steps per task.

## How it works

1. Your prompt goes to an LLM along with a description of the four available actions.
2. The model responds either with a normal answer, or a request to call one of the actions (e.g. "read main.py").
3. The agent runs that action for real and feeds the result back to the model.
4. The model sees the result and decides what to do next — call another action, or answer you directly.

This repeats in a loop until the model is done, or 20 steps pass (a safety limit so it can't run forever).

A small calculator app is included in `calculator/` purely as a sandbox for the agent to practice on — reading its code, running its tests, tweaking its files.

## Setup

Requires Python 3.12+ and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/<your-username>/Coding_Agent.git
cd Coding_Agent
uv sync
```

Copy the example env file and add your [OpenRouter](https://openrouter.ai/) API key:

```bash
cp .env.example .env
```

```
OPENROUTER_API_KEY=your_key_here
```

## Usage

```bash
uv run main.py "what files are in the calculator directory?"
uv run main.py "read main.py and tell me what it does"
uv run main.py "run the calculator's tests"
```

Add `--verbose` to see each action the agent takes and its result:

```bash
uv run main.py "run main.py with the expression 3 + 5" --verbose
```

## Project structure

```
main.py            entry point: sends your prompt to the model and runs the agent loop
call_function.py   routes the model's requests to the right function
config.py          shared constants
prompts.py         the agent's system prompt
functions/         the four actions the agent can take
calculator/        sandbox app the agent operates on
test_*.py          direct tests for each action, run without the model
```

Each action has its own test script you can run without touching the API:

```bash
uv run test_get_files_info.py
uv run test_get_file_content.py
uv run test_write_file.py
uv run test_run_python_file.py
```

## Why I built this

This is part of the [boot.dev](https://boot.dev) "Build an AI Agent" course. The goal was to understand agent tooling from first principles — how a model goes from "I want to read this file" to actually reading it, and how you keep that safe by controlling exactly what it's allowed to do and where.

## License

MIT — see [LICENSE](LICENSE).
