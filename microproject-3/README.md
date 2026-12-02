# Microproject 3: research notes

These are my notes for the Git SoC 2026 microproject
**"Avoid suppressing `git`'s exit code in test scripts"**.

The data was collected on **2 December 2026**, from:

- Git's `master` at `566b6997d` ("Git 2.98-rc0")
- Git's `seen` at `8256d8403` (patches still under review)
- "What's cooking in git.git (Nov 2026, #11)"
- GitHub pull requests on `git/git` up to #2514
- Search-engine copies of the mailing list (ratatoskr.run, lore.kernel.org)

## What the problem is

A test hides Git's exit code when Git's output goes straight into another
command. If Git crashes, the test can still pass. There are three forms:

| Form | Example |
|---|---|
| **A**: Git on the left of a pipe | `git reflog -1 \| grep revert` |
| **B**: Git inside `$( )` used in another command | `test "$(git config x)" = yes` |
| **C**: Git inside `$( )` in a heredoc | `$(git rev-parse HEAD)` inside `<<-EOF … EOF` |

A plain assignment such as `var=$(git rev-parse HEAD)` is fine.

## Files in this folder

| File | What it contains |
|---|---|
| `scan_mp3.py` | The scanner that finds the three forms in test scripts |
| `problem-lines.tsv` | Every problem line found. Columns: file, form (A/B/C), line number, the line |
| `file-status.txt` | One row per test file with problems: status, number of A/B/C lines, file name |
| [`FILES.md`](FILES.md) | Every test file that needs a change, grouped by status, with a mailing list search link for each |
| [`REVIEW-LESSONS.md`](REVIEW-LESSONS.md) | **What reviewers expect**: rules, real review quotes, common mistakes, a model patch and a checklist |
| [`GSOC-LESSONS.md`](GSOC-LESSONS.md) | **GSoC with Git**: numbers, who was selected and why, timeline, rules, AI guidelines, proposal structure, mentor feedback, and a month-by-month plan for GSoC 2027 |
| [`mailing-list/`](mailing-list/) | One report per mailbox downloaded from lore.kernel.org (8 for the microproject, 6 for GSoC), with every conversation and reviewer comment |
| `make_reports.py`, `mbox_to_json.py` | The tools that turned the downloaded mailboxes into those reports |

## What the status words mean

| Status | Meaning |
|---|---|
| `FREE` | No 2026 patch for this file, not under review, no open pull request |
| `IN-REVIEW` | Another patch series under review touches this file (not always for pipes). Avoid: your patch might clash |
| `MARCH-SERIES` | Fixed in a 16-file series posted in March 2026 and rejected. Avoid |
| `FIXED-2026` | Part of it was already fixed in 2026. Avoid |
| `OPEN-PR` | A GitHub pull request from 2026 mentions this file. Avoid |

## Summary (2 December 2026)

| | Files |
|---|---|
| Test scripts in Git | 1,063 |
| With at least one problem | 358 |
| Free | 289 |
| Free, with form A (pipes) | 115 |
| Free, with only form A, 2 to 5 lines | 22 (18 without the git-svn / git-p4 tests) |

My chosen file: **`t/t6407-merge-binary.sh`** (lines 14, 24, 31, form A only).
Backups: `t6013`, `t1415`.
(Update 3 December 2026: `t3501` is no longer a backup, because a patch
from October–November 2026 is changing it. See `REVIEW-LESSONS.md`.)

## Rejected March 2026 series (do not pick these)

`t6423 t6411 t6006 t5304 t4153 t4150 t4140 t4039 t3903 t3701 t3412 t1400 t0100 t2206`

## Accepted fixes in 2026 (already done)

`t5500 t3700 t2203 t8003 t6101 t7004 t1410 t7614 t0410 t2104 t0001`

## How accurate this is

- Random samples were checked by hand. Form A hits were almost all real.
  About 15 lines pipe into `head` (still real problems). One line,
  `git rm -n … | :` in t3600, looks deliberate.
- Form B has a few false matches where an ordinary assignment sits on a
  line with other code.
- So the numbers are close estimates, not exact counts.
- The mailing list could not be opened directly. A very recent email may
  be missing. **Before starting, search
  `https://lore.kernel.org/git/?q=t6407` and ask on the list.**

## How to run the scan again

From the top folder of the Git source:

```sh
python3 microproject-3/scan_mp3.py t/t[0-9][0-9][0-9][0-9]-*.sh >problem-lines.tsv
```

## Review lessons from 2026

1. Change **one file** only.
2. Use `test_grep` instead of plain `grep` when checking a file.
3. To count lines, use `test_stdout_line_count`.
4. `$(git …)` inside another command also hides failures.
5. Don't send the same patch twice.
