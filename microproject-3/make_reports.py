#!/usr/bin/env python3
"""Write one Markdown report per downloaded lore mailbox (mbox2/sN/m.json).

Usage: gen_reports.py DATA_DIR OUT_DIR
Email addresses inside quoted text are hidden. Each email links to lore.
"""
import collections
import json
import os
import re
import subprocess
import sys
from urllib.parse import quote

DATA, OUT = sys.argv[1], sys.argv[2]
HIST = sys.argv[3] if len(sys.argv) > 3 else "/home/user/git"
os.makedirs(OUT, exist_ok=True)

SEARCHES = {
    "s0": ("t6407 (full threads)", "t6407-merge-binary", "t6407",
           "Every conversation that mentions t6407 anywhere, with all replies."),
    "s1": ("search-1 pipe and exit-code patches", "search-1-pipe-exit-code-patches",
           '(s:"exit code" OR s:"exit status" OR s:pipe OR s:pipes OR s:suppress OR s:hiding OR s:unhide) d:2025-01-01..',
           "Every patch from 2025 onwards whose subject talks about pipes or exit codes, with all replies. "
           "This is the main source for what reviewers expect in Microproject 3."),
    "s2": ("search-2 microproject conversations", "search-2-microproject-conversations",
           "s:microproject d:2025-06-01..",
           "Introductions, \"is this file free?\" questions and microproject patches since June 2025."),
    "s3": ("search-3 t6407 and backup files", "search-3-t6407-and-backups",
           "(t6407 OR t6013 OR t1415 OR t3501) d:2026-06-01..",
           "Last check that nobody recently touched the chosen file or the backups."),
    "s4": ("search-4 test_grep advice (full threads)", "search-4-test-grep-advice-full",
           "(b:test_grep OR b:test_stdout_line_count) b:pipe d:2025-01-01..",
           "Conversations that mention the test_grep / test_stdout_line_count helpers together with pipes."),
    "s5": ("search-4 test_grep advice (results only)", "search-4b-test-grep-advice-results",
           "(b:test_grep OR b:test_stdout_line_count) b:pipe d:2025-01-01..",
           "Same search as 4, only the matching emails."),
    "s6": ("search-5 sed after a pipe", "search-5-sed-after-pipe",
           'b:"| sed" (s:"exit code" OR s:pipe) d:2024-01-01..',
           "Pipe-fix patches that contain a pipe into sed, which is the pattern in t6407."),
    "s7": ("search-6 maintainer microproject advice", "search-6-maintainer-microproject-advice",
           "f:gitster s:microproject d:2025-01-01..",
           "Conversations in which the maintainer (Junio C Hamano) wrote about microprojects."),
}
SEARCHES.update({
    "g1": ("gsoc-1 proposals", "gsoc-1-proposals", 's:proposal (s:GSoC OR s:GSOC) d:2025-01-01..',
           "Draft GSoC proposals posted to the list in 2025 and 2026, and the mentors' feedback on them."),
    "g2": ("gsoc-2 introductions", "gsoc-2-introductions", '(s:GSoC OR s:GSOC) s:introduc d:2025-01-01..',
           "Applicants introducing themselves, and everything in those threads."),
    "g3": ("gsoc-3 Christian Couder", "gsoc-3-christian-couder", '(s:GSoC OR s:"Summer of Code") f:christian d:2025-01-01..',
           "GSoC conversations Christian Couder (org admin and mentor) took part in: announcements, AI guidelines, proposals."),
    "g4": ("gsoc-4 Kaartic Sivaraam", "gsoc-4-kaartic-sivaraam", '(s:GSoC OR s:"Summer of Code") f:kaartic d:2025-01-01..',
           "GSoC conversations Kaartic Sivaraam (org admin) took part in: launch, results, call for mentors."),
    "g5": ("gsoc-5 GSoC 2025 and 2026", "gsoc-5-gsoc-2025-2026", '(s:"GSoC 2025" OR s:"GSoC 2026") d:2025-01-01..',
           "Emails whose subject names GSoC 2025 or 2026."),
    "g6": ("gsoc-6 weekly blogs and reports", "gsoc-6-weekly-blogs", '(s:GSoC OR s:Outreachy) (s:weekly OR s:week OR s:report OR s:blog) d:2025-01-01..',
           "Weekly blog posts and reports from selected GSoC contributors and Outreachy interns."),
})
REVIEW_SETS = {"s0": "t6407", "s1": "tests", "s2": "all", "s6": "all", "s7": "all",
               "g1": "all", "g2": "gsoc", "g3": "gsoc", "g4": "gsoc", "g5": "gsoc"}

EMAIL = re.compile(r"[\w.+-]+@[\w-]+(\.[\w-]+)+")


def hide(t):
    return EMAIL.sub("[email hidden]", t)


def who(x):
    name = x["frm"].split("<")[0].strip(' "')
    name = re.sub(r"\s+via GitGitGadget$", " (via GitGitGadget)", name)
    if not name or EMAIL.search(name):
        return "(name not given)"
    return name


def link(x):
    return "https://lore.kernel.org/git/" + quote(x["id"], safe="@.+=-_~") + "/"


def cell(t, n=80):
    t = re.sub(r"\s+", " ", t).strip()
    t = t if len(t) <= n else t[: n - 1] + "…"
    return t.replace("|", "\\|")


def is_reply(x):
    return x["subj"].lower().startswith("re:")


def newtext(b):
    out = []
    for ln in b.splitlines():
        s = ln.rstrip()
        if s.startswith(">") or re.match(r"^On .* wrote:$", s) or re.search(r"(writes|wrote):$", s):
            continue
        if s in ("--", "-- ") or re.match(r"^(diff --git|index [0-9a-f]|@@ |\+\+\+ |--- a/)", s):
            break
        out.append(s)
    t = re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip()
    return hide(t).replace("```", "'''")


accepted = set(subprocess.run(
    ["git", "-C", HIST, "log", "--format=%s", "--since=2024-01-01"],
    capture_output=True, text=True).stdout.splitlines())


def norm(t):
    return re.sub(r"[^a-z0-9]", "", t.lower())


accepted = {norm(t) for t in accepted}


def clean_subj(s):
    s = re.sub(r"^(re:\s*)+", "", s, flags=re.I)
    return re.sub(r"\[[^\]]*\]\s*", "", s).strip()


def threads(d):
    byid = {x["id"]: x for x in d}

    def root(x):
        seen = set()
        while x["irt"] and x["irt"] in byid and x["id"] not in seen:
            seen.add(x["id"])
            x = byid[x["irt"]]
        for r in x["refs"]:
            if r in byid:
                return r
        return x["id"]

    th = collections.defaultdict(list)
    for x in d:
        th[root(x)].append(x)
    for v in th.values():
        v.sort(key=lambda x: x["date"])
    return sorted(th.values(), key=lambda v: v[0]["date"])


def summarize(v):
    patches = [x for x in v if not is_reply(x)] or v[:1]
    authors = sorted({who(x) for x in patches})
    reviewers = sorted({who(x) for x in v if is_reply(x)} - set(authors))
    vers = [int(n) for n in re.findall(r"\b[vV](\d+)\b", " ".join(x["subj"] for x in patches))] or [1]
    tests = sorted(set(re.findall(r"\bt\d{4}\b", " ".join(x["subj"] for x in v))))
    acc = any(norm(clean_subj(x["subj"])) in accepted for x in patches)
    return dict(first=v[0]["date"][:10], last=v[-1]["date"][:10], n=len(v), ver=max(vers),
                acc=acc, tests=tests, subj=clean_subj(v[0]["subj"]), authors=authors,
                reviewers=reviewers, link=link(v[0]))


def conv_table(rows):
    out = ["| # | First | Last | Emails | Versions | In Git? | Tests | Subject | Author | Reviewers |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for i, r in enumerate(rows, 1):
        out.append(f"| {i} | {r['first']} | {r['last']} | {r['n']} | v{r['ver']} | "
                   f"{'**yes**' if r['acc'] else 'no'} | {cell(','.join(r['tests']), 30)} | "
                   f"[{cell(r['subj'], 70)}]({r['link']}) | {cell('; '.join(r['authors']), 30)} | "
                   f"{cell('; '.join(r['reviewers']), 45)} |")
    return out


def wanted(sum_, key):
    if key == "all":
        return True
    if key == "gsoc":
        return bool(re.search(r"proposal|introduc|GSoC 20|guideline|mentor|welcom|editing|inquiry|newcomer|question|Summer of Code",
                              sum_["subj"], re.I))
    if key == "t6407":
        return "t6407" in ",".join(sum_["tests"]) or "t6407" in sum_["subj"]
    return bool(sum_["tests"]) or re.match(r"^(t\d{4}|t:|tests?:)", sum_["subj"])


def reviews_section(ths, key, maxl=25):
    out = ["", "## Reviewer comments, conversation by conversation", "",
           "Only the new text of each reply is shown (quoted lines starting with `>` are removed).",
           "Patches show only their commit message. Follow the link to read the full email.", ""]
    for v in ths:
        s = summarize(v)
        if not wanted(s, key):
            continue
        replies = [x for x in v if is_reply(x)]
        out += [f"### {s['first']}: {cell(s['subj'], 100)}", "",
                f"- **Author:** {cell('; '.join(s['authors']), 80)}",
                f"- **Emails:** {s['n']} | **Versions:** up to v{s['ver']} | "
                f"**In Git's history:** {'yes' if s['acc'] else 'not found'}",
                f"- **Thread:** {s['link']}", ""]
        first_patch = next((x for x in v if not is_reply(x)), None)
        if first_patch:
            msg = newtext(first_patch["body"]).split("\n---\n")[0].splitlines()
            msg = [ln for ln in msg if not ln.startswith("From:")][:15]
            out += ["**Commit message of the first version:**", "", "```text", *msg, "```", ""]
        for x in replies:
            t = newtext(x["body"]).splitlines()
            if not any(ln.strip() for ln in t):
                continue
            more = len(t) > maxl
            out += [f"**{who(x)}**, {x['date'][:10]} ([email]({link(x)})):", "", "```text",
                    *t[:maxl], *(["[… cut, see the email for the rest]"] if more else []), "```", ""]
    return out


def mentions_section(d, words):
    out = ["", "## Emails that mention each file", ""]
    for w in words:
        hits = [x for x in sorted(d, key=lambda x: x["date"]) if w in x["body"] or w in x["subj"]]
        out += [f"### {w}: {len(hits)} emails", ""]
        if not hits:
            out += ["No email in this download mentions it.", ""]
            continue
        out += ["| Date | From | Subject | Changes the file? |", "|---|---|---|---|"]
        for x in hits:
            ch = any(w in f for f in x["files"])
            out.append(f"| {x['date'][:10]} | {cell(who(x), 30)} | [{cell(x['subj'], 75)}]({link(x)}) | "
                       f"{'**yes**' if ch else 'no (only mentioned)'} |")
        out.append("")
    return out


def advice_section(d):
    out = ["", "## Reviewer advice about test_grep, test_stdout_line_count and pipes", "",
           "Replies from regular reviewers that recommend a helper or comment on pipes.", ""]
    pat = re.compile(r"test_grep|test_stdout_line_count|test_line_count|\bpipe|upstream of", re.I)
    regular = re.compile(r"Junio|Eric Sunshine|Patrick Steinhardt|Jeff King|Johannes Sixt|"
                         r"Phillip Wood|Karthik Nayak|Christian Couder|Kaartic|Taylor Blau|Elijah")
    seen = set()
    for x in sorted(d, key=lambda x: x["date"]):
        if not is_reply(x) or not regular.search(who(x)):
            continue
        t = newtext(x["body"])
        paras = [p for p in re.split(r"\n\s*\n", t) if pat.search(p)]
        if not paras:
            continue
        key = (who(x), paras[0][:80])
        if key in seen:
            continue
        seen.add(key)
        txt = "\n\n".join(paras[:2]).splitlines()[:18]
        out += [f"**{who(x)}**, {x['date'][:10]}, on *{cell(clean_subj(x['subj']), 90)}* "
                f"([email]({link(x)})):", "", "```text", *txt, "```", ""]
    return out


index = []
for s, (title, fname, query, purpose) in SEARCHES.items():
    d = json.load(open(os.path.join(DATA, s, "m.json")))
    ths = threads(d)
    rows = [summarize(v) for v in ths]
    dates = sorted(x["date"] for x in d if x["date"])
    reps = sum(1 for x in d if is_reply(x))
    lines = [f"# {title}", "",
             f"**Search on lore.kernel.org/git:** `{query}`", "",
             f"**What it is for:** {purpose}", "",
             "| | |", "|---|---|",
             f"| Emails | {len(d)} |", f"| Replies | {reps} |", f"| New messages | {len(d) - reps} |",
             f"| Conversations | {len(ths)} |",
             f"| First email | {dates[0][:10]} |", f"| Last email | {dates[-1][:10]} |", "",
             "\"In Git?\" means a patch with the same title is in Git's `master` history "
             "(checked on 3 December 2026 against history from January 2024). \"no\" can also mean the patch "
             "was accepted under a different title.", "",
             "If the first email of a conversation is not in this download (only a later reply matched "
             "the search), the Author column shows whoever wrote the earliest email that is in the download.", ""]
    if s == "s3":
        lines += mentions_section(d, ["t6407", "t6013", "t1415", "t3501"])
        lines += ["", "Note: one email in this download carries an impossible 2027 date in its header; "
                  "it is a wrong date set by the sender's system.", ""]
    if s == "s0":
        lines += mentions_section(d, ["t6407-merge-binary"])
    lines += ["", "## All conversations", ""]
    big = s in ("s4", "s5", "s0", "s3")
    if s.startswith("g"):
        big = False
    shown = [r for r in rows if (not big) or r["tests"] or re.match(r"^(t\d{4}|t:|tests?:)", r["subj"])]
    if big and len(shown) < len(rows):
        lines += [f"Only the {len(shown)} conversations about test scripts are listed "
                  f"(out of {len(rows)}).", ""]
    lines += conv_table(shown)
    if s in REVIEW_SETS:
        lines += reviews_section(ths, REVIEW_SETS[s])
    if s in ("s4", "s5"):
        lines += advice_section(d)
    if s == "g6":
        lines += ["", "## The opening of each blog post", "",
                  "The first lines of every post, to show what a weekly report looks like. Follow the link for the rest.", ""]
        for x in sorted(d, key=lambda x: x["date"]):
            if is_reply(x):
                continue
            t = newtext(x["body"]).splitlines()
            lines += [f"### {x['date'][:10]}: {cell(clean_subj(x['subj']), 100)}", "",
                      f"By {who(x)} ([email]({link(x)}))", "", "```text", *t[:20],
                      *(["[… cut, see the email for the rest]"] if len(t) > 20 else []), "```", ""]
    with open(os.path.join(OUT, fname + ".md"), "w") as f:
        f.write("\n".join(lines) + "\n")
    index.append((fname, title, query, len(d), len(ths)))
    print(f"{fname}.md: {len(d)} emails, {len(ths)} conversations, {len(lines)} lines")

json.dump(index, open(os.path.join(OUT, ".index.json"), "w"))
