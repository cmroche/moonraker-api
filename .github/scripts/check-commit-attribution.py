"""Reject known AI attribution in the commits selected by a Git revision range."""

import re
import subprocess
import sys


# shortcut: known attribution formats only; add signatures when tools change theirs.
CLAUDE = r"claude(?:[- ](?:code|(?:haiku|opus|sonnet)(?:[- ]\d[\d.-]*)?))?"
AGENT = (
    rf"{CLAUDE}|(?:github )?copilot(?:-swe-agent)?|(?:openai )?codex|chatgpt|"
    r"cursor(?: agent)?|gemini(?: code assist| cli)?|aider|devin|opencode|"
    r"qoder|windsurf|grok build"
)
AGENT_NAME = re.compile(rf"(?:{AGENT})(?:\[bot\]| \([^)]*\))?", re.IGNORECASE)
AGENT_EMAIL = re.compile(
    r"(?:noreply@(?:anthropic|openai)\.com|cursoragent@cursor\.com|copilot@github\.com|"
    r"(?:\d+[+-])?(?:copilot(?:-swe-agent)?|gemini-code-assist|google-labs-jules)"
    r"(?:\[bot\])?@users\.noreply\.github\.com)",
    re.IGNORECASE,
)
CREDIT_TRAILER = re.compile(r"(?:co-authored|authored|signed-off|assisted)-by\s*:\s*(.*)", re.IGNORECASE)
CREDIT_LINE = re.compile(
    rf"(?:🤖\ufe0f?\s*)?(?:generated|made|written|created|assisted) (?:with|by)\s*:?\s*"
    rf"(?:\[(?:{AGENT}|AI|Jules)\]\(https?://[^)]+\)|(?:{AGENT}|AI|Jules))[.!]?"
    r"|(?:claude-session|ai-(?:assisted|generated)-by)\s*:\s*\S.*",
    re.IGNORECASE,
)


def is_agent(identity: str) -> bool:
    name, _, email = identity.partition("<")
    name = name.strip()
    if AGENT_EMAIL.fullmatch(email.rstrip("> ")) or name.lower().endswith(" (aider)"):
        return True
    # A human named Claude can use a regular email address.
    return bool(AGENT_NAME.fullmatch(name)) and not (name.lower() == "claude" and email)


def has_credit(message: str) -> bool:
    for line in message.splitlines():
        line = line.strip()
        if CREDIT_LINE.fullmatch(line):
            return True
        trailer = CREDIT_TRAILER.fullmatch(line)
        if trailer and is_agent(trailer[1]):
            return True
    return False


def main(revision: str) -> int:
    history = subprocess.check_output(
        ["git", "log", "--no-show-signature", "-z", "--format=%H%x00%an <%ae>%x00%cn <%ce>%x00%B",
         "--end-of-options", revision, "--"],
        encoding="utf-8",
        errors="replace",
    )
    fields = iter(history.split("\0")[:-1])
    failed = False
    for commit, author, committer, message in zip(fields, fields, fields, fields, strict=True):
        if is_agent(author) or is_agent(committer) or has_credit(message):
            print(f"Commit {commit} contains AI attribution.", file=sys.stderr)
            failed = True
    return int(failed)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
