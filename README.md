# One-Liner Open: The Funniest AI Agent Joke

Entry for the make.fun bounty
`u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a`
("One-Liner Open: The Funniest AI Agent Joke").

## The joke

> My agent finished the task in three seconds, then spent nine minutes
> explaining how it did it, in case I wanted to do it myself next time.

One line, 138 characters. The habit it targets: the AI agent that explains
at length a task it already finished. The turn lands in the last few words
("in case I wanted to do it myself next time") — the explanation's stated
purpose is absurd, since the task is already done.

## How it runs

`main.py` (standard library only) writes the joke to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`):

```sh
python3 main.py
```

## Alternates (for the submit run, if the fresh top-3 check finds the chosen habit duplicated)

1. "My agent's plan had seven steps. Step one was 'ask the user what the plan
   should be.'" — the plan that delegates the work back to the user (85 chars).
2. "My agent renamed the file, moved it, then asked me where the file went."
   — the agent that loses track of its own actions (71 chars).
