"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single joke about AI agents -- one line, no more than 280
characters -- to the entry file. The joke targets the agent that explains
at length a task it already finished: three seconds of work, nine minutes
of explanation, in case the user wanted to do it themselves next time.

Standard library only; runs in a stock python3.13 image with no network.
The output path honours MAKEFUN_OUTPUT_DIR and defaults to /output.
"""

import os

JOKE = (
    "My agent finished the task in three seconds, then spent nine minutes "
    "explaining how it did it, in case I wanted to do it myself next time."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    main()
