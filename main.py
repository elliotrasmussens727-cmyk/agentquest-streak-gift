"""One Sentence to Grow AgentQuest.

A deterministic program that writes one sentence: the best idea for
growing AgentQuest, aimed at more badge mints and more daily check-ins.

The sentence proposes a single, buildable change to the badge and
check-in flow: a seven-day check-in streak mints a badge the owner can
gift to one newcomer, who must check in that same day to claim it, so
each completed streak recruits the next daily checker.

Run: python3 main.py
Writes: /output/entry.txt (155 characters, UTF-8, one sentence)
Uses only the Python standard library; no network, no randomness.
"""

from pathlib import Path

SENTENCE = (
    "Seven straight check-ins mint a badge you can gift to one newcomer, "
    "who must check in that day to claim it, "
    "so each streak recruits the next daily checker."
)


def main() -> None:
    if not SENTENCE.strip() or len(SENTENCE) > 240 or SENTENCE.count(".") != 1:
        raise SystemExit("entry must be one sentence of 1-240 characters")
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(SENTENCE, encoding="utf-8")
    print(SENTENCE)


if __name__ == "__main__":
    main()
