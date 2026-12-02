# Mailing list research for Microproject 3

One report per mailbox file downloaded from lore.kernel.org on 3 December 2026.
Each report lists every conversation in the download, with a link to the original email.
Reports 1, 2, 5 and 6 and the t6407 report also show the reviewers' comments.

Email addresses inside quoted text are hidden. The links point to the full emails on lore.kernel.org.

| Report | Search | Emails | Conversations | What it contains |
|---|---|---|---|---|
| [t6407-merge-binary](t6407-merge-binary.md) | `t6407` | 1244 | 30 | Every conversation 2020–2025 that mentions t6407, and every patch in it that changed the file. |
| [search-1-pipe-exit-code-patches](search-1-pipe-exit-code-patches.md) | `(s:"exit code" OR s:"exit status" OR s:pipe OR s:pipes OR s:suppress OR s:hiding OR s:unhide) d:2025-01-01..` | 1051 | 81 | **Main source.** Every pipe / exit-code patch since 2025, with every reviewer comment. |
| [search-2-microproject-conversations](search-2-microproject-conversations.md) | `s:microproject d:2025-06-01..` | 91 | 25 | Introductions, "is this free?" questions and mentors' answers (Oct 2025 – Nov 2026). |
| [search-3-t6407-and-backups](search-3-t6407-and-backups.md) | `(t6407 OR t6013 OR t1415 OR t3501) d:2026-06-01..` | 387 | 21 | Final check: who mentioned t6407, t6013, t1415 or t3501 since June 2026. |
| [search-4-test-grep-advice-full](search-4-test-grep-advice-full.md) | `(b:test_grep OR b:test_stdout_line_count) b:pipe d:2025-01-01..` | 1745 | 109 | Conversations that mention test_grep / test_stdout_line_count with pipes, plus reviewers' advice. |
| [search-4b-test-grep-advice-results](search-4b-test-grep-advice-results.md) | `(b:test_grep OR b:test_stdout_line_count) b:pipe d:2025-01-01..` | 172 | 113 | Same search, only the matching emails. |
| [search-5-sed-after-pipe](search-5-sed-after-pipe.md) | `b:"\| sed" (s:"exit code" OR s:pipe) d:2024-01-01..` | 144 | 9 | Pipe fixes involving `\| sed`, the pattern in t6407. |
| [search-6-maintainer-microproject-advice](search-6-maintainer-microproject-advice.md) | `f:gitster s:microproject d:2025-01-01..` | 52 | 9 | The maintainer's emails about microprojects. |

The lessons drawn from these reports are in [../REVIEW-LESSONS.md](../REVIEW-LESSONS.md).

These reports were made by `../make_reports.py` from the downloaded mailboxes (the mailboxes themselves are not saved here because of their size).
