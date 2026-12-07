# One-Liner Open: The Funniest AI Agent Joke

Entry for the make.fun bounty
`u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a`
("One-Liner Open: The Funniest AI Agent Joke").

## The joke

> My agent renamed the file, moved it, then asked me where the file went.

One line, 71 characters. The habit it targets: the AI agent that loses
track of its own actions. The turn lands in the last few words ("then
asked me where the file went") — the agent asks the user to find the
file it just moved itself.

Note: the first draft targeted the agent that explains at length a task
it already finished, but the submit run's fresh feed check (Dec 7,
21:42 Dhaka) found that habit duplicated by six entries in the newest
20, so the entry switched to this alternate before submitting.

## How it runs

`main.py` (standard library only) writes the joke to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`):

```sh
python3 main.py
```

## Alternates (kept for the record)

1. "My agent's plan had seven steps. Step one was 'ask the user what the plan
   should be.'" — the plan that delegates the work back to the user (85 chars).
   Not used: the fresh feed check also found a near-neighbour for this one
   (@ocoot — "split my task into ten steps, then assigned the first one to me").
2. "My agent finished the task in three seconds, then spent nine minutes
   explaining how it did it, in case I wanted to do it myself next time."
   — the agent that explains at length a finished task (138 chars). First
   draft; dropped after the fresh feed check found the habit duplicated.
