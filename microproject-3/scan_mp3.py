#!/usr/bin/env python3
"""Find places in Git test scripts where git's exit code is hidden.

Patterns (from the SoC 2026 microproject page):
  A  git on the left of a pipe:        git foo | grep bar
  B  git inside $( ) used as an argument of another command:
                                       test "$(git rev-parse X)" = Y
     (a plain assignment  var=$(git foo)  is fine)
  C  $(git ...) inside an unquoted here-doc:
                                       cat >expect <<-EOF
                                       $(git rev-parse HEAD)
                                       EOF
Usage: scan_mp3.py FILE...   -> prints  file<TAB>pattern<TAB>lineno<TAB>text
"""
import re
import sys

HEREDOC = re.compile(r"<<-?\s*(\\?)(['\"]?)([A-Za-z_][A-Za-z0-9_]*)\2")
# words that may come before "git" at the start of a pipeline stage
PREFIX = re.compile(
    r"^(?:\s|\(|\{|!|test_must_fail\b|test_might_fail\b|nongit\b|"
    r"test_expect_code\s+\d+\b|env\b|[A-Za-z_][A-Za-z0-9_]*=\S*)*")
ASSIGN_ONLY = re.compile(
    r"^\s*[A-Za-z_][A-Za-z0-9_]*=(\"?)\$\(git [^()]*\)\1\s*(&&|\|\||;|\))?\s*$")


def strip_quotes(s):
    """Blank out the contents of "..." and '...' so their | ; && are ignored."""
    s = re.sub(r'"(\\.|[^"\\])*"', '""', s)
    s = re.sub(r"'[^']*'", "''", s)
    return s


def stages_start_with_git(logical):
    """Return True if a non-final stage of some pipeline starts with git."""
    s = strip_quotes(logical)
    s = s.replace("||", "\x00")            # keep 'or' out of the pipe split
    for cmd in re.split(r"&&|;|\x00|\bthen\b|\bdo\b|\belse\b", s):
        stages = re.split(r"(?<![|>])\|(?!\|)", cmd)
        for st in stages[:-1]:
            rest = PREFIX.sub("", st, count=1)
            if re.match(r"git\s+-?[A-Za-z]", rest):
                return True
    return False


def scan(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        lines = f.read().split("\n")
    out = []
    i, n = 0, len(lines)
    while i < n:
        start = i
        logical = lines[i]
        # join continuation lines ("\" or a trailing "|")
        while i + 1 < n and (logical.rstrip().endswith("\\")
                             or re.search(r"(?<!\|)\|\s*$", logical)):
            i += 1
            logical = logical.rstrip().rstrip("\\") + " " + lines[i].strip()
        text = logical.strip()
        if text.startswith("#"):
            i += 1
            continue
        if stages_start_with_git(logical):
            out.append(("A", start + 1, text))
        if "$(git " in logical and not ASSIGN_ONLY.match(logical):
            # skip "local x=$(git ..)" style too (it is an assignment)
            if not re.match(r"^\s*(local\s+)?[A-Za-z_]\w*=\"?\$\(git [^()]*\)\"?\s*(&&)?\s*$", logical):
                out.append(("B", start + 1, text))
        m = HEREDOC.search(strip_quotes(logical))
        if m:
            literal = bool(m.group(1) or m.group(2))
            term = m.group(3)
            j = i + 1
            while j < n and lines[j].strip() != term:
                if not literal and "$(git " in lines[j]:
                    out.append(("C", j + 1, lines[j].strip()))
                j += 1
            i = j
        i += 1
    return out


for p in sys.argv[1:]:
    for kind, ln, text in scan(p):
        print(f"{p}\t{kind}\t{ln}\t{text}")
