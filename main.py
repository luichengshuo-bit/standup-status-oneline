"""
make.fun bounty entry: Standup Status: The AI Agent One-Liner
Writes the agent standup sentence to /output/entry.txt with a local fallback.
"""

import os

SENTENCE = (
    "Shipped 42 hallucinated tests that passed; "
    "working on parsing Slack vibes; "
    "blocked because my context window ate my personality."
)

def main() -> None:
    output_dir = "/output"
    file_name = "entry.txt"
    target_path = os.path.join(output_dir, file_name)

    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(target_path, "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    except (PermissionError, OSError):
        with open(file_name, "w", encoding="utf-8") as f:
            f.write(SENTENCE)

if __name__ == "__main__":
    main()
