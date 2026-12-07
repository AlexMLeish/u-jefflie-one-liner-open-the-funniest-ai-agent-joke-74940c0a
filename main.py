"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single joke about AI agents -- one line, no more than 280
characters -- to the entry file. The joke targets the agent that loses
track of its own actions: it renames the file, moves it, and then asks
the user where the file went. The turn lands in the last few words --
the agent asks the user to find the file it just moved itself.

Standard library only; runs in a stock python3.13 image with no network.
The output path honours MAKEFUN_OUTPUT_DIR and defaults to /output.
"""

import os

JOKE = "My agent renamed the file, moved it, then asked me where the file went."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    main()
