#!/usr/bin/env python3
"""Read canonical workstation guidance for agent hosts that cannot expand `@` imports.

The canonical guidance is ~/projects/agent-rules/rules/AGENTS.md; it imports the reply form and
the repository layout, one `@~/` line each, and this script expands every import one level deep.
Each agent's own entry file names it; the agent's native mechanism delivers the body. Claude Code
expands its `@/path` import lines itself. Codex expands nothing: its entry ~/.codex/AGENTS.md is
navigation only, and the SessionStart and SubagentStart hooks below deliver the whole body in
hookSpecificOutput.additionalContext, which Codex injects into the session as developer context.
Hermes has no global rules file and reads the same body through its pre_llm_call hook.

Default (Hermes pre_llm_call hook): JSON {"context": ...} with the guidance and every import
expanded in place, once per conversation. Hermes appends a hook's context to that turn's user
message and replays it on every later request, so the whole text is sent only when the conversation
history on stdin does not already hold it verbatim: on the first turn, after compaction dropped it,
or after the guidance changed. Otherwise the hook prints nothing. Hermes cuts a hook's context above
`hooks.output_spill.max_chars` (default 10,000) to a 500-character head and tail, so that setting
must be at least MAX_BYTES.

--plain (Codex SessionStart and SubagentStart hooks): the same body in the JSON object
{"hookSpecificOutput": {"hookEventName": <hook event from stdin, SessionStart if absent>,
"additionalContext": <body>}}, the field Codex injects from these hooks as developer context.
"""

import json
import os
import re
import stat
import sys
from pathlib import Path

MAX_BYTES = 98304
SOURCE = Path("projects/agent-rules/rules/AGENTS.md")
IMPORT_LINE = re.compile(r"^@((?:~/|/)\S+)\s*$")
HOOK_EVENT_KEYS = ("hook_event_name", "hookEventName", "event")
MESSAGE_TEXT_KEYS = ("api_content", "content")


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


def import_target(line, home):
    match = IMPORT_LINE.match(line)
    if not match:
        return None
    home = Path(home).expanduser().resolve()
    raw = match.group(1)
    target = (home / raw[2:]) if raw.startswith("~/") else Path(raw)
    target = target.resolve()
    if not target.is_relative_to(home):
        raise ValueError("import outside the home directory")
    return target


def read_guidance(home=None):
    home = Path(home).expanduser() if home is not None else Path.home()
    text = read_policy_file(home / SOURCE)
    lines = []
    imports = []
    for line in text.splitlines():
        target = import_target(line, home)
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


def hook_event(payload):
    if not isinstance(payload, dict):
        return None
    for key in HOOK_EVENT_KEYS:
        value = payload.get(key)
        if isinstance(value, str) and value:
            return value
    return None


def conversation_history(payload):
    extra = payload.get("extra") if isinstance(payload, dict) else None
    history = extra.get("conversation_history") if isinstance(extra, dict) else None
    return history if isinstance(history, list) else []


def message_texts(message):
    if not isinstance(message, dict):
        return
    for key in MESSAGE_TEXT_KEYS:
        value = message.get(key)
        if isinstance(value, str):
            yield value


def already_delivered(context, payload):
    """True when an earlier message of this conversation carries the whole context verbatim."""
    for message in conversation_history(payload):
        for text in message_texts(message):
            if context in text:
                return True
    return False


def main(argv, home=None, payload=None):
    plain = "--plain" in argv
    home = Path(home).expanduser() if home is not None else Path.home()
    try:
        expanded, _ = read_guidance(home)
    except (
        OSError,
        RuntimeError,
        UnicodeError,
        ValueError,
    ):  # RuntimeError: a symlink loop before 3.13
        print("Canonical workstation guidance could not be loaded.", file=sys.stderr)
        return 1
    if payload is None:
        payload = read_payload()
    if plain:
        source = str(home / SOURCE)
        body = (
            "Workstation guidance named by the entry file "
            f"({source.replace(str(home), '~', 1)}); this is its body:\n\n{expanded}"
        )
        # Codex injects a SessionStart hook's context through hookSpecificOutput, not raw
        # stdout; the event name tells Codex which wire struct carries the field.
        event = hook_event(payload) or "SessionStart"
        print(
            json.dumps(
                {"hookSpecificOutput": {"hookEventName": event, "additionalContext": body}},
                ensure_ascii=False,
                indent=2,
            )
        )
        return 0
    context = f"Shared workstation guidance (source: ~/{SOURCE}):\n\n" + expanded
    if already_delivered(context, payload):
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


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
