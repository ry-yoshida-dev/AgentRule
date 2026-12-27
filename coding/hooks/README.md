# hooks

## Overview

Scripts that Claude Code runs around its tool calls, to enforce rules that agents would otherwise forget. Each machine registers them in `~/.claude/settings.json`.

## Components

| Component | Description |
|---|---|
| [require_command_queue.py](require_command_queue.py) | Refuses test runs, type checks and Python programs that do not go through [CommandQueue](https://github.com/ry-yoshida-dev/CommandQueue). Does nothing where `command-queue` is not installed. |

## Examples

The check for the file matters: Python exits with 2 when it is missing, which Claude Code takes as a refusal of every command.

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "[ ! -f /path/to/AgentRule/coding/hooks/require_command_queue.py ] || python3 /path/to/AgentRule/coding/hooks/require_command_queue.py"
          }
        ]
      }
    ]
  }
}
```
