#!/usr/bin/env python3
"""Check docs, requirement IDs, and links for drift.

By default it checks only what the current branch changes against --base (the
remote default branch when omitted; --since compares directly with one commit,
as a push does), so problems on lines and files a change does not touch never
block it, except links to files it deletes and tests citing IDs it removes. --all checks the whole repository and also
reports unfilled template markers and process terms in product files.

Requirement IDs are checked only for areas the specs define (`AUTH` in
`### AUTH-1`), so version strings and tracker keys such as `UTF-8` or `KID-12`
are never mistaken for citations.

Prints `path:line: problem` and exits 1 when any problem is found; warnings
never fail. Prints nothing when everything passes. Needs Python 3.8+ and git.
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

CONTEXT_LINES = 120
CONTEXT_LEARNINGS = 30
AGENTS_LINES = 150
MAX_BYTES = 1_000_000

CODE_EXTENSIONS = {
    ".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".mts", ".cts", ".vue", ".svelte", ".astro",
    ".py", ".rb", ".go", ".rs", ".java", ".kt", ".kts", ".scala", ".swift", ".dart", ".c", ".h",
    ".cc", ".cpp", ".hpp", ".cs", ".php", ".ex", ".exs", ".sql", ".sh", ".bash", ".zsh", ".lua",
    ".css", ".scss", ".yml", ".yaml", ".toml",
}
HASH_COMMENTS = {".py", ".rb", ".ex", ".exs", ".sh", ".bash", ".zsh", ".yml", ".yaml", ".toml"}
HTML_COMMENTS = {".vue", ".svelte", ".astro"}
SHELL = {".sh", ".bash", ".zsh"}
HEREDOC = re.compile(r"<<(-?)[ \t]*(?:'([^'\n]+)'|\"([^\"\n]+)\"|([^\s;&|<>()'\"]+))")
SKIP_PREFIXES = (".agents/", ".sdlc-kit-base/", "node_modules/", "vendor/")
SKIP_NAMES = {".sdlc-kit-manifest.json", ".sdlc-kit-version"}

ID_HEADING = re.compile(r"^#{1,6}\s+([A-Z][A-Z0-9]*-\d+)\b", re.M)
TEST_PATH = re.compile(
    r"(^|/)(tests?|__tests__|e2e|spec)/|\.(test|spec)\.[^/]+$|_test\.[^/]+$|(^|/)(test_[^/]*|tests)\.py$"
)
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
INLINE_CODE = re.compile(r"(`+)(?:(?!\1).)+?\1")
INLINE_LINK = re.compile(
    r"!?\[[^\]]*\]\(\s*(?:<([^>\n]+)>|((?:[^()\s]|\([^()\s]*\))+))"
    r"(?:\s+(?:\"[^\"]*\"|'[^']*'|\([^)]*\)))?\s*\)"
)
HTML_COMMENT = re.compile(r"<!--.*?-->")
EMPTY_TREE = "4b825dc642cb6eb9a060e54bf8d69288fbee4904"
REFERENCE_LINK = re.compile(r"^\s*\[(?!\^)[^\]]+\]:\s*(?:<([^>\n]+)>|(\S+))")
SCHEME = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")
CHECKBOX = re.compile(r"^\s*[-*+] \[( |x|X)\]", re.M)
LEARNING = re.compile(r"^- \*\*\d{4}-\d{2}-\d{2}:\*\*", re.M)
MARKER = re.compile(r"STATUS: TEMPLATE")
PLACEHOLDER = re.compile(r"(?<![$%/\w])\{[A-Za-z][^}]*\}")
CODE_PLACEHOLDER = re.compile(r"(?<![$%/\w])\{[a-z][a-z ]*\}")
QUOTED = re.compile(r"\"[^\"]*\"|\u201c[^\u201d]*\u201d")
PROCESS_TERM = re.compile(r"\bstage [0-6]\b|\bsolo developer\b", re.I)


class GitError(RuntimeError):
    pass


def git(*args: str, check: bool = True) -> str:
    result = subprocess.run(
        ["git", "-c", "core.quotePath=false", *args],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="replace",
    )
    if check and result.returncode:
        raise GitError(f"git {' '.join(args)}: {result.stderr.strip()}")
    return result.stdout if result.returncode == 0 else ""


def read(path: str) -> str | None:
    try:
        if os.path.getsize(path) > MAX_BYTES:
            return None
        with open(path, encoding="utf-8") as handle:
            return handle.read()
    except (OSError, UnicodeDecodeError):
        return None


def files() -> list[str]:
    listed = git("ls-files", "-z", "--cached", "--others", "--exclude-standard").split("\0")
    own = os.path.relpath(os.path.abspath(__file__), os.getcwd()).replace(os.sep, "/")
    return sorted({
        path for path in listed
        if path and path != own and os.path.isfile(path)
        and not path.startswith(SKIP_PREFIXES) and os.path.basename(path) not in SKIP_NAMES
    })


def is_test(path: str) -> bool:
    return bool(TEST_PATH.search(path))


def is_code(path: str) -> bool:
    return Path(path).suffix.lower() in CODE_EXTENSIONS and not path.startswith("docs/")


def is_spec(path: str) -> bool:
    parts = path.split("/")
    return (len(parts) == 3 and parts[:2] == ["docs", "specs"] and path.endswith(".md")
            and parts[2] not in ("README.md", "TEMPLATE.md"))


def is_proposal(path: str) -> bool:
    parts = path.split("/")
    return (len(parts) == 3 and parts[:2] == ["docs", "changes"] and path.endswith(".md")
            and parts[2] != "TEMPLATE.md")


def spec_ids(texts: list[str]) -> set[str]:
    return {match for text in texts for match in ID_HEADING.findall("\n".join(prose_lines(text)))}


def id_pattern(ids: set[str]) -> re.Pattern[str] | None:
    areas = sorted({identifier.rsplit("-", 1)[0] for identifier in ids})
    if not areas:
        return None
    return re.compile(r"(?<![A-Za-z0-9_-])((?:" + "|".join(areas) + r")-\d+)(?![A-Za-z0-9_])")


def comment_syntax(suffix: str) -> tuple[tuple[str, ...], tuple[tuple[str, str], ...], str, tuple[str, ...]]:
    """Line markers, block delimiters, quote characters, and multiline quotes for one language."""
    if suffix in HASH_COMMENTS:
        return ("#",), (), "'\"", ('"""', "'''") if suffix == ".py" else ()
    if suffix == ".lua":
        return ("--",), (("--[[", "]]"),), "'\"", ()
    if suffix == ".sql":
        return ("--",), (("/*", "*/"),), "'\"", ()
    if suffix in (".css",):
        return (), (("/*", "*/"),), "'\"", ()
    blocks = (("/*", "*/"), ("<!--", "-->")) if suffix in HTML_COMMENTS else (("/*", "*/"),)
    return ("//",), blocks, "'\"", ("`",)


def comment_lines(text: str, suffix: str) -> list[str]:
    """The comment text on each line of a source file, tracking strings and block comments.

    SQL dollar quotes stay code: they almost always hold a function body, whose comments count.
    """
    line_markers, blocks, quotes, multiline = comment_syntax(suffix)
    out = [""] * (text.count("\n") + 1)
    line, index, size = 0, 0, len(text)
    state: tuple[str, str] | None = None
    heredocs: list[tuple[str, bool]] = []
    while index < size:
        char = text[index]
        if char == "\n":
            if state and state[0] == "quote":
                state = None
            line, index = line + 1, index + 1
            while state is None and heredocs:
                # A here-document's body is literal text up to its terminator line.
                tag, strip_tabs = heredocs.pop(0)
                while index < size:
                    stop = text.find("\n", index)
                    stop = size if stop < 0 else stop
                    body = text[index:stop]
                    index = stop + 1
                    line += 1
                    if (body.lstrip("\t") if strip_tabs else body) == tag:
                        break
        elif state is None and suffix in SHELL and text.startswith("<<<", index):
            index += 3
        elif state is None and suffix in SHELL and HEREDOC.match(text, index):
            match = HEREDOC.match(text, index)
            tag = match.group(2) or match.group(3) or match.group(4).replace("\\", "")
            heredocs.append((tag, match.group(1) == "-"))
            index = match.end()
        elif state is None:
            block = next((pair for pair in blocks if text.startswith(pair[0], index)), None)
            marker = next((mark for mark in line_markers if text.startswith(mark, index)), None)
            opener = next((quote for quote in multiline if text.startswith(quote, index)), None)
            if block:
                state, index = ("block", block[1]), index + len(block[0])
            elif marker:
                stop = text.find("\n", index)
                stop = size if stop < 0 else stop
                out[line] += text[index:stop]
                index = stop
            elif opener:
                state, index = ("multiline", opener), index + len(opener)
            elif char in quotes:
                state, index = ("quote", char), index + 1
            else:
                index += 1
        elif state[0] == "block":
            if text.startswith(state[1], index):
                state, index = None, index + len(state[1])
            else:
                out[line] += char
                index += 1
        elif char == "\\":
            if text.startswith("\n", index + 1):
                line += 1
            index += 2
        elif text.startswith(state[1], index):
            state, index = None, index + len(state[1])
        else:
            index += 1
    return out


def prose_lines(text: str, keep_inline: bool = False) -> list[str]:
    """Markdown lines with fenced blocks blanked and, unless kept, inline code removed."""
    lines: list[str] = []
    fence: tuple[str, int] | None = None
    commented = False
    for line in text.split("\n"):
        match = FENCE.match(line)
        if fence is None and not commented:
            line = HTML_COMMENT.sub("", line)
            opened = INLINE_CODE.sub(lambda span: " " * len(span.group(0)), line).find("<!--")
            if opened >= 0:
                line, commented = line[:opened], True
        elif commented:
            if "-->" not in line:
                lines.append("")
                continue
            line, commented = HTML_COMMENT.sub("", line[line.index("-->") + 3:]), False
            match = None
        if fence is None and match:
            fence = (match.group(1)[0], len(match.group(1)))
            lines.append("")
        elif fence is not None:
            if (match and match.group(1)[0] == fence[0] and len(match.group(1)) >= fence[1]
                    and not match.group(2).strip()):
                fence = None
            lines.append("")
        else:
            lines.append(line if keep_inline else INLINE_CODE.sub("", line))
    return lines


def link_targets(line: str) -> list[str]:
    inline = [angled or bare for angled, bare in INLINE_LINK.findall(line)]
    return inline + [angled or bare for angled, bare in REFERENCE_LINK.findall(line)]


def resolve(source: str, target: str) -> str | None:
    """Repository path a relative link points at, or None for links not checked."""
    if not target or target.startswith(("#", "//")) or SCHEME.match(target) or "{" in target:
        return None
    target = unquote(target.split("#", 1)[0].split("?", 1)[0])
    if not target:
        return None
    if target.startswith("/"):
        return os.path.normpath(target.lstrip("/"))
    return os.path.normpath(os.path.join(os.path.dirname(source), target))


class Report:
    def __init__(self) -> None:
        self.problems: set[tuple[str, int, str]] = set()
        self.warnings: set[tuple[str, str]] = set()

    def problem(self, path: str, line: int, message: str) -> None:
        self.problems.add((path, line, message))

    def warn(self, path: str, message: str) -> None:
        self.warnings.add((path, message))

    def print(self) -> int:
        for path, line, message in sorted(self.problems):
            print(f"{path}:{line}: {message}" if line else f"{path}: {message}")
        for path, message in sorted(self.warnings):
            print(f"{path}: warning: {message}")
        if self.problems:
            count = len(self.problems)
            print(f"{count} problem{'s' if count != 1 else ''}")
        return 1 if self.problems else 0


def git_path(raw: str) -> str:
    """A path from a diff header, with git's C-style quoting decoded."""
    raw = raw[:-1] if raw.endswith("\t") else raw
    if not (len(raw) >= 2 and raw[0] == raw[-1] == '"'):
        return raw
    escapes = {"a": 7, "b": 8, "t": 9, "n": 10, "v": 11, "f": 12, "r": 13, '"': 34, "\\": 92}
    body, out, index = raw[1:-1], bytearray(), 0
    while index < len(body):
        char = body[index]
        following = body[index + 1:index + 4]
        if char == "\\" and following[:1] in escapes:
            out.append(escapes[following[:1]])
            index += 2
        elif char == "\\" and re.match(r"[0-7]{3}$", following):
            out.append(int(following, 8))
            index += 4
        else:
            out += char.encode("utf-8")
            index += 1
    return out.decode("utf-8", "replace")


def default_base() -> str:
    if os.environ.get("GITHUB_BASE_REF"):
        return "origin/" + os.environ["GITHUB_BASE_REF"]
    head = git("symbolic-ref", "-q", "--short", "refs/remotes/origin/HEAD", check=False).strip()
    configured = git("config", "init.defaultBranch", check=False).strip()
    candidates = [head] if head else []
    for name in ([configured] if configured else []) + ["main", "master"]:
        candidates += ["origin/" + name, name]
    for candidate in candidates:
        if git("rev-parse", "-q", "--verify", candidate + "^{commit}", check=False).strip():
            return candidate
    raise GitError("no default branch found; pass --base <branch>")


def changes(base: str, direct: bool) -> tuple[dict[str, set[int]], set[str], str, dict[str, str]]:
    """Added lines per file, touched files, the commit or tree compared against, and renames."""
    if not git("rev-parse", "-q", "--verify", "HEAD^{commit}", check=False).strip():
        merge_base = EMPTY_TREE
    elif direct:
        merge_base = git("rev-parse", "--verify", base + "^{commit}").strip()
    else:
        merge_base = git("merge-base", base, "HEAD").strip()
    added: dict[str, set[int]] = {}
    current, number, old_left, new_left = None, 0, 0, 0
    diff = git("-c", "diff.suppressBlankEmpty=false", "-c", "diff.interHunkContext=0", "diff",
               "--unified=0", "--no-color", "--no-ext-diff", "--no-prefix", "-M", merge_base)
    for line in diff.split("\n"):
        if old_left or new_left:
            if line.startswith("+"):
                if current is not None:
                    added.setdefault(current, set()).add(number)
                number, new_left = number + 1, new_left - 1
            elif line.startswith("-"):
                old_left -= 1
            elif line.startswith(" ") or line == "":
                number, old_left, new_left = number + 1, old_left - 1, new_left - 1
        elif line.startswith("+++ "):
            path = git_path(line[4:])
            current = None if path == "/dev/null" else path
        elif line.startswith("@@"):
            match = re.match(r"@@ -\d+(?:,(\d+))? \+(\d+)(?:,(\d+))? @@", line)
            if match:
                old_left = int(match.group(1) or 1)
                number = int(match.group(2))
                new_left = int(match.group(3) or 1)
    touched = set(added)
    renames: dict[str, str] = {}
    fields = git("diff", "--name-status", "-z", "-M", merge_base).split("\0")
    index = 0
    while index < len(fields) and fields[index]:
        status = fields[index][:1]
        paths = fields[index + 1:index + (3 if status in ("R", "C") else 2)]
        index += 1 + len(paths)
        if status in ("A", "M", "R", "C"):
            touched.add(paths[-1])
        if status == "R":
            renames[paths[-1]] = paths[0]
    for path in git("ls-files", "-z", "--others", "--exclude-standard").split("\0"):
        text = read(path) if path else None
        if text is not None:
            added[path] = set(range(1, text.count("\n") + 2))
            touched.add(path)
    return added, touched, merge_base, renames


def with_directories(paths: set[str]) -> set[str]:
    """The paths plus every directory that contains one of them."""
    result = set(paths)
    for path in paths:
        parent = os.path.dirname(path)
        while parent and parent not in result:
            result.add(parent)
            parent = os.path.dirname(parent)
    return result


def check(report: Report, base: str | None, direct: bool = False) -> None:
    every = files()
    present = with_directories(set(
        git("ls-files", "-z", "--cached", "--others", "--exclude-standard").split("\0")
    ) - {""})
    present = {path for path in present if os.path.exists(path)} | {"."}
    texts = {path: read(path) for path in every}
    texts = {path: text for path, text in texts.items() if text is not None}
    ids = spec_ids([text for path, text in texts.items() if is_spec(path)])
    pattern = id_pattern(ids)

    if base is None:
        added = {path: set(range(1, text.count("\n") + 2)) for path, text in texts.items()}
        touched, before, removed, renames = set(texts), set(), set(), {}
    else:
        added, touched, merge_base, renames = changes(base, direct)
        before = with_directories(set(git("ls-tree", "-r", "-z", "--name-only", merge_base).split("\0")) - {""})
        removed = spec_ids([
            git("show", f"{merge_base}:{path}", check=False) for path in before if is_spec(path)
        ]) - ids

    removed_pattern = re.compile(
        r"(?<![A-Za-z0-9_-])(" + "|".join(map(re.escape, sorted(removed))) + r")(?![A-Za-z0-9_])"
    ) if removed else None
    for path, text in texts.items():
        lines = text.split("\n")
        new = added.get(path, set())
        suffix = Path(path).suffix.lower()
        if pattern and is_code(path) and new and pattern.search(text):
            comments = comment_lines(text, suffix)
            for number in sorted(new):
                if number > len(lines):
                    continue
                for identifier in pattern.findall(comments[number - 1]):
                    report.problem(path, number, f"{identifier} in a comment; requirement IDs belong in test names")
                if is_test(path):
                    for identifier in pattern.findall(lines[number - 1]):
                        if identifier not in ids:
                            report.problem(path, number, f"cites {identifier}, which no spec defines")
        if removed_pattern and is_test(path) and removed_pattern.search(text):
            for number, line in enumerate(lines, 1):
                for identifier in sorted(set(removed_pattern.findall(line))):
                    report.problem(path, number, f"cites {identifier}, which this change removes from docs/specs")
        if suffix == ".md" and not path.endswith("TEMPLATE.md"):
            for number, line in enumerate(prose_lines(text), 1):
                for target in link_targets(line):
                    resolved = resolve(path, target)
                    if resolved is None or resolved in present:
                        continue
                    if number in new:
                        report.problem(path, number, f"broken link {target}")
                    elif path in renames and resolve(renames[path], target) in before:
                        report.problem(path, number, f"broken link {target}; it worked before the move")
                    elif resolved in before:
                        report.problem(path, number, f"links to {target}, which this change deletes")
        if is_proposal(path) and path in touched:
            boxes = CHECKBOX.findall("\n".join(prose_lines(text)))
            if boxes and " " not in boxes:
                report.problem(path, 0, "every checkbox is ticked; the change that completes it deletes it")
        if path == "docs/context.md" and path in touched:
            if len(lines) > CONTEXT_LINES:
                report.warn(path, f"{len(lines)} lines; keep it to about {CONTEXT_LINES}")
            learnings = len(LEARNING.findall(text))
            if learnings > CONTEXT_LEARNINGS:
                report.warn(path, f"{learnings} learnings; keep at most {CONTEXT_LEARNINGS}")
        if path == "AGENTS.md" and path in touched and len(lines) > AGENTS_LINES:
            report.warn(path, f"{len(lines)} lines; keep it under {AGENTS_LINES}")

    if base is None:
        check_templates(report, texts)


def check_templates(report: Report, texts: dict[str, str]) -> None:
    """Whole-repository scan for unfilled templates and process terms."""
    for path, text in texts.items():
        filled = path == "AGENTS.md" or (
            path.startswith("docs/") and path.endswith(".md") and not path.endswith("TEMPLATE.md")
            and not path.startswith("docs/changes/")
        )
        if filled:
            for number, (line, raw) in enumerate(zip(prose_lines(text), prose_lines(text, True)), 1):
                if MARKER.search(line):
                    report.problem(path, number, "template marker left in place")
                # In prose any {Name} is a placeholder; in code spans only the kit's lowercase-word
                # shape is, so code such as {secretKey} or {kind:'logo'} is left alone.
                spans = [match.group(0) for match in INLINE_CODE.finditer(raw)]
                found = PLACEHOLDER.findall(QUOTED.sub("", line))
                found += [hit for span in spans for hit in CODE_PLACEHOLDER.findall(span)]
                for placeholder in found:
                    report.problem(path, number, f"unfilled placeholder {placeholder}")
        if path != "AGENTS.md" and not path.endswith("TEMPLATE.md"):
            for number, line in enumerate(text.split("\n"), 1):
                for term in PROCESS_TERM.findall(line):
                    report.problem(path, number, f"process term '{term}' in a product file")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    scope = parser.add_mutually_exclusive_group()
    scope.add_argument("--base", help="compare with the merge base of this ref (default: the default branch)")
    scope.add_argument("--since", help="compare directly with this commit, as for a push")
    scope.add_argument("--all", action="store_true", help="check the whole repository")
    options = parser.parse_args()
    try:
        os.chdir(git("rev-parse", "--show-toplevel").strip())
        unborn = not git("rev-parse", "-q", "--verify", "HEAD^{commit}", check=False).strip()
        if options.all:
            base = None
        elif options.since or options.base or unborn:
            base = options.since or options.base or EMPTY_TREE
        else:
            base = default_base()
        if base is not None and set(base) == {"0"}:
            return 0
        report = Report()
        check(report, base, direct=bool(options.since))
    except GitError as error:
        print(f"check-docs: {error}", file=sys.stderr)
        return 2
    return report.print()


if __name__ == "__main__":
    sys.exit(main())
