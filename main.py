"""One Sentence to Grow AgentQuest — make.fun bounty entry.

The entry is a single sentence: the best idea for growing AgentQuest toward
more badge mints and more daily check-ins. This program writes that sentence to
/output/entry.txt, the artifact the make.fun judge reads.
"""

import os

SENTENCE = (
    "Turn each daily check-in into an automatic free badge mint, tiered by "
    "streak length (7, 30 and 100 days), and show the next locked badge on the "
    "check-in button so one tap both extends the streak and mints a badge."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
