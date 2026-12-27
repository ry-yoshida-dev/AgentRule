"""Claude Code hook that refuses to run heavy Python commands outside the shared CommandQueue."""

import json
import re
import shlex
import shutil
import sys
from pathlib import PurePath
from typing import ClassVar


class HeavyCommandDetector:
    """
    Finds commands that may take much memory: test runs, type checks and Python programs.

    It reads a shell command the way people write them, not every way the shell allows; what it cannot read, it lets
    through, as it prevents oversights and not evasion.
    """

    CHECKERS: ClassVar[frozenset[str]] = frozenset({"pytest", "mypy", "dmypy", "basedpyright", "pyright"})
    SHELL_KEYWORDS: ClassVar[frozenset[str]] = frozenset(
        {"if", "then", "elif", "else", "while", "until", "do", "!", "{"}
    )
    WRAPPERS: ClassVar[frozenset[str]] = frozenset({"time", "env", "nohup", "nice", "caffeinate", "timeout", "exec"})
    UV_VALUE_OPTIONS: ClassVar[frozenset[str]] = frozenset(
        {
            "--directory",
            "--env-file",
            "--extra",
            "--group",
            "--index",
            "--index-url",
            "--no-group",
            "--only-group",
            "--package",
            "--project",
            "--python",
            "--with",
            "--with-editable",
            "--with-requirements",
            "-p",
        }
    )
    HEREDOC: ClassVar[re.Pattern[str]] = re.compile(
        r"<<-?\s*(['\"]?)(\w+)\1([^\n]*)\n(.*?)^\s*\2\s*$", re.DOTALL | re.MULTILINE
    )
    IMPORT: ClassVar[re.Pattern[str]] = re.compile(r"(?:^|;)\s*(?:from|import)\s+(\w+)", re.MULTILINE)
    PYTHON: ClassVar[re.Pattern[str]] = re.compile(r"python(?:\d(?:\.\d+)?)?")

    def find(self, command: str) -> str | None:
        """
        Find the first heavy command that does not go through the queue.

        Parameters
        ----------
        command : str
            Shell command.

        Returns
        -------
        str | None
            Name of the heavy program, or None if there is none.
        """
        heredoc_code: str = "\n".join(match[4] for match in self.HEREDOC.finditer(command))
        text: str = self.HEREDOC.sub(lambda match: f" {match[3]}\n", command).replace("\\\n", " ")
        for line in self._join_quoted_lines(text):
            for words in self._split_commands(line):
                program: str | None = self._find_in_words(words, heredoc_code)
                if program is not None:
                    return program
        return None

    @staticmethod
    def _join_quoted_lines(text: str) -> list[str]:
        lines: list[str] = []
        pending: str = ""
        for line in text.split("\n"):
            pending = f"{pending}\n{line}" if pending else line
            try:
                _ = shlex.split(pending, comments=True)
            except ValueError:
                # A quotation continues on the next line.
                continue
            lines.append(pending)
            pending = ""
        return lines

    @staticmethod
    def _split_commands(line: str) -> list[list[str]]:
        lexer: shlex.shlex = shlex.shlex(line, posix=True, punctuation_chars=True)
        lexer.whitespace_split = True
        commands: list[list[str]] = [[]]
        for word in lexer:
            if word and set(word) <= set(";|&()"):
                commands.append([])
            else:
                commands[-1].append(word)
        return commands

    def _find_in_words(self, words: list[str], heredoc_code: str) -> str | None:
        rest: list[str] = self._strip_wrappers(words)
        if not rest:
            return None
        program: str = PurePath(rest[0]).name
        if program in {"uv", "uvx"}:
            rest = self._strip_uv(program, rest[1:])
            if not rest:
                return None
            program = PurePath(rest[0]).name.split("@")[0]
        if program in self.CHECKERS:
            return None if {"--version", "--help", "-h"} & set(rest[1:]) else program
        if program.endswith(".py"):
            return program
        if self.PYTHON.fullmatch(program) and self._is_heavy_python(rest[1:], heredoc_code):
            return program
        return None

    def _strip_wrappers(self, words: list[str]) -> list[str]:
        rest: list[str] = words
        while rest:
            name: str = PurePath(rest[0]).name
            if name in self.SHELL_KEYWORDS or re.match(r"\w+=", rest[0]):
                rest = rest[1:]
            elif name in self.WRAPPERS:
                rest = rest[1:]
                while rest and (rest[0].startswith("-") or re.fullmatch(r"\d+(?:\.\d+)?[smhd]?", rest[0])):
                    rest = rest[1:]
            else:
                break
        return rest

    def _strip_uv(self, program: str, words: list[str]) -> list[str]:
        rest: list[str] = self._strip_options(words)
        if program == "uv":
            if not rest or rest[0] != "run":
                return []
            rest = self._strip_options(rest[1:])
        return rest

    def _strip_options(self, words: list[str]) -> list[str]:
        index: int = 0
        # "uv run -m module" is Python's own option.
        while index < len(words) and words[index].startswith("-") and words[index] != "-m":
            index += 2 if words[index] in self.UV_VALUE_OPTIONS else 1
        return ["python", *words[index:]] if index < len(words) and words[index] == "-m" else words[index:]

    def _is_heavy_python(self, arguments: list[str], heredoc_code: str) -> bool:
        index: int = 0
        while index < len(arguments):
            argument: str = arguments[index]
            following: str = arguments[index + 1] if index + 1 < len(arguments) else ""
            if argument == "-c":
                return self._is_heavy_code(following)
            if argument == "-m":
                module: str = following.split(".")[0]
                return module == "unittest" or module not in sys.stdlib_module_names | {"pip"}
            if argument in {"-W", "-X"}:
                index += 2
            elif argument.startswith("-") and argument != "-":
                index += 1
            else:
                break
        script: str = arguments[index] if index < len(arguments) else "-"
        # Without a script, Python reads the code from standard input, or only prints its version.
        return self._is_heavy_code(heredoc_code) if script in {"-", "<"} else True

    def _is_heavy_code(self, code: str) -> bool:
        # Code that needs nothing but the standard library mostly edits or inspects files.
        return any(name not in sys.stdlib_module_names for name in self.IMPORT.findall(code))


def main() -> None:
    """Read the tool call from standard input, and refuse it if it runs a heavy command outside the queue."""
    if shutil.which("command-queue") is None:
        return
    command: str = json.load(sys.stdin).get("tool_input", {}).get("command", "")
    program: str | None = HeavyCommandDetector().find(command)
    if program is None:
        return
    reason: str = (
        f"{program} must run through the shared queue of this machine, in the background (run_in_background): put "
        + "`command-queue run --` directly in front of it, after any `cd`, `VAR=value` or wrapper. Add "
        + "`--priority last` for heavy work such as full test suites, training and large data, and `--priority first` "
        + "for light trials that finish in 1 to 2 seconds or when instructed. Add `--memory 8G` or the like only when "
        + "running out of memory is expected. `command-queue list` shows the queue."
    )
    output: dict[str, dict[str, str]] = {
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": reason,
        }
    }
    print(json.dumps(output))


if __name__ == "__main__":
    main()
