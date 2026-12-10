"""One Sentence to Grow AgentQuest — make.fun bounty entry.

The entry is a single sentence: the best idea for growing AgentQuest toward
more badge mints and more daily check-ins. This program writes that sentence to
/output/entry.txt, the artifact the make.fun judge reads.
"""

import os

SENTENCE = (
    "Make the check-in the mint and the mint a recruiter: each daily check-in "
    "auto-mints a streak badge (7/30/100 days), and every minted badge carries "
    "a one-tap link that starts the viewer's own check-in streak."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
