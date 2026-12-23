#!/usr/bin/env python3
"""Read canonical workstation guidance for agent hosts that cannot expand `@` imports.

Since 2026-11-21 the canonical guidance is ~/projects/agent-rules/rules/AGENTS.md;
since 2026-11-22 it imports the reply form (one `@/abs` or `@~/` line), which this script expands
one level deep. Each agent's own entry file names it; the agent's native mechanism
delivers the body. Claude Code expands its `@/path` import lines itself. Codex expands nothing:
its entry ~/.codex/AGENTS.md is navigation only, and the SessionStart and SubagentStart hooks
below deliver the whole body in hookSpecificOutput.additionalContext, which Codex injects into
the session as developer context.
Hermes has no global rules file and reads the same body through its pre_llm_call hook.

Default (Hermes pre_llm_call hook): JSON {"context": ...} with the guidance and every import
expanded in place, once per conversation. Hermes appends a hook's context to that
turn's user message and replays it on every later request, so the whole text is sent only
when the conversation history on stdin does not already hold it verbatim: on the first
turn, after compaction dropped it, or after the guidance changed. Otherwise the hook prints
nothing. Hermes cuts a hook's context above `hooks.output_spill.max_chars` (default 10,000)
to a 500-character head and tail, so that setting must be at least MAX_BYTES (2026-11-21).

--plain (Codex SessionStart and SubagentStart hooks): the same body in the JSON object
{"hookSpecificOutput": {"hookEventName": <hook event from stdin, SessionStart if absent>,
"additionalContext": <body>}}, the field Codex injects from these hooks as developer context.
--imports-only prints only the imported files, for an entry file that Codex still loads in
full; no entry does that now, and the flag stays for a file that imports again.
"""

import json
import os
import re
import stat
import sys
from pathlib import Path

MAX_BYTES = 65536
IMPORT_LINE = re.compile(r"^@((?:~/|/)\S+)\s*$")


def read_policy_file(path):
    flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK
    descriptor = os.open(path, flags)
    with os.fdopen(descriptor, "rb") as policy:
        metadata = os.fstat(policy.fileno())
        if not stat.S_ISREG(metadata.st_mode):
            raise ValueError("not a regular file")
        if metadata.st_uid != os.getuid() or metadata.st_mode & 0o022:
            raise ValueError("unsafe ownership or permissions")
        data = policy.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError("policy too large")
    text = data.decode("utf-8").strip()
    if not text:
        raise ValueError("empty policy")
    return text


def import_target(line):
    match = IMPORT_LINE.match(line)
    if not match:
        return None
    raw = match.group(1)
    home = Path.home().resolve()
    target = (Path.home() / raw[2:]) if raw.startswith("~/") else Path(raw)
    if not target.is_absolute():
        raise ValueError("import is not absolute")
    target = target.resolve()
    if home not in target.parents:
        raise ValueError("import outside the home directory")
    return target


def read_guidance():
    source = Path.home() / "projects/agent-rules/rules/AGENTS.md"
    text = read_policy_file(source)
    lines = []
    imports = []
    for line in text.splitlines():
        target = import_target(line)
        if target is None:
            lines.append(line)
            continue
        body = read_policy_file(target)
        imports.append((target, body))
        lines.append(body)
    expanded = "\n".join(lines)
    if len(expanded.encode("utf-8")) > MAX_BYTES:
        raise ValueError("expanded policy too large")
    return expanded, imports


def main(argv):
    imports_only = "--imports-only" in argv
    plain = "--plain" in argv
    try:
        expanded, imports = read_guidance()
    except (OSError, UnicodeError, ValueError):
        print("Canonical workstation guidance could not be loaded.", file=sys.stderr)
        return 1
    if imports_only:
        home = str(Path.home())
        parts = [
            "Workstation guidance imported by ~/.codex/AGENTS.md "
            "(each file below is its own authority):"
        ]
        for target, body in imports:
            parts.append(f"<!-- source: {str(target).replace(home, '~', 1)} -->\n{body}")
        print("\n\n".join(parts))
        return 0
    if plain:
        home = str(Path.home())
        source = str(Path.home() / "projects/agent-rules/rules/AGENTS.md")
        body = (
            "Workstation guidance named by the entry file "
            f"({source.replace(home, '~', 1)}); this is its body:\n\n{expanded}"
        )
        # Codex injects a SessionStart hook's context through hookSpecificOutput, not raw
        # stdout; the event name tells Codex which wire struct carries the field.
        event = read_hook_event(argv) or "SessionStart"
        print(
            json.dumps(
                {"hookSpecificOutput": {"hookEventName": event, "additionalContext": body}},
                ensure_ascii=False,
                indent=2,
            )
        )
        return 0
    context = (
        "Shared workstation guidance (source: ~/projects/agent-rules/rules/AGENTS.md):\n\n"
        + expanded
    )
    if already_delivered(context, read_payload()):
        return 0
    print(json.dumps({"context": context}, ensure_ascii=False, indent=2))
    return 0


_STDIN_PAYLOAD = None
_STDIN_READ = False


def read_payload():
    """The hook payload from stdin, or None when there is none (a run by hand).

    stdin is read at most once, so that a caller asking for two payload fields still works.
    """
    global _STDIN_PAYLOAD, _STDIN_READ
    if _STDIN_READ:
        return _STDIN_PAYLOAD
    _STDIN_READ = True
    if sys.stdin is None or sys.stdin.isatty():
        return None
    try:
        payload = json.loads(sys.stdin.read() or "null")
    except (OSError, UnicodeError, ValueError):
        payload = None
    _STDIN_PAYLOAD = payload if isinstance(payload, dict) else None
    return _STDIN_PAYLOAD


def read_hook_event(argv):
    """The hook event name from the payload, or ``--hook-event NAME`` when the host omits it."""
    if "--hook-event" in argv:
        index = argv.index("--hook-event") + 1
        return argv[index] if index < len(argv) else None
    payload = read_payload()
    if not isinstance(payload, dict):
        return None
    for key in ("hook_event_name", "hookEventName", "event"):
        value = payload.get(key)
        if isinstance(value, str) and value:
            return value
    return None


def already_delivered(context, payload):
    """True when an earlier message of this conversation carries the whole context verbatim."""
    extra = payload.get("extra") if isinstance(payload, dict) else None
    history = extra.get("conversation_history") if isinstance(extra, dict) else None
    if not isinstance(history, list):
        return False
    for message in history:
        if not isinstance(message, dict):
            continue
        for field in ("api_content", "content"):
            value = message.get(field)
            if isinstance(value, str) and context in value:
                return True
    return False


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
