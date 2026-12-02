# search-1 pipe and exit-code patches

**Search on lore.kernel.org/git:** `(s:"exit code" OR s:"exit status" OR s:pipe OR s:pipes OR s:suppress OR s:hiding OR s:unhide) d:2025-01-01..`

**What it is for:** Every patch from 2025 onwards whose subject talks about pipes or exit codes, with all replies. This is the main source for what reviewers expect in Microproject 3.

| | |
|---|---|
| Emails | 1051 |
| Replies | 630 |
| New messages | 421 |
| Conversations | 81 |
| First email | 2021-08-24 |
| Last email | 2026-11-27 |

"In Git?" means a patch with the same title is in Git's `master` history (checked on 3 December 2026 against history from January 2024). "no" can also mean the patch was accepted under a different title.

If the first email of a conversation is not in this download (only a later reply matched the search), the Author column shows whoever wrote the earliest email that is in the download.


## All conversations

| # | First | Last | Emails | Versions | In Git? | Tests | Subject | Author | Reviewers |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2021-08-24 | 2025-03-16 | 6 | v3 | no |  | [gitk: new option to hide prefetch refs](https://lore.kernel.org/git/0004f758-759b-f523-fa3d-dd7759d6eec7@gmail.com/) | Tal Kelrich; Tal Kelrich (via… | Derrick Stolee; Johannes Schindelin; Junio C… |
| 2 | 2024-08-07 | 2025-01-30 | 195 | v9 | **yes** |  | [Introduce cgit-rs, a Rust wrapper around libgit.a](https://lore.kernel.org/git/cover.1723054623.git.steadmon@google.com/) | Calvin Wan; Josh Steadmon | (name not given); Dragan Simic; Eric Sunshin… |
| 3 | 2024-09-04 | 2024-09-04 | 4 | v1 | no |  | [contrib/cgit-rs: add a subset of configset wrappers](https://lore.kernel.org/git/xmqq8qw79slu.fsf@gitster.g/) | Junio C Hamano | Josh Steadmon; brian m. carlson |
| 4 | 2024-09-06 | 2024-10-07 | 18 | v3 | no |  | [libgit-sys: add repo initialization and config access](https://lore.kernel.org/git/xmqq8qw4uz1q.fsf@gitster.g/) | Junio C Hamano | Calvin Wan; Josh Steadmon; Sean Allred; bria… |
| 5 | 2024-11-13 | 2025-02-03 | 53 | v5 | **yes** | t5504,t5543,t5548 | [transport: don't ignore git-receive-pack(1) exit code on atomic push](https://lore.kernel.org/git/20241113-pks-push-atomic-respect-exit-code-v1-0-7965f01e7f4e@pks.im/) | Jiang Xin; Patrick Steinhardt | Eric Sunshine; Junio C Hamano |
| 6 | 2025-01-06 | 2025-02-15 | 85 | v6 | **yes** | t5701 | [version: refactor get_uname_info()](https://lore.kernel.org/git/xmqqv7usylll.fsf@gitster.g/) | Usman Akinyemi | (name not given); Christian Couder; Eric Sun… |
| 7 | 2025-01-24 | 2025-02-01 | 11 | v3 | **yes** | t5701 | [t5701: add setup test to remove side-effect dependency](https://lore.kernel.org/git/xmqq5xm4ytb2.fsf@gitster.g/) | Junio C Hamano | Christian Couder; Usman Akinyemi |
| 8 | 2025-01-31 | 2025-01-31 | 1 | v4 | **yes** | t5504 | [t5504: modernize test by moving heredocs into test bodies](https://lore.kernel.org/git/xmqqa5b79cgx.fsf@gitster.g/) | Junio C Hamano |  |
| 9 | 2025-02-02 | 2025-02-04 | 5 | v1 | **yes** | t6423 | [t6423: fix suppression of Git’s exit code in tests](https://lore.kernel.org/git/CAPig+cSBi05Kq1ohxQJ8BwTsis++fAAaVCd8Ep8k=8cLS74jsw@mail.gmail.com/) | ayu-ch | Ayush Chandekar; Eric Sunshine; Junio C Hama… |
| 10 | 2025-02-04 | 2025-02-05 | 2 | v2 | no | t6422,t6423 | [t6423: fix suppression of Git’s exit code in tests](https://lore.kernel.org/git/xmqqjza5x3go.fsf@gitster.g/) | Ayush Chandekar | Junio C Hamano |
| 11 | 2025-02-05 | 2025-02-06 | 2 | v2 | no | t6422,t6423 | [t6422: avoid suppressing Git’s exit code in tests](https://lore.kernel.org/git/xmqqh658m840.fsf@gitster.g/) | Junio C Hamano | Ayush Chandekar |
| 12 | 2025-02-05 | 2025-02-08 | 6 | v4 | **yes** |  | [agent: advertise OS name via agent capability](https://lore.kernel.org/git/xmqqy0ykkqqc.fsf@gitster.g/) | Junio C Hamano | Usman Akinyemi |
| 13 | 2025-02-14 | 2025-02-15 | 3 | v5 | **yes** | t5701 | [t5701: add setup test to remove side-effect dependency](https://lore.kernel.org/git/xmqqa5aokxhk.fsf@gitster.g/) | Junio C Hamano | Usman Akinyemi |
| 14 | 2025-02-18 | 2025-02-18 | 2 | v6 | no |  | [extend agent capability to include OS name](https://lore.kernel.org/git/xmqqa5ajyyby.fsf@gitster.g/) | Junio C Hamano |  |
| 15 | 2025-03-10 | 2025-03-13 | 20 | v2 | **yes** | t6120 | [drop "name-rev --stdin" support](https://lore.kernel.org/git/20250310231652.3742490-1-gitster@pobox.com/) | Junio C Hamano | Eric Sunshine; Patrick Steinhardt |
| 16 | 2025-03-19 | 2025-03-25 | 30 | v3 | **yes** |  | [bug: git shows hints that should be suppressed](https://lore.kernel.org/git/7EC98E2F-144D-4974-94F6-FC24B443651D@norbauer.com/) | (name not given); Justin Tobl… | Elijah Newren; Patrick Steinhardt; Phillip W… |
| 17 | 2025-03-21 | 2025-03-21 | 1 | v1 | **yes** |  | [remote: allow `guess_remote_head()` to suppress advice](https://lore.kernel.org/git/xmqqjz8ivk7t.fsf@gitster.g/) | Junio C Hamano |  |
| 18 | 2025-03-22 | 2025-03-22 | 1 | v1 | no |  | [-w flag of git diff command hide lines which should not be hidden](https://lore.kernel.org/git/1582116710.20250322182756@yandex.ru/) | Eugen Konkov |  |
| 19 | 2025-03-23 | 2025-03-23 | 1 | v2 | no |  | [clone: suppress unexpected advice message during clone](https://lore.kernel.org/git/xmqqtt7jr10k.fsf@gitster.g/) | Junio C Hamano |  |
| 20 | 2025-04-02 | 2025-04-02 | 1 | v1 | no | t9811 | [t9811: avoid using pipes](https://lore.kernel.org/git/20250402081545.94784-1-anthonywang03@icloud.com/) | wang-anthony03 |  |
| 21 | 2025-04-05 | 2025-04-18 | 30 | v7 | **yes** | t9811 | [t9811: avoid using pipes](https://lore.kernel.org/git/20250405103718.25160-1-anthonywang03@icloud.com/) | Anthony Wang | Eric Sunshine; Junio C Hamano; Karthik Nayak… |
| 22 | 2025-04-07 | 2025-04-07 | 3 | v2 | no | t9811 | [t9811: avoid using pipes to expose exit codes](https://lore.kernel.org/git/xmqqo6x7nb2a.fsf@gitster.g/) | Junio C Hamano | Anthony Wang |
| 23 | 2025-04-08 | 2025-04-08 | 2 | v2 | no | t9811 | [t9811: avoid using pipes to expose exit codes](https://lore.kernel.org/git/xmqqtt6zjyma.fsf@gitster.g/) | Junio C Hamano | Anthony Wang |
| 24 | 2025-04-10 | 2025-04-10 | 3 | v1 | no |  | [Command whose exit code indicates clean or dirty working directory](https://lore.kernel.org/git/xmqqlds7om51.fsf@gitster.g/) | Ross Goldberg | Junio C Hamano; brian m. carlson |
| 25 | 2025-06-24 | 2025-07-10 | 59 | v4 | **yes** |  | [daemon: explicitly allow EINTR during poll()](https://lore.kernel.org/git/ixvokc6osmpxbhsla2s22yldtf6kuyxptnx2f6jh3cchteett4@ubvbyxpb527c/) | Carlo Marcelo Arenas Belón; C… | (name not given); Chris Torek; Eric Sunshine… |
| 26 | 2025-06-26 | 2025-07-07 | 5 | v3 | **yes** |  | [daemon: use sigaction() to install child_handler()](https://lore.kernel.org/git/xmqqy0teplfa.fsf@gitster.g/) | Junio C Hamano | Carlo Marcelo Arenas Belón; Phillip Wood |
| 27 | 2025-06-30 | 2025-06-30 | 1 | v1 | no |  | [daemon: add a self pipe to trigger reaping of children](https://lore.kernel.org/git/xmqqbjq55kf0.fsf@gitster.g/) | Junio C Hamano |  |
| 28 | 2025-07-10 | 2025-07-15 | 5 | v4 | no |  | [daemon: explicitly allow EINTR during poll()](https://lore.kernel.org/git/xmqqfrf368lz.fsf@gitster.g/) | Junio C Hamano | Carlo Arenas; Phillip Wood |
| 29 | 2025-08-04 | 2025-08-04 | 1 | v1 | no |  | [gitk: Tcl-9, hide refs by glob, colors in Prefs dialog](https://lore.kernel.org/git/7ee0ae6e-c28d-4681-8020-c7b8cf072c8e@kdbg.org/) | Johannes Sixt |  |
| 30 | 2025-08-12 | 2025-08-13 | 4 | v1 | no |  | [suppress-cc does not support multiple keywords](https://lore.kernel.org/git/CAOZdJXWaC2U_YrwuDcA0x3iUeF_uJ658a93cTfdLftEXYRB52Q@mail.gmail.com/) | Timur Tabi | Eric Sunshine; Junio C Hamano |
| 31 | 2025-09-18 | 2025-11-28 | 4 | v1 | no |  | [git check-ignore returns the wrong exit code with -v when only a nega…](https://lore.kernel.org/git/CANavNqpHqVgHshUaToS51OGVuvx5FqxROP2PssHW9OELMLeBQQ@mail.gmail.com/) | David Goldstein | Jeff King; Junio C Hamano |
| 32 | 2025-09-27 | 2025-11-19 | 10 | v1 | no |  | [What is the reason behind not hiding git worktrees from git?](https://lore.kernel.org/git/xmqq4isn96s7.fsf@gitster.g/) | Jakub T. Jankiewicz | Ben Knoble; Jason Cho; Junio C Hamano; Micha… |
| 33 | 2025-10-01 | 2025-11-19 | 27 | v2 | no |  | [What is the reason behind not hiding git worktrees from git?](https://lore.kernel.org/git/xmqq3482312r.fsf@gitster.g/) | Michal Suchanek | Ben Knoble; Eric Sunshine; Jakub T. Jankiewi… |
| 34 | 2025-10-02 | 2025-10-02 | 5 | v1 | no |  | [doc: git-worktree: Link to examples](https://lore.kernel.org/git/xmqqo6qpw655.fsf@gitster.g/) | Junio C Hamano | Michal Suchánek |
| 35 | 2025-10-23 | 2026-01-20 | 2 | v2 | no |  | [doc: git-worktree: Add side by side branch checkout example](https://lore.kernel.org/git/xmqqy0p1tnjj.fsf@gitster.g/) | Junio C Hamano |  |
| 36 | 2025-10-24 | 2025-11-03 | 58 | v3 | **yes** |  | [odb: fix subtle logic to check whether an alternate is usable](https://lore.kernel.org/git/xmqqo6pwp8xo.fsf@gitster.g/) | Patrick Steinhardt | Junio C Hamano; Karthik Nayak |
| 37 | 2026-01-11 | 2026-01-13 | 7 | v1 | no | t5500 | [t5500-fetch-pack.sh: fix suppression of Git exit code in tests](https://lore.kernel.org/git/xmqq8qe3pxvm.fsf@gitster.g/) | Shreyansh Paliwal | Junio C Hamano; Patrick Steinhardt |
| 38 | 2026-01-13 | 2026-01-16 | 3 | v1 | **yes** | t5500 | [t5500-fetch-pack.sh: fix suppression of Git exit code in tests](https://lore.kernel.org/git/xmqqbjixljfg.fsf@gitster.g/) | Shreyansh Paliwal | Junio C Hamano |
| 39 | 2026-01-13 | 2026-01-14 | 2 | v1 | no | t0100 | [t0100: avoid suppressing git exit code](https://lore.kernel.org/git/20260113180409.36683-1-amishhhaaaa@gmail.com/) | amisha | Pushkar Singh |
| 40 | 2026-01-20 | 2026-01-21 | 2 | v2 | **yes** | t5500 | [t5500: simplify test implementation and fix git exit code suppression](https://lore.kernel.org/git/xmqqikcw1bei.fsf@gitster.g/) | Shreyansh Paliwal | Junio C Hamano |
| 41 | 2026-02-09 | 2026-02-09 | 3 | v1 | no |  | [--suppress-* options error out, apparently passing to format-patch to…](https://lore.kernel.org/git/xmqq7bsl30rv.fsf@gitster.g/) | (name not given) | Junio C Hamano |
| 42 | 2026-02-18 | 2026-02-19 | 2 | v1 | **yes** |  | [t: use test_seq -f and pipes in a few more places](https://lore.kernel.org/git/20260218181019.1705160-1-aplattner@nvidia.com/) | Aaron Plattner | Junio C Hamano |
| 43 | 2026-02-27 | 2026-03-02 | 6 | v2 | **yes** | t3700 | [t3700: avoid suppressing git's exit code](https://lore.kernel.org/git/xmqqv7fiqcaj.fsf@gitster.g/) | Siddharth Shrimali | Johannes Sixt; Junio C Hamano |
| 44 | 2026-03-04 | 2026-03-04 | 3 | v3 | **yes** | t3700 | [t3700: modernize and fix exit code suppression](https://lore.kernel.org/git/20260303204029.52952-1-r.siddharth.shrimali@gmail.com/) | Siddharth Shrimali |  |
| 45 | 2026-03-04 | 2026-03-05 | 3 | v2 | **yes** | t3310 | [t3310: avoid hiding failures from rev-parse in command substitutions](https://lore.kernel.org/git/20260304121955.73794-1-francescopaparatto@gmail.com/) | Francesco Paparatto | Eric Sunshine |
| 46 | 2026-03-05 | 2026-03-07 | 11 | v4 | **yes** | t3310 | [t3310: avoid hiding failures from rev-parse in command substitutions](https://lore.kernel.org/git/xmqq5x7a3x9w.fsf@gitster.g/) | Francesco Paparatto | Eric Sunshine; Junio C Hamano |
| 47 | 2026-03-07 | 2026-03-07 | 1 | v4 | **yes** | t3310 | [t3310: avoid hiding failures from rev-parse in command substitutions](https://lore.kernel.org/git/xmqqecluuaar.fsf@gitster.g/) | Junio C Hamano |  |
| 48 | 2026-03-14 | 2026-07-08 | 27 | v3 | **yes** | t1517 | [Unexpected exit code for --help with rev-parse --parseopt](https://lore.kernel.org/git/20260315031447.GB926820@coredump.intra.peff.net/) | brian m. carlson | Jeff King; Junio C Hamano |
| 49 | 2026-03-16 | 2026-03-16 | 1 | v1 | **yes** | t2203 | [t2203: avoid suppressing git status exit code](https://lore.kernel.org/git/20260317011544.65952-1-jerrywang183@yahoo.com/) | Jialong Wang |  |
| 50 | 2026-03-17 | 2026-03-17 | 2 | v1 | **yes** | t2203 | [t2203: avoid suppressing git status exit code](https://lore.kernel.org/git/xmqq7bral1q9.fsf@gitster.g/) | Jialong Wang | Junio C Hamano |
| 51 | 2026-03-17 | 2026-03-17 | 1 | v1 | **yes** | t2203 | [t2203: avoid suppressing git status exit code](https://lore.kernel.org/git/177377552540.75212.11758229294443511273@yahoo.com/) | Jialong Wang |  |
| 52 | 2026-03-19 | 2026-03-24 | 28 | v2 | **yes** |  | [some diff-highlight tweaks](https://lore.kernel.org/git/20260320004138.GA3653623@coredump.intra.peff.net/) | Jeff King | Junio C Hamano; Patrick Steinhardt; Tian Yuc… |
| 53 | 2026-03-26 | 2026-03-26 | 2 | v1 | **yes** | t8003 | [t8003: avoid suppressing git's exit code](https://lore.kernel.org/git/xmqq4im2sjnu.fsf@gitster.g/) | Trieu Huynh | Junio C Hamano |
| 54 | 2026-03-28 | 2026-03-31 | 24 | v1 | **yes** | t0100,t1400,t2206,t3412,t3701… | [Microproject: avoid suppressing git's exit code](https://lore.kernel.org/git/xmqqpl4nh3b3.fsf@gitster.g/) | Trieu Huynh | Junio C Hamano; Karthik Nayak; Tian Yuchen |
| 55 | 2026-03-28 | 2026-03-28 | 2 | v1 | **yes** | t8003 | [t8003: avoid suppressing git's exit code](https://lore.kernel.org/git/20260328132955.172262-1-vikingtc4@gmail.com/) | Trieu Huynh |  |
| 56 | 2026-03-28 | 2026-03-28 | 1 | v1 | **yes** | t6101 | [t6101: avoid suppressing git's exit code](https://lore.kernel.org/git/20260328135935.180646-1-vikingtc4@gmail.com/) | Trieu Huynh |  |
| 57 | 2026-05-07 | 2026-05-11 | 3 | v1 | no |  | [config.mak.dev: suppress C11 extension warning for Clang on Linux](https://lore.kernel.org/git/pull.2291.git.git.1778120192298.gitgitgadget@gmail.com/) | Shardul Natu (via GitGitGadge… | Junio C Hamano; Pablo |
| 58 | 2026-05-24 | 2026-06-20 | 9 | v3 | no |  | [completion: hide dotfiles for selected path completion](https://lore.kernel.org/git/pull.2311.git.git.1779590184752.gitgitgadget@gmail.com/) | Zakariyah Ali; Zakariyah Ali … | Junio C Hamano |
| 59 | 2026-06-20 | 2026-07-23 | 5 | v3 | no |  | [completion: hide dotfiles for selected path completion](https://lore.kernel.org/git/xmqq1pe0g08t.fsf@gitster.g/) | Junio C Hamano | D. Ben Knoble |
| 60 | 2026-07-01 | 2026-07-04 | 9 | v2 | no | t1517 | [rev-parse: exit 0 on --help](https://lore.kernel.org/git/xmqqcxx6mkjn.fsf@gitster.g/) | Junio C Hamano | Jeff King; brian m. carlson |
| 61 | 2026-07-06 | 2026-07-08 | 4 | v3 | **yes** | t1410 | [t1410-reflog.sh: avoid suppressing git's exit code in pipelines](https://lore.kernel.org/git/xmqqechf8ryu.fsf@gitster.g/) | Gatla Vishweshwar Reddy | Junio C Hamano |
| 62 | 2026-07-07 | 2026-07-08 | 3 | v3 | **yes** | t1517 | [parse-options: add a separate case for help output on error](https://lore.kernel.org/git/xmqqmrw2xoet.fsf@gitster.g/) | Junio C Hamano |  |
| 63 | 2026-07-07 | 2026-07-09 | 3 | v4 | **yes** | t1410 | [t1410-reflog.sh: avoid suppressing git's exit code in pipelines](https://lore.kernel.org/git/xmqqh5maxne6.fsf@gitster.g/) | Gatla Vishweshwar Reddy | Junio C Hamano |
| 64 | 2026-07-09 | 2026-07-09 | 1 | v4 | **yes** | t1410 | [t1410-reflog.sh: avoid suppressing git's exit code in pipelines](https://lore.kernel.org/git/xmqqtsq8p18x.fsf@gitster.g/) | Junio C Hamano |  |
| 65 | 2026-07-15 | 2026-07-16 | 3 | v1 | **yes** | t7614 | [t7614: avoid hiding git's exit code in a pipe](https://lore.kernel.org/git/xmqq1pd4m4ea.fsf@gitster.g/) | Shlok Kulshreshtha | Junio C Hamano |
| 66 | 2026-07-25 | 2026-09-04 | 37 | v5 | **yes** |  | [checkout -m: refine autostash fallback](https://lore.kernel.org/git/pull.2364.git.git.1784993669.gitgitgadget@gmail.com/) | Harald Nordgren (via GitGitGa… | (name not given); Harald Nordgren; Junio C H… |
| 67 | 2026-08-17 | 2026-08-19 | 16 | v2 | no |  | [config: surface editor failure in exit code](https://lore.kernel.org/git/xmqqse4c2wyu.fsf@gitster.g/) | Kenneth Lorber | Junio C Hamano; Karthik Nayak; brian m. carl… |
| 68 | 2026-08-23 | 2026-08-24 | 18 | v1 | no |  | [git organize: record file placement and apply it](https://lore.kernel.org/git/20260823171915.2662373-1-mmontalbo@gmail.com/) | Michael Montalbo | Junio C Hamano; Oswald Buddenhagen |
| 69 | 2026-09-03 | 2026-09-03 | 2 | v1 | no |  | [git-gui: drain the cat-file pipe before closing it](https://lore.kernel.org/git/pull.2216.git.1788452262806.gitgitgadget@gmail.com/) | chib (via GitGitGadget) | Johannes Sixt |
| 70 | 2026-10-14 | 2026-11-14 | 10 | v2 | **yes** | t0410 | [t0410: use rev-parse to get the subtree OID](https://lore.kernel.org/git/xmqqcxtcqcfa.fsf@gitster.g/) | Dorine Tipo | Junio C Hamano; Laveesh Bansal |
| 71 | 2026-10-18 | 2026-10-30 | 13 | v4 | **yes** | t0001 | [t0001: avoid pipes in test scripts](https://lore.kernel.org/git/pull.2260.git.1792299301663.gitgitgadget@gmail.com/) | Srujith A Poojary (via GitGit… | Junio C Hamano; Patrick Steinhardt; Srujith … |
| 72 | 2026-10-21 | 2026-10-23 | 4 | v1 | **yes** | t2104 | [t2104: avoid suppressing git's exit code](https://lore.kernel.org/git/20261021033723.5265-1-herroyalpriestess@gmail.com/) | Cynthia Uche | Junio C Hamano; Patrick Steinhardt; Priestess |
| 73 | 2026-10-28 | 2026-11-02 | 6 | v1 | **yes** |  | [add -i: hide init/clear_add_i_state() functions](https://lore.kernel.org/git/xmqqh5i58uo0.fsf@gitster.g/) | Junio C Hamano | Ben Knoble; Patrick Steinhardt |
| 74 | 2026-10-28 | 2026-11-02 | 5 | v1 | **yes** |  | [read-cache: hide refresh_cache_entry()](https://lore.kernel.org/git/xmqq4ie58syl.fsf@gitster.g/) | Junio C Hamano | Patrick Steinhardt |
| 75 | 2026-10-28 | 2026-10-30 | 2 | v1 | **yes** |  | [unpack-trees: hide verify_uptodate()](https://lore.kernel.org/git/xmqqqzh97d2r.fsf@gitster.g/) | Junio C Hamano | Patrick Steinhardt |
| 76 | 2026-10-30 | 2026-11-04 | 14 | v1 | **yes** |  | [mark symbols that are unnecessarily public static](https://lore.kernel.org/git/20261030173956.585250-1-gitster@pobox.com/) | Junio C Hamano | Jeff King; Patrick Steinhardt |
| 77 | 2026-10-31 | 2026-11-05 | 13 | v2 | no |  | [notes-utils: use the passed repository for notes refs](https://lore.kernel.org/git/20261031104526.46711-1-okhuomonajayi54@gmail.com/) | Okhuomon Ajayi | Junio C Hamano; Karthik Nayak; Patrick Stein… |
| 78 | 2026-11-05 | 2026-11-27 | 48 | v7 | no |  | [notes-utils: hide functions that still need the_repository](https://lore.kernel.org/git/xmqq1p8zw49g.fsf@gitster.g/) | Okhuomon Ajayi | Christian Couder; Junio C Hamano; Patrick St… |
| 79 | 2026-11-12 | 2026-11-12 | 1 | v1 | no | t4150 | [Microproject: t4150 exit-code fix, is this instance still free?](https://lore.kernel.org/git/CAOaM9kds7LPvMgHkQoOwg0r9AmQyn41TptJKZ9ZECOJfc1mWzA@mail.gmail.com/) | GEN-Z |  |
| 80 | 2026-11-24 | 2026-11-25 | 17 | v2 | no |  | [notes: start passing the repository through notes.](https://lore.kernel.org/git/xmqqld6hkfn9.fsf@gitster.g/) | Junio C Hamano | Christian Couder; Okhuomon Ajayi |
| 81 | 2026-11-25 | 2026-11-27 | 8 | v5 | no |  | [notes: add notes_tree_or_default()](https://lore.kernel.org/git/xmqqh5h4s3j1.fsf@gitster.g/) | Junio C Hamano | Okhuomon Ajayi |

## Reviewer comments, conversation by conversation

Only the new text of each reply is shown (quoted lines starting with `>` are removed).
Patches show only their commit message. Follow the link to read the full email.

### 2024-11-13: transport: don't ignore git-receive-pack(1) exit code on atomic push

- **Author:** Jiang Xin; Patrick Steinhardt
- **Emails:** 53 | **Versions:** up to v5 | **In Git's history:** yes
- **Thread:** https://lore.kernel.org/git/20241113-pks-push-atomic-respect-exit-code-v1-0-7965f01e7f4e@pks.im/

**Commit message of the first version:**

```text
Hi,

we've hit an edge case at GitLab where an atomic push will not notice an
error when git-receive-pack(1) updates the refs, but otherwise fails
with a non-zero exit code. The push would be successful and no error
would be printed even though some things have gone wrong on the remote
side.

This patch serise fixes the issue. I'm not a 100% sure whether this fix
is correct or not because it has interactions with the "--porcelain"
mode, which is quite underspecified overall. So I'd appreciate some
extra scrutiny on this series.

Thanks!

```

**Jiang Xin**, 2024-11-14 ([email](https://lore.kernel.org/git/CANYiYbHGdJsTgdzJj1r4sPdTAcZCf3C-qA538fcXbD1jjB1BUw@mail.gmail.com/)):

```text
I introduced the commit 7dcbeaa0df (send-pack: fix inconsistent porcelain
output, 2020-04-17), because the porcelain output for git push over local
file protocol and HTTP protocol are different and was hard to write the
some test cases to work for both protocols. I acknowledge the patch was
not perfect.

I read the commit 77555854be (git-push: make git push --porcelain
print "Done", 2010-02-26) and the code path of git push over two
protocols a second time, and find something:

The code snippet from 77555854be:

The return code "push_ret" of push_refs() from different transport
vtable is not consist. For HTTP protocol, "push_ret" is zero if no
connection error or no protocol errors. So we should consider
“push_ret" as a protocol error rather than a reference update error.

If we want to print "Done" in porcelain mode when there are no
errors. (In dry run mode, ref-update-errors should not be
considered as errors, but the opposite should be regarded as errors).

Instead of using the following code,

We can use like this ("pretend" is the flag for dry-run mode):

[… cut, see the email for the rest]
```

**Junio C Hamano**, 2024-11-15 ([email](https://lore.kernel.org/git/xmqqsert5qx7.fsf@gitster.g/)):

```text
Hmph, should we allow dry-run to deliberately behave differently
from the for-real execution?  Wouldn't it discard the primary value
of dry-run, to see if it is likely that an operation will succeed
(or fail)?
```

**Patrick Steinhardt**, 2024-11-25 ([email](https://lore.kernel.org/git/Z0Q0sSsUXg47gn6Y@pks.im/)):

```text
It's a bit hard to make sense of this commit: does it introduce new
tests? Does it refactor existing tests? Does it change the test setup?
It seems to be a mixture of all of these, which makes it hard to see
what the actual change is.

I'd propose to split up this commit into multiple ones: one that
introduces `restore_upstream()`, one that adapts the test data, and one
that introduces new tests.

Patrick
```

**Patrick Steinhardt**, 2024-11-25 ([email](https://lore.kernel.org/git/Z0Q0tY8y58yNivFR@pks.im/)):

```text
It would be great to update our documentation so that we spell out when
exactly the user can expect such a "Done" message.

s/hush_refs/push_refs/

This feels weird to me. Why would we ignore an error with `--dry-run`?
Doesn't that mean that the resulting behaviour is now different
depending on whether or not you pass `--dry-run`?

Same question here.

77555854be (git-push: make git push --porcelain print "Done",
2010-02-26) seems to cover this case, where it mentions that a
conflicting ref update does not count as error with "--dry-run", but
does count as error without that option. And this change here seems to
be in line with that.

Whether the documented behaviour of that commit is reasonable is a
different question though. I find it to be of dubious nature to make any
runtime behaviour (other than committing the actual change) depend on
"--dry-run". The behaviour should be the exact same, as otherwise the
dry run becomes useless if the behaviour differs.

Huh. So this is the dubious part I mean. It seems like the push would
fail without "--dry-run", but because we pass it it does not indicate
[… cut, see the email for the rest]
```

**Patrick Steinhardt**, 2024-11-25 ([email](https://lore.kernel.org/git/Z0Q0ud0SJ8ZeEvXx@pks.im/)):

```text
In the same spirit as mentioned in other commits I don't think it is a
good idea to condition this behaviour on "--dry-run".

Patrick
```

**Patrick Steinhardt**, 2024-11-25 ([email](https://lore.kernel.org/git/Z0Q0vnTuo6dQDOox@pks.im/)):

```text
It would be nice to have a summary of what this change intends to do and
why that is a good idea.

Patrick
```

**Patrick Steinhardt**, 2024-11-25 ([email](https://lore.kernel.org/git/Z0Q0wfSTk_cUXH0F@pks.im/)):

```text
I agree, I don't think that this is a good idea. "--dry-run" should
behave as close as possible to the same command executed without that
flag, the only change should be that the underlying operation is not
actually applied in the end. But other than that both the output and the
return values should ideally match exactly so that the user can actually
tell what would happen.

Patrick
```

**Jiang Xin**, 2024-12-03 ([email](https://lore.kernel.org/git/CANYiYbEoa4fJ4TmQVf+brEk74b3-mY13dxtFVgvTvtOD8TO++w@mail.gmail.com/)):

```text
I've been quite busy lately, but I plan to revisit this next week,
incorporating both your and Junio's suggestions. Thank you for your
input!
```

**Jiang Xin**, 2024-12-10 ([email](https://lore.kernel.org/git/CANYiYbHQVsm=Q-DXfmYu-Ar+NYpbv4vcSeWO413iD7qYzu0zNg@mail.gmail.com/)):

```text
This line breaks CI on Windows, see:
https://github.com/jiangxin/git/actions/runs/12255233680/job/34188220514
 Should remove the leading "/". as follows:

1:  93123988ae ! 1:  9e764b6faf t5548: add porcelain push test cases
for dry-run mode
    @@ t/t5548-push-porcelain.sh: run_git_push_porcelain_output_test() {
     +          ;;
     +  file)
     +          PROTOCOL="builtin protocol"
    -+          URL_PREFIX="/.*"
    ++          URL_PREFIX=".*"
     +          ;;
     +  esac
     +
```

**Patrick Steinhardt**, 2024-12-16 ([email](https://lore.kernel.org/git/Z1_mgG7sqNtHWFnQ@pks.im/)):

```text
Okay, this change looks sensible -- instead of having different
behaviour with `--porcelain` we now have the exact same behaviour with
and without that flag set, which is good.

We don't reset the error code here anymore.

And this is the equivalent change without `--atomic`.

Also, none of the existing code paths used to set `ret = 1`. We do call
`ret = receive_status()` and bubble that up, but neither that nor any of
its transitive calls set `ret = 1`, either. So this should be fine and
we don't seem to have conflicting error codes.

It might help to document `send_pack()` accordingly and point out the
special return code.

And here we ignore the error code to retain compatibility.

Is there any case where this causes a user-visible change in behaviour
already? If so, we can add a test for this?

Patrick
```

**Patrick Steinhardt**, 2024-12-16 ([email](https://lore.kernel.org/git/Z1_mjOdrUwb-XeDs@pks.im/)):

```text
Nice and easy fix.

Patrick
```

**Eric Sunshine**, 2025-01-31 ([email](https://lore.kernel.org/git/CAPig+cRnm9z06YsCRyTJGqTCF_208BuD+3QoEKqwO7eWTfesAw@mail.gmail.com/)):

```text
It's minor, but to make this conform to modern style even more, it
would use `\EOF` rather than `EOF`.

(Probably not worth a reroll on its own.)

Ditto.

This one is correctly using `EOF` since it's interpolating variables.
```

**Eric Sunshine**, 2025-01-31 ([email](https://lore.kernel.org/git/CAPig+cQLdyuhK4bgf=HDuX8nDdBv8Voqf0-EtQO-8f15sPOVkw@mail.gmail.com/)):

```text
It's not clear why &&-chaining is being used here considering that
this function is not called by any tests and is itself not linked into
any &&-chains, hence the use of && is superfluous and misleading.

Comment doesn't seem to add any value.

(Neither of these are worth a reroll on their own.)
```

**Eric Sunshine**, 2025-01-31 ([email](https://lore.kernel.org/git/CAPig+cRu20put-2WM=OfJeMmDe+1_jDKPeThbC9Vsw1EmHAp3w@mail.gmail.com/)):

```text
Using '\EOF' rather than bare 'EOF' would be appropriate here and in
the other new heredocs added by this patch.

(Not worth a reroll on its own.)
```

**Patrick Steinhardt**, 2025-02-03 ([email](https://lore.kernel.org/git/Z6Bch3I1UvL-qTcQ@pks.im/)):

```text
Yup, indeed. Will fix, thanks for your review!

Patrick
```

**Junio C Hamano**, 2025-02-03 ([email](https://lore.kernel.org/git/xmqqh65azk3a.fsf@gitster.g/)):

```text
Changes since the last round looked trivially correct ;-)

Will replace.
```

### 2025-01-06: version: refactor get_uname_info()

- **Author:** Usman Akinyemi
- **Emails:** 85 | **Versions:** up to v6 | **In Git's history:** yes
- **Thread:** https://lore.kernel.org/git/xmqqv7usylll.fsf@gitster.g/

**Commit message of the first version:**

```text
For debugging, statistical analysis, and security purposes, it can
be valuable for Git servers to know the operating system the clients
are using.

For example:
- A server noticing that a client is using an old Git version with
security issues on one platform, like macOS, could verify if the
user is indeed running macOS before sending a message to upgrade."
- Similarly, a server identifying a client that could benefit from
an upgrade (e.g., for performance reasons) could better customize the
message it sends to nudge the client to upgrade.

So let's add a new 'os-version' capability to the v2 protocol, in the
same way as the existing 'agent' capability that lets clients and servers
exchange the Git version they are running.
```

**Junio C Hamano**, 2025-01-06 ([email](https://lore.kernel.org/git/xmqqv7usylll.fsf@gitster.g/)):

```text
This does two things: refactor and enhancement.  Shouldn't it do
pure refactoring in a single patch, with a follow-up patch that
extends it to allow the caller to hide the system details?
```

**Junio C Hamano**, 2025-01-06 ([email](https://lore.kernel.org/git/xmqqfrlvzzcd.fsf@gitster.g/)):

```text
Shouldn't `sysname` be typeset as a literal, just like `true` and
`os-version`?

Hmph.  I am not sure what's the value of mentioning 'X' here.  To me

    ... can advertise the `os-version` capability to notify the kind
    of operating system it is running on.

conveys the same thing with much fewer bytes.

This is misleading.  ASCII printable characters range from 33 to 126
(inclusive), but by saying "except space", the readers are led to
believe that the author of this documentation thinks ASCII 32 is
printable, too.

About 'X' and 'Y', we can just say "the value of this capability may
consist of ASCII printable characters (from 33 to 126 inclusive)" or
something.

Is there a need for a registry of canonical os-version strings?  One
reason why you would want this user-settable (as opposed to being
derived from "uname -s") is that a system that is presumably the
same in end-user perception can call itself in different names (your
Windows/MINGW64 example) and having the users set it to a string
chosen from a small repertoire, the other end would be able to
[… cut, see the email for the rest]
```

**Eric Sunshine**, 2025-01-06 ([email](https://lore.kernel.org/git/CAPig+cQz+2Q7Z=uMYvKNrK2MACQC130u5iiMcsUPjNTifeWSbw@mail.gmail.com/)):

```text
On Mon, Jan 6, 2025 at 5:37 AM Usman Akinyemi

Regarding the above two items...

... the original code appears to have already been using `size_t` and
declaring the loop variable inside the `for` statement, despite what
the commit message says. So, is the commit message out of date? Or are
the patches out of order? Or something else?
```

**Eric Sunshine**, 2025-01-06 ([email](https://lore.kernel.org/git/CAPig+cQJM1TOad=buG0h2-3OnxEH6SUBz23y+wYq9GeUzhMwaA@mail.gmail.com/)):

```text
On Mon, Jan 6, 2025 at 5:37 AM Usman Akinyemi

This is because the uname(2) you mention above is not actually
system-supplied but is instead faked up Git itself for the Git for
Windows port. See git/compat/mingw.c:uname().

The typical way to work around this sort of issue is to ensure that
you check Git against Git itself instead of checking Git against
"system". To do so, you would implement a new "test-util" command, say
`test-util uname`, in git/t/helpers/test-uname.c which internally
calls the same uname() function that other parts of Git call. Doing so
ensures consistency of output.

Whether or not it makes sense to go through that extra work for this
particular case is a different question.

Should this have a comment explaining why you're disabling
transfer.advertiseOSVersion, in particular that you found uname() on
Windows unreliable, thus need to disable the check for this case?

The comment you did compose exposes a fragility of the tests: in
particular that subsequent tests rely upon a side-effect of this test.
The fact that you had to include a special comment explaining the
problem argues for a cleaner solution, such as splitting out part of
this code into a separate test which comes before this one:
[… cut, see the email for the rest]
```

**Junio C Hamano**, 2025-01-08 ([email](https://lore.kernel.org/git/xmqq1pxdnuxo.fsf@gitster.g/)):

```text
Sorry, you lost me.

I was wondering if we want to (informally at first) make it _less_
flexible, so that we can prevent people from being "creative" when
the value of being creative is negative.  Adding even more ways to
customize the string to subject the receiving/inspecting end to more
unnecessary variations to call the same thing in different names is
the last thing we want to see in that context, isn't it?

If you have "any random string goes" configuration mechanism, it is
pretty much game over.  You do not need to add an elaborate .format
mechanism to let users throw random garbage at the other side of the
connection.

That is exactly my point.  LF are stripped; I do not see a sensible
reason why shouldn't CR be removed the same way.

Thanks.
```

**Usman Akinyemi**, 2025-01-08 ([email](https://lore.kernel.org/git/CAPSxiM9krVgyXwymQSg1Y8L5qsb_xpo_FGskFcmWWBC2_Dvs0Q@mail.gmail.com/)):

```text
I just investigated what happened. Another commit already added it and
I did a rebase on top of the "master".
I did not notice it at all. The commit message is out of date.

I will update it in the next iteration.
Thank you very much.
Usman.
```

**Usman Akinyemi**, 2025-01-08 ([email](https://lore.kernel.org/git/CAPSxiM_0h7OyQO-Of8YhcOt4KbtuoKXe111ZCvsLf5y+OgCHaw@mail.gmail.com/)):

```text
Hi Junio,
I will do that in the next iteration. Thank you.
Yeah, it is better, I will use it in the next iteration.
Thanks for this, I will make changes in the next iteration.
Noted. Thank you.
We plan to implement another config option `osVersion.format`, which
allow users to fully customize the string sent to the other side using
placeholders,
similar to how git for-each-ref uses %() syntax. The user would be
able to set it to
the string they want i.e "Linux" or "Windows" (without any
placeholder) and would be
sent as-is. So, the `osVersion.format` should satisfy this need. I
will ensure to document
this option to tell that it can be used like this and will give a
small list of `os-version` strings
that can be used in this way.
The function `tr "[\001-\040][\177-\377]" "."` already replace the
carriage-returns with "."
the redact_non_printables() will also replace it with ".".
Carriage-returns octal code is 015 and
decimal code of 13. So, we do not need to worry about it.
Thank you.
Usman.
```

**Usman Akinyemi**, 2025-01-08 ([email](https://lore.kernel.org/git/CAPSxiM_Cc+Si1Qoygn7me9jAqfV+B-s3p1uP6=qApnk-Q4X+wA@mail.gmail.com/)):

```text
Hi Junio

Thanks for this, I will split the commit into two patches in the next iteration.
```

**Usman Akinyemi**, 2025-01-08 ([email](https://lore.kernel.org/git/CAPSxiM8_08xY5JSG2tU=1hLz3M+16i_jwgMXa48mvzbeYV1x-g@mail.gmail.com/)):

```text
Hi Eric,

Thank you for the explanation. I will look into it.
I will work on it and update it in the next iteration.
Thank you very much.
Usman.
```

**Junio C Hamano**, 2025-01-09 ([email](https://lore.kernel.org/git/xmqq5xmokn0z.fsf@gitster.g/)):

```text
I think two-level is good enough.  One level is "yes, please give
the minimum that would not offend even the privacy-conscious folks
(like 'Linux', 'macOS', 'Windows' etc.)" or "no, please do not show
os-version at all".  The other is "Please use this exact string."
We do not need anything more elaborate.

The reasoning behind this conclusion goes like this.

First of all, I mentioned "registry of canonical os-version strings"
to help the users of the "Please use this string" so their server do
not have to suffer from different names and spellings to identify
the same class of clients.

But the server operators that *want* such tighter control *and* are
capable of enforcing their choice to their users are probably $CORP
in-house operators.  They can tell their employees what string to
use, or they may even do that in /etc/gitconfig on the machines they
give to their users.  In other words, they do not need our help at
all.

At least that is my thought.  Others may have different opinions.

Thanks.
```

**Usman Akinyemi**, 2025-01-09 ([email](https://lore.kernel.org/git/CAPSxiM93qVjoDGBRaGAv1-o3oiKkEE0mtH9ERTN9dVxvZpCczw@mail.gmail.com/)):

```text
Thanks for the explanation.
Instead of having .format that will allow user to have multiple
variation or different placeholder,
we can allow it to take only specific values for examples:
- "full" which would mean the same thing as  the result of `uname -srvm`,
- "default" or "short" which would mean the same thing as  the result
of `uname -s`,
- "medium"  which would mean the same thing as  the result of `uname -sr`.

What is your thought about this ?

Thank you.
Yeah, I will add that in the next iteration.

Thank you.
Usman.
```

**Junio C Hamano**, 2025-01-10 ([email](https://lore.kernel.org/git/xmqqldvi5v5v.fsf@gitster.g/)):

```text
Ah, sorry, I totally misread your patch.  I somehow thought you _already_
have the "any string goes" variant implemented in the patch being reviewed.

If there isn't any such thing, then my preference is add neither of
the configuration knobs and let the system provided function give a
not-too-specific os-version string (like "Linux").  Once people gain
experiences with that feature, then we will learn more about what
degree of customizability is required.

Sorry for the confusion.
```

**Usman Akinyemi**, 2025-01-10 ([email](https://lore.kernel.org/git/CAPSxiM8KYpmoSYaWciF_KrtHhUTPj543q9mgio+qdeB-FHeDUQ@mail.gmail.com/)):

```text
Hi Junio,

Thanks for this.

So instead of having a .format config, we should have a .string config
which just
takes a string and uses it as the value for the `os-version` capability ?

Thank you.
Usman.
```

**Usman Akinyemi**, 2025-01-11 ([email](https://lore.kernel.org/git/CAPSxiM8kWoAXEvAVtp0C9NUQaas3KN=TMBA-p9o6+8KDQbmBUA@mail.gmail.com/)):

```text
Hi Junio,

Thanks for this.

Actually, in this patch series, there is a config option called
`osVersion.command`
The specified command will be run and the output will be used as the
value for `os-version`
capability. This option was particularly asked by Randall S. Becker in
a previous
conversation https://lore.kernel.org/git/000a01dac25c$df7b23e0$9e716ba0$@nexbridge.com/

Thank you.
Usman
```

**Junio C Hamano**, 2025-01-13 ([email](https://lore.kernel.org/git/xmqqmsfubtt8.fsf@gitster.g/)):

```text
That is essentially a "you can throw at us any arbitrary string".
So my recommendation would not change.  .format would not give us
much _additional_ value in such a case.
```

**Junio C Hamano**, 2025-01-13 ([email](https://lore.kernel.org/git/xmqqfrlm8pim.fsf@gitster.g/)):

```text
Yup.

At least until we and our userbase gain more experience with the
feature.

Thanks.
```

**(name not given)**, 2025-01-13 ([email](https://lore.kernel.org/git/033a01db65f6%24b88d4db0%2429a7e910%24@nexbridge.com/)):

```text
My thought on this is somehow relating uname -? (something) with the format
code. Options to uname are not always standard and there are extensions, so
there might be some use in having a binding for non-standard stuff. For example,
on NonStop, uname -r returns the major OS level, and uname -v returns the
minor level. My thought on this is .format R=uname -r, .format V=uname -v, or
something like that. But as you said, it will take time for us to get experience
with this.

--Randall
```

**Usman Akinyemi**, 2025-01-13 ([email](https://lore.kernel.org/git/CAPSxiM93asot47GgfK3ExNWd9M-4fjbWzRWQ=koCFdA8rNwD7g@mail.gmail.com/)):

```text
Hi Junio,

Thanks for this.  So, from what I understand, the feature and config
option introduced by
this patch series is enough, no need to introduce another .format
config. Right ?

Thanks.
```

**Junio C Hamano**, 2025-01-17 ([email](https://lore.kernel.org/git/xmqqfrlhl2jv.fsf@gitster.g/)):

```text
/*
 * Trim and replace each byte outside ASCII printable
 * (33 to 127, inclusive) with a dot '.'.
 */

perhaps?

I am not sure what your plans are for this change.  Has the list
reached the consensus to squish consecutive redaction dots into one
in the user-agent string?  If not, let's not mention it.  Making an
incompatible change to the user-agent string is not the primary aim
of this topic anyway.

Funny indentation.  The asterisk should have a SP before it, just
like on the previous lines.

<sane-ctype.h> defines isprint() we can use here.

Do we want to do anything special when the resulting buf->buf[]
becomes empty or just full of dots without anything else?  Should
the caller be told about such a condition, or is it callers'
responsibility to check if they care?  I am inclined to say that it
is the latter.
```

**Junio C Hamano**, 2025-01-17 ([email](https://lore.kernel.org/git/xmqqbjw5l2ie.fsf@gitster.g/)):

```text
Nice that this is made into a separate commit from the previous step.
```

**Junio C Hamano**, 2025-01-17 ([email](https://lore.kernel.org/git/xmqq4j1xkzir.fsf@gitster.g/)):

```text
Is this required to be "printf" and not "echo", if so why?

"git version" could contain any character if the builder gives a
custom version string by saving it in the "version" file (we use the
mechanism when we create a distribution tarball, for example).  What
happens if it contains say "%s" or something?

If you _really_ need to use printf, you'd want to do so more like:

	printf "agent=git/%s" "$(git version | cut ...)"

Is it required that agent_and_osversion lack the terminating LF?
The use of printf without terminating "\n" at the end of the format
string hints the readers that it is the case.  If you did not intend
that, perhaps doing

	printf "agent=git/%s\n" "$(git version | cut ...)"

would avoid misleading them.
```

**Junio C Hamano**, 2025-01-17 ([email](https://lore.kernel.org/git/xmqqy0z9jksb.fsf@gitster.g/)):

```text
Compared to the preceding few paragraphs, this paragraph is overly
wide (the previous iteration was much better).

I'll review this step separately later.
```

**Junio C Hamano**, 2025-01-17 ([email](https://lore.kernel.org/git/xmqqplkljk7c.fsf@gitster.g/)):

```text
"127" -> "126"; that is what an inclusive range should say.

Sorry for a noise.
```

**Junio C Hamano**, 2025-01-17 ([email](https://lore.kernel.org/git/xmqq4j1xjd2m.fsf@gitster.g/)):

```text
Hmph.  The other end may be running different version of Git, and
the version difference of _our_ software is probably more relevant.
For that matter, they may even be running something entirely
different from our software, like Gerrit.  So I am not sure I am
convinced that os-version thing is a good thing to have with that
paragraph.

The last sentence is redundant and can safely removed.  The next
paragraph describes it better than "is controlled by".

Add "or its equivalent" at the end.

macOS may have one, but it probably is not quite correct to say that
Windows have uname system call (otherwise we wouldn't be emulating
it on top of GetVersion ourselves).

OK.

Presumably, both ends of the connection independently choose whether
they enable or disable this variable, so we have 2x2=4 combinations
(here, versions of Git before the os-version capability support is
introduced behave the same way as an installation with this
configuration variable set to false).

And among these four combinations, only one of them results in "send
[… cut, see the email for the rest]
```

**Junio C Hamano**, 2025-01-17 ([email](https://lore.kernel.org/git/xmqqwmethxyq.fsf@gitster.g/)):

```text
After reading the above rationale, I doubt the usefulness of this
feature even more.

Shouldn't that kind of anomalies be handled by compat/ layer to make
their uname(2) emulated, or allow get_uname_info() to be customized
at compile time by platform implementations, to yield more useful
pieces of information instead?

That way, we do not need to add another mechanism that lets people
spawn an arbitrary command while Git is running, we do not need to
worry about security implications, and we do not need to worry about
people abusing the facility to throw totally random and useless
garbage information at the other end to make their stats useless.

I'll skip the overly wide documentation changes.

If osversion.command configuration variable turns out to be
acceptable addition, I do not think we want to use "uname -srvm" as
its value for its test.  Do you know for sure how portable srvm is?

If you use something like "printf ' \001a\011b\015\012c '", you do
not even have to worry about how portable srvm is and on top, you
can test your unprintable-redacting logic in the code.

But all of that may be moot, if we take the "fewer customization at
[… cut, see the email for the rest]
```

**Junio C Hamano**, 2025-01-17 ([email](https://lore.kernel.org/git/xmqqjzathwkc.fsf@gitster.g/)):

```text
Sorry, I fail to see anything in your paragraph that is relevant to
what I said.  Especially os_version() is a function that is
implemented in the patchset, not something you would complain about
being "not portable".
```

**Junio C Hamano**, 2025-01-17 ([email](https://lore.kernel.org/git/xmqqfrlhhwga.fsf@gitster.g/)):

```text
If you are happy with that string, then there is no need for
osversion.command configuration variable, is there?
```

**Eric Sunshine**, 2025-01-17 ([email](https://lore.kernel.org/git/CAPig+cR6oCLw5h78NTrxDztTCLn4eseidk7wBc3JgVzKEE3+zA@mail.gmail.com/)):

```text
On Fri, Jan 17, 2025 at 5:47 AM Usman Akinyemi

As an aid to future readers, please add an explanation either in the
commit message or as a comment here in the code explaining why Windows
is being singled out as special.

Ditto.
```

**(name not given)**, 2025-01-17 ([email](https://lore.kernel.org/git/00bb01db6931%24d7cd6dc0%2487684940%24@nexbridge.com/)):

```text
version
our
thing is a good

Windows have
GetVersion
and
returned
versions of
way as
each
git_user_agent_sanitized());
the
git-user-agent and
we
public API,
safe-
cURL
of this
however, we
string

uname(2) is definitely not portable. uname(1) is almost always available,
but
there is no guarantee about uname(2). I am not entirely happy having my
[… cut, see the email for the rest]
```

**(name not given)**, 2025-01-17 ([email](https://lore.kernel.org/git/00bc01db6932%241eed21a0%245cc764e0%24@nexbridge.com/)):

```text
even more.
time
instead?
security
to
make
osVersion.command
addition, I
you know
have
unprintable-
runtime"

On my box, uname -srvm = "NONSTOP_KERNEL L24 08 NSV-D". Is this going to
Break anything?
```

**(name not given)**, 2025-01-17 ([email](https://lore.kernel.org/git/00bd01db6936%2428fa89e0%247aef9da0%24@nexbridge.com/)):

```text
osversion.command

I am fine with that string. If that's what will work by default, it should
be fine.

Sorry about my confusion.
```

**Junio C Hamano**, 2025-01-20 ([email](https://lore.kernel.org/git/xmqqy0z52rg4.fsf@gitster.g/)):

```text
If we want to prepare ourselves against any arbitrary garbage the
builder may throw at us, using printf with _fixed_ format and feed
the potentially arbitrary garbage as its parameter to be
interpolated is the safest approach, so writing it as

    printf "agent=git/%s\n" "$(git version | cut ...)"

would signal the readers that whoever wrote it knew what they were
doing and was being extra careful.

THanks.
```

**Eric Sunshine**, 2025-01-20 ([email](https://lore.kernel.org/git/CAPig+cSE=2jZvTUHsBnRRMizC3pxRwyud+TGDV7iw=QNmFmycQ@mail.gmail.com/)):

```text
On Mon, Jan 20, 2025 at 1:17 PM Usman Akinyemi

My main concern is that someone looking at this change in the future
-- who did not have the benefit of reading the cover letter or the
review discussion -- may have a hard time understanding why Windows is
singled out by this patch. As long as you give some sort of
explanation, whether in the code or in the commit message, then you
save that future user from having to figure it out on his or her own.

So, your suggestion of referencing some other commit may work.
Augmenting the commit message of this patch with something along the
lines of:

   As with the previous commit, we skip the tests on Windows.

may be enough to tell the reader where to look for the explanation.
```

**Usman Akinyemi**, 2025-01-20 ([email](https://lore.kernel.org/git/CAPSxiM-NPobarwmeRA+Z1L1DCLMEJy=1REobt3tyCKKFZOO_gw@mail.gmail.com/)):

```text
This sounds confusing, it sounds like the byte we are replacing with dot are
in the range of 33 to 127 whereas, it is those outside these range.
Mistake, thanks for catching it, will make a change to it in the next
patch series.
I think it would be better to add this in another commit so that one commit
does one thing. I will add it after this patch series got settled,
what do you think ?
I agreed.
```

**Usman Akinyemi**, 2025-01-20 ([email](https://lore.kernel.org/git/CAPSxiM9qRQ2HuTJDmhq_xeCRmn+yUvjXokwEwJE0S4av9Y-TKg@mail.gmail.com/)):

```text
There is not any requirement to use "printf" here, I did not think about
this case before, I will change it to "echo"
Yeah, that is true, I could not notice this as the next commit of the
patch series
was able to fix it. I will change it to "echo", with this, it will be better.

Thank you.
```

**Usman Akinyemi**, 2025-01-20 ([email](https://lore.kernel.org/git/CAPSxiM__kNH7+itsiOHzztJZZvpw-AcR1s=ZfSm=OLv4p0POsw@mail.gmail.com/)):

```text
Hi Junio,

What could be a better way of describing this ? Also, user-agent capability is
already sharing the information about the version of Git.
Noted, I will do that.
Yeah, noted. I will do that in the next iteration.
Yeah, describing the four combinations would better right ?
In this case, I guess there has to be a conclusion on what to do.
```

**Usman Akinyemi**, 2025-01-20 ([email](https://lore.kernel.org/git/CAPSxiM9Vm7DxDeneTvWLYaZnPK1Zpk79xfcH5US7-+R39v-i7g@mail.gmail.com/)):

```text
Hi Eric,

The previous commit which introduced this has this information,
can we do some form of referencing ?
```

**Usman Akinyemi**, 2025-01-21 ([email](https://lore.kernel.org/git/CAPSxiM_9JKxu5QkxjHUFDM6cb5rSs400O72eYCiM8jHF9dr7Vw@mail.gmail.com/)):

```text
Hi Junio,

Thanks for the review.
This config option was added at Randall's request.

"Instead of an override, what about a knob that specifies the uname
command to use to build the value. Personally, I would use `uname -s
-r -v` on NonStop to get the kernel version used in the build. The
difficulty on my platform is that this is not truly useful info. The
effective build OS compatibility version is in a #define
__L_Series_RVU and __H_Series_RVU, so the knob might be needed in
git_compat_util.h or similar. This comes from the compiler arguments,
which are not yet captured."

So, the difficulty is that the compile time information might not be useful.

This patch is the last patch of the series and can be a stand alone also.

Thank you.
```

**Usman Akinyemi**, 2025-01-21 ([email](https://lore.kernel.org/git/CAPSxiM9QoCy7e+R9GAoELP1i+bssPoq2ogXPnbW59-ta6wjdoQ@mail.gmail.com/)):

```text
Yeah, thanks, this looks better and clearer. I will add this in the
next iteration
if we agree to include the osversion.command config.

Thank you.
Usman Akinyemi.
```

**Christian Couder**, 2025-01-21 ([email](https://lore.kernel.org/git/CAP8UFD3ccT=bAy=fsHaha=yNEDOuFpEsJ5tR7zQ1VJWtgNDh9Q@mail.gmail.com/)):

```text
On Mon, Jan 20, 2025 at 6:10 PM Usman Akinyemi

Alternatively it could be done in its own preparatory patch at the
beginning of this patch series.

<sane-ctype.h> has:

#define isprint(x) ((x) >= 0x20 && (x) <= 0x7e)

So if we wanted to use isprint() we would have to use something like:

    for (size_t i = 0; i < buf->len; i++) {
            if (!isprint(buf->buf[i]) || buf->buf[i] == ' ')
                    buf->buf[i] = '.';
    }

It would have been nicer if we didn't need a special case for SP. So I
would say it's likely a matter of taste if the result is nicer than
the original.
```

**Junio C Hamano**, 2025-01-21 ([email](https://lore.kernel.org/git/xmqq5xm82gi1.fsf@gitster.g/)):

```text
Yup, a preliminary clean-up sounds fine, but so does a follow-up
after all the dust settles.

Thanks.
```

**Junio C Hamano**, 2025-01-21 ([email](https://lore.kernel.org/git/xmqqr04w0yxy.fsf@gitster.g/)):

```text
I dunno.  I only said that what you said does not convince me that
os-version is a good thing.  Try harder, perhaps, to be more
convincing?  After all it is your itch.

An alternative that may be conceptually cleaner is to encourage
people to include not just Git version but OS variant information in
the existing "agent" capability, making it easier to do (which
probably means an addition to configuration knob), and encourage
implementors of other Git-compatible software to also let their
systems identify themselves via the "agent" capability.

As we have documented that "agent" strings are purely informative,
there shouldn't be any problem if we started identifying the version
of Git running on one end as "git/2.47.0 Linux" (instead of
"git/2.47.0").

I do not think readers necessarily would want to hear about the four
combinations; a paragraph that makes it clear that the configuration
is independently set on either end of the connection will make it
obvious to them without being told.

As I didn't hear any concrete use cases of the version string before
sanitizing, I would suggest to make os_version() to

 - ask for a string from the underlying system layer (like uname(2)
[… cut, see the email for the rest]
```

**Junio C Hamano**, 2025-01-21 ([email](https://lore.kernel.org/git/xmqqjzao0yk6.fsf@gitster.g/)):

```text
It only tells us that uname(2) gives useless information on the
platform, but there are other ways to ask the system for more useful
information.  Isn't that the same deal with how useful information
is obtained from not uname(2), since a useful one does not exist
there, but from GetVersion() on mingw?  We do not have to spawn an
external process on MinGW to do this---we shouldn't have to do so on
NonStop, either.  We should be able to make a call into a NonStop
specific code you or Randal add in compat/ from get_uname_info()
to hide the platform-specific details, no?
```

**(name not given)**, 2025-01-21 ([email](https://lore.kernel.org/git/02e901db6c3d%24d7c1d190%24874574b0%24@nexbridge.com/)):

```text
useful.
but there
the same
useful one
spawn
NonStop,
or Randal
no?

I agree. One this series is finalized, I can put together a patch to obtain
OS details
on NonStop from proprietary calls. Not something I am happy about doing, but
it is what it is. I still do not get why people cannot just run 'uname -a'
instead of
this integration. From a support standpoint, knowing what OS level was used
in
the build is more useful that git telling me what I can get from uname. But
I
accept that others want this, so I'm going with it - once the code is
accepted
into base git.
```

**Usman Akinyemi**, 2025-01-21 ([email](https://lore.kernel.org/git/CAPSxiM90EGU+eYN9KTpOXX4nK3Rhu605CCQd+-TzYK51svHStg@mail.gmail.com/)):

```text
Yeah, I will add this in the next iteration.
Thanks.
```

### 2025-01-24: t5701: add setup test to remove side-effect dependency

- **Author:** Junio C Hamano
- **Emails:** 11 | **Versions:** up to v3 | **In Git's history:** yes
- **Thread:** https://lore.kernel.org/git/xmqq5xm4ytb2.fsf@gitster.g/

**Junio C Hamano**, 2025-01-24 ([email](https://lore.kernel.org/git/xmqq5xm4ytb2.fsf@gitster.g/)):

```text
Nice clean-up.
```

**Junio C Hamano**, 2025-01-24 ([email](https://lore.kernel.org/git/xmqqy0z0xeq6.fsf@gitster.g/)):

```text
Thanks.  Nicely done as a separate step.
```

**Junio C Hamano**, 2025-01-24 ([email](https://lore.kernel.org/git/xmqqed0sxdiz.fsf@gitster.g/)):

```text
OK.  I think the reorganization done in this round makes it much
easier to see what is going on in each step.  Very well done.

The only remaining issue from my point of view is if we really want
this as a separate and new knob with capability, or if we would be
better off to carry this kind of extra piece of information by
enhancing existing "agent" capability.  Given what Web Browsers do
in their UA strings, it does feel cumbersome for analitics tools to
pay attention to two separate input sources (os-version and agent).

Has somebody brought up any downsides of cramming the OS information
to the existing agent thing?  I have not thought of any possible
downsides since I made this suggestion in a previous review of this
topic, but I may be missing something obvious, so...

Thanks.
```

**Junio C Hamano**, 2025-01-27 ([email](https://lore.kernel.org/git/xmqq5xm0wa5l.fsf@gitster.g/)):

```text
Yes, that is a valid viewpoint, but ...

... the proposed os-version thing has the same wording in its
documentation, doesn't it?  What is being added is not to be used
in a way that requires parsing and trusting the result.

So unless your point is that users (like those who parse User-Agent
string by browsers) will do the wrong thing and assume these strings
are usable for feature detection anyway so we should make it easier
to parse, I'd have to disagree.  If we are not aiming to make it
easier to parse and assume certain things that we do not want them
to, I do not see why we need to have the pieces of information in
two separate capabilities.

Thanks.
```

**Christian Couder**, 2025-01-27 ([email](https://lore.kernel.org/git/CAP8UFD31A9KuqzXrDWzjokWzBtTYsF1FGJPX8PFAWXnn_2BH_w@mail.gmail.com/)):

```text
My opinion is that it isn't a good idea to enhance the existing
"agent" capability. Yeah, it goes in the same direction as what web
browsers have been doing with the User-Agent header, but I think web
browsers are an especially bad example that we should strive not to
follow.

According to Wikipedia
(https://en.wikipedia.org/wiki/User-Agent_header) the format for the
User-Agent header is now "Mozilla/[version] ([system and browser
information]) [platform] ([platform details]) [extensions]", for
example "Mozilla/5.0 (iPad; U; CPU OS 3_2_1 like Mac OS X; en-us)
AppleWebKit/531.21.10 (KHTML, like Gecko) Mobile/7B405". This is
obviously very difficult to parse for everyone including analytics
tools and is not very flexible either. It serves as a way to pass
information about available features, but leak some privacy
information in the process. The fact that it's used to pass
information about available features has led to a lot of user agent
spoofing which means that analytics, statistics and debugging are
likely harder than they need to be.

When Git developed capabilities and the "agent" capability, the doc
took care of saying things that it "MUST NOT be used to
programmatically assume the presence or absence of particular
features". This was done to go in the direction of not passing more
information through this "agent" capability but instead use separate
[… cut, see the email for the rest]
```

**Junio C Hamano**, 2025-01-31 ([email](https://lore.kernel.org/git/xmqqzfj77xd7.fsf@gitster.g/)):

```text
Do NOT parse, period.

If three "things" that talk the Git protocol on the other end of the
connection gives "Linux git/2.48.0", and "macOS libgit2/1.9.0", and
"Windows git/2.47.1" as their (enhanced) "agent" strings, there is
no "ah, this one is 1.9.0 which way older than 2.47.1 so it must be
missing features X and Y" the users of the information are allowed
to infer.

Just take it as a single opaque string, and group identical ones.

In the above scenario, we found three different kinds now.  Maybe
we'll accumulate the counts and notice that there are N times as
many connections whose agent string begins with "Windows" as "Linux"
and "macOS" combined or something.  That would be an offline
analysis, and forcing users to do the stats offline would reduce the
temptation to use it for purposes other than its intended one.

You may find "ImNotTellingYou" and may wonder what OS the user is
really using, but they do not want to tell you, so you honor their
wish.

That is a good privacy measure.

Exactly.  I would think it is a feature, and the way to treat the
[… cut, see the email for the rest]
```

**Junio C Hamano**, 2025-01-31 ([email](https://lore.kernel.org/git/xmqqh65e7na1.fsf@gitster.g/)):

```text
Either is fine.  I expect that

 (1) Implementors on _our_ side will do the sensible thing and
     reviewers help them to make sure, where the definition of "the
     sensible thing" will be that whatever order we pick, we
     consistently use that same order.  If "git/2.47.1 Windows" is
     how GfW identifies itself, "git/2.48.1 Linux" or "git/2.49.0
     macOS" would be its contemporary counterparts, and _our_
     binaries would not identify themselves as "Linux git/2.49.0".

 (2) Implementors of third-party reimplementations of Git will just
     mimick what we will do, as long as we tell them our intention
     (i.e. this is a single opaque unparsable string to be collected
     for statistics, nothing more) clearly enough.

 (3) Most users are lazy and/or trusting enough that only a very few
     minority privacy conscious folks would configure it away,
     making their "IamNotTellingYou" agent string merely an
     insignificant noise in the statistics.
```

**Junio C Hamano**, 2025-01-31 ([email](https://lore.kernel.org/git/xmqqcyg27n7j.fsf@gitster.g/)):

```text
OK.  You may want to wait before hearing other's opinions, though,
for at least the time it takes for the earth to rotate once.

Thanks.
```

**Christian Couder**, 2025-01-31 ([email](https://lore.kernel.org/git/CAP8UFD1+Qa2cRkYs8R_Lgr8Bkz7YqPUW6Q3ogKcrBSp+q-3qbw@mail.gmail.com/)):

```text
Yeah, we repeat it to make sure that users read it. I am fine with
refactoring that wording if we think that having it once is enough.

Why not? If server people want to do OS stats on their clients, for
example, why shouldn't they parse and trust the result?

We should make it easy to parse because people will use this field
(otherwise why are we adding it?), and we want to make it easy to use
rather than hard just because we are nice with our users.

I think we should not assume that they will do the wrong thing,
especially if our docs are clear about how it shouldn't be used.

I think it's just the right thing to make it easy to parse. Doing OS
stats on the server side doesn't need to be unnecessarily hard.

By the way, if we put the OS information in the "agent" capability,
how do we separate it from the existing "package/version" content and
make it easy to parse? I don't see a good solution because
GIT_USER_AGENT could be used, and the config option to not show the OS
name could be used too.

Also we don't know what could be in the "version" part. The doc says
that the agent part is typically of the form "package/version" but
doesn't require it.
[… cut, see the email for the rest]
```

**Usman Akinyemi**, 2025-02-01 ([email](https://lore.kernel.org/git/CAPSxiM9xO+GPNrScQS0C02qNJM8M+hOpEfkr0Vp1Tz3i_jkCjA@mail.gmail.com/)):

```text
Hi Junio,

Do you have any concerns "git/2.47.1 Windows" instead of
"Windows git/2.47.1" ?

Thank you.
```

**Usman Akinyemi**, 2025-02-01 ([email](https://lore.kernel.org/git/CAPSxiM_eob5ygBoND9QR-bS073X-Jzqfg27Ec0LOFmjEesYDhQ@mail.gmail.com/)):

```text
While the current implementation allows user to specify this form of string
 i.e "ImNotTellingYou", for agent value, it is not mentioned in the docs,
I will add in the next iteration.
```

### 2025-01-31: t5504: modernize test by moving heredocs into test bodies

- **Author:** Junio C Hamano
- **Emails:** 1 | **Versions:** up to v4 | **In Git's history:** yes
- **Thread:** https://lore.kernel.org/git/xmqqa5b79cgx.fsf@gitster.g/

**Junio C Hamano**, 2025-01-31 ([email](https://lore.kernel.org/git/xmqqa5b79cgx.fsf@gitster.g/)):

```text
Yup.  The rule of thumb is to quote the end-of-heredoc marker when
the here-doc does not need interpolation, to serve as a hint to tell
the readers that the here-doc is a literal text.
```

### 2025-02-02: t6423: fix suppression of Git’s exit code in tests

- **Author:** ayu-ch
- **Emails:** 5 | **Versions:** up to v1 | **In Git's history:** yes
- **Thread:** https://lore.kernel.org/git/CAPig+cSBi05Kq1ohxQJ8BwTsis++fAAaVCd8Ep8k=8cLS74jsw@mail.gmail.com/

**Commit message of the first version:**

```text

Some test in t6423 supress Git's exit code, which can cause test
failures go unnoticed. Specifically using git <subcommand> |
<other-command> masks potential failures of the Git command.

This commit ensures that Git's exit status is correctly propogated by:
- Avoiding pipes that suppress exit codes.

Signed-off-by: Ayush Chandekar <[email hidden]>
```

**Eric Sunshine**, 2025-02-02 ([email](https://lore.kernel.org/git/CAPig+cSBi05Kq1ohxQJ8BwTsis++fAAaVCd8Ep8k=8cLS74jsw@mail.gmail.com/)):

```text
I was curious if the project has a preference between `uniq filename`
and `uniq <filename`, but apparently we haven't:

    % git grep 'uniq <' -- t | wc -l
    2
    git grep 'uniq [a-z0-9]' -- t | wc -l
    2

Though there does seem to be a global preference in the project to
specify the filename directly to the command rather than redirecting
from stdin. For instance:

    % git grep 'sort <' -- t | wc -l
    54
    % git grep 'sort [a-z0-9]' -- t | wc -l
    140

In any case, what you have here is probably fine, so no need to reroll
just for this.
```

**Junio C Hamano**, 2025-02-02 ([email](https://lore.kernel.org/git/xmqq34gv3nch.fsf@gitster.g/)):

```text
Have you inspected the hits from these grep runs?

    $ git grep -c 'sort [a-z0-9]' -- t/t7004-tag.sh
    t/t7004-tag.sh:17

Among 17 of them, 15 are on test titles.

    $ git grep -c '^test_expect_[sf].*sort [a-z0-9]' -- t/t7004-tag.sh
    t/t7004-tag.sh:15

So the above numbers are totally unreliable as a guide, I am afraid.

It is probably better to use sort/uniq without input redirection
because your

    $ sort/uniq input >output

can be easily extended to

    $ sort/uniq input-a input-b input-c >output

but

    $ sort/uniq <input >output

[… cut, see the email for the rest]
```

**Meet Soni**, 2025-02-02 ([email](https://lore.kernel.org/git/CAPhwyn2qeN_tZOEyhD6=TLEdQbcCEV1thxpDwNzApqaET0+5og@mail.gmail.com/)):

```text
s/supress/suppress
s/propogated/propagated
The commit message should be in imperative mood (cf.
Documentation/SubmittingPatches)
It should’ve been v2 of the patch you sent earlier [1] (cf.
Documentation/MyFirstConribution),
but otherwise, it looks good.
[1]: https://lore.kernel.org/git/[email hidden]/

Meet
```

**Ayush Chandekar**, 2025-02-04 ([email](https://lore.kernel.org/git/20250204003815.61391-1-ayu.chandekar@gmail.com/)):

```text
Do you see any other changes needed in this patch? Let me know if there's
anything you want me to adjust, especially in my commit message. Since my
previous attempt wasn't very suitable.

Regards,
Ayush
```

### 2025-02-04: t6423: fix suppression of Git’s exit code in tests

- **Author:** Ayush Chandekar
- **Emails:** 2 | **Versions:** up to v2 | **In Git's history:** not found
- **Thread:** https://lore.kernel.org/git/xmqqjza5x3go.fsf@gitster.g/

**Commit message of the first version:**

```text
Some test in t6423 supress Git's exit code, which can cause test
failures go unnoticed. Specifically using git <subcommand> |
<other-command> masks potential failures of the Git command.

Instead of executing a Git command as the upstream component of
a pipe, which can result in the exit status being lost, redirect
its output to a file and then process that file in two steps to
ensure the exit status is properly preserved.

Signed-off-by: Ayush Chandekar <[email hidden]>
```

**Junio C Hamano**, 2025-02-04 ([email](https://lore.kernel.org/git/xmqqjza5x3go.fsf@gitster.g/)):

```text
If I were to change something, there are two minor things, but they
are so minor that I'd be OK without these changes.

If this is supposed to be a part of microproject exchange (sorry, I
lost track), then I am also OK to do the second (and hopefully
final) iteration to give us a chance to practice.

If I were you and I chose to iterate one more time, I'd rephrase this

    This commit ensures that Git's exit status is correctly propogated by:
    - Avoiding pipes that suppress exit codes.

to more like

    Instead of placing a git command on the upstream side of a pipe,
    redirect its output to a file and process the file contents in
    two separate steps to avoid losing the exit status.

Also I'd not redirect into "uniq", i.e. instead of

	uniq <actual >tracked &&

I'd write

	uniq actual >tracked &&
[… cut, see the email for the rest]
```

### 2025-02-05: t6422: avoid suppressing Git’s exit code in tests

- **Author:** Junio C Hamano
- **Emails:** 2 | **Versions:** up to v2 | **In Git's history:** not found
- **Thread:** https://lore.kernel.org/git/xmqqh658m840.fsf@gitster.g/

**Junio C Hamano**, 2025-02-05 ([email](https://lore.kernel.org/git/xmqqh658m840.fsf@gitster.g/)):

```text
Thanks for practicing yet another iteration.  I am not going to
actually replace the previous one with this one, as the previous one
is just OK, but let's pretend I would to complete the "simulated"
iteration.

Below, pretend that we will discard the previous one and replace it
with this one, and plan to merge the result to 'next', but that is
only for practice.

---

This is about 6423 ;-)  I'll amend while applying the patch.

OK.  And the change to the test body to lose input redirection into
"uniq" look OK, too.

Thanks.  Let's replace it and mark the topic for 'next'.
```

**Ayush Chandekar**, 2025-02-06 ([email](https://lore.kernel.org/git/20250206050819.113416-1-ayu.chandekar@gmail.com/)):

```text
Thanks, Junio!

Appreciate the clarification about the test script number. I’ll be more careful
next time.

Thanks for the review!

Regards,
Ayush
```

### 2025-02-14: t5701: add setup test to remove side-effect dependency

- **Author:** Junio C Hamano
- **Emails:** 3 | **Versions:** up to v5 | **In Git's history:** yes
- **Thread:** https://lore.kernel.org/git/xmqqa5aokxhk.fsf@gitster.g/

**Junio C Hamano**, 2025-02-14 ([email](https://lore.kernel.org/git/xmqqa5aokxhk.fsf@gitster.g/)):

```text
Up to this step, everything looked very good.
```

**Junio C Hamano**, 2025-02-14 ([email](https://lore.kernel.org/git/xmqq34ggkwnx.fsf@gitster.g/)):

```text
Shouldn't this be "git/1.8.3.1-Linux" or something to avoid SP?  The
capability list in protocol v1 is on a single line that is whitespace
separated (cf. connect.c:parse_feature_value()) without any escape
mechanism.

	Side note.  Does it pose a security hole, when we can set
	agent to any value?  I do not think so, as it controls what
	this end sends to the other.  If you are attacker in control
	of your own agent string to be sent to the other end, and
	use a string with a whitespace in it after "agent=" to claim
	that you support a capability you actually don't, that is
	not a new way to attack the other side available to you---you
	can write your own Git client to talk to the other side to
	send such a bogus capablity list anyway.

Patches 1 & 2 redacted non-printables and SP separately, because SP
is considered printable.  With this change you are allowing SP to be
passed without getting redacted?  I do not think it is a good idea
(see above).

While I'd prefer to keep the range the same as before, i.e. "any
printable ASCII characters except space", "33 <= x <= 126" may be
more readily recognisable that we are doing something unusual, as
"32 <= x <= 126" is fairly easily recognisable as "ASCII printable".

[… cut, see the email for the rest]
```

**Usman Akinyemi**, 2025-02-15 ([email](https://lore.kernel.org/git/CAPSxiM8t1TdvKwXuX1XZq_ms6WeJNBMMfhryY-x=835Z8zyHdQ@mail.gmail.com/)):

```text
Hi Junio,
Yeah, I almost missed this function. Thanks for pointing it out.
Thanks for this explanation.
Yeah, Noted. Thanks.
Thank you.
```

### 2025-03-10: drop "name-rev --stdin" support

- **Author:** Junio C Hamano
- **Emails:** 20 | **Versions:** up to v2 | **In Git's history:** yes
- **Thread:** https://lore.kernel.org/git/20250310231652.3742490-1-gitster@pobox.com/

**Commit message of the first version:**

```text
[Administrivia]
    Yes, yes, I know I shouldn't be playing with shiny new toys
    during the pre-release freeze time.  But just to show others who
    may still be doing so that the first patch in this series has
    already be written to avoid duplicated and conflicting work, I
    am sending them out.  I have no intention to push the topic
    further before the final.

During Git 2.40 timeframe, we deprecated "--stdin" option of the
"name-rev" command in preference to "--annotate-stdin", and removed
the mention of it from the documentation.

Let's prepare for Git 3.0 to stop supporting it.

The real motive of these patches is not really about that option but
```

**Eric Sunshine**, 2025-03-10 ([email](https://lore.kernel.org/git/CAPig+cTRNts9JO-17rfkmmwyTJojJSv-mS1kvxCJV+L2F2WgzA@mail.gmail.com/)):

```text
s/doulbe/double/
```

**Junio C Hamano**, 2025-03-11 ([email](https://lore.kernel.org/git/xmqq4izz4hte.fsf@gitster.g/)):

```text
Perhaps.  As 'seen' is pretty-much closed at this point and there is
nothing in flight that uses WITHOUT_ variant in there, v2 of this
series can just do without it, which may be simpler.

True, that is a good strategy for a transition that takes longer
time.
```

**Junio C Hamano**, 2025-03-11 ([email](https://lore.kernel.org/git/xmqqzfhr3384.fsf@gitster.g/)):

```text
Absolutely.  That's a great point.

Thanks.
```

**Patrick Steinhardt**, 2025-03-11 ([email](https://lore.kernel.org/git/Z9AzMaXMGq8BbENb@pks.im/)):

```text
I was wondering whether we should also #ifdef `transform_stdin` and its
single user to more closely reflect what we would have once the feature
is fully removed.

Patrick
```

**Patrick Steinhardt**, 2025-03-11 ([email](https://lore.kernel.org/git/Z9AzKoWLeOJ63j_E@pks.im/)):

```text
Do we maybe want to state that this can be removed once the next release
cycle is over? I find it to be a bit more actionable when stating hard
dates after which something can be dropped as it allows any drive-by
developers to act when they notice that Git v2.50 has been released
already.

Patrick
```

**Patrick Steinhardt**, 2025-03-12 ([email](https://lore.kernel.org/git/Z9ExMHf9CkcDwEt1@pks.im/)):

```text
The semicolon in ":;" threw me off a bit. Am I missing why we need it or
is it superfluous?

Hm, okay. It feels quite close to overthinking the whole deprecation
cycle around prerequisites as it's nothing that we tend to do very
often. But on the other hand the implementation is trivial enough, so I
don't mind it much.

Patrick
```

**Patrick Steinhardt**, 2025-03-12 ([email](https://lore.kernel.org/git/Z9ExM8cyOvVHHIjR@pks.im/)):

```text
Nit: the mechanism has already been introduced in the preceding commit.

Patrick
```

**Junio C Hamano**, 2025-03-13 ([email](https://lore.kernel.org/git/xmqqsenhrvns.fsf@gitster.g/)):

```text
The latter, of course -).

I agree that this has nothing to do with breaking changes at the Git
3.0 boundary.  We just did not have good documentation for lazy
prerequisites, and we just did not have any good support for marking
a prerequisite should no longer be used.  [1/6] is for the former,
and [2/6] is for the latter.

We can avoid the magic 125 by adding a new helper like test_removed_prereq
and do this instead, which may be cleaner and simpler to reason about.

Another alternative that may make writing tests even be less error
prone but a bit more verbose is to introduce test_unset_prereq and
be explicit about unsatisfied prerequisites.  The effect of the
resulting system becomes larger to include detecting misspelled
prerequisites, and removed prerequisites would be detected as a
natural fallout from the same mechanism.

As we have >50 prerequisites defined with test_set_prereq and we'd
need to add 50 calls to test_unset_prereq to mark them as "known but
not satisified on this platform" to differentiate them from the ones
that are misspelt or removed, if we go that route.  I am not sure if
that is worth it.  Certainly not in the short term, but for a longer
term, if people ever misspelt a prerequisite SYMLINKS as SYMLINK and
wasted time wondering why their tests didn't trigger, it might be
[… cut, see the email for the rest]
```

### 2025-04-02: t9811: avoid using pipes

- **Author:** wang-anthony03
- **Emails:** 1 | **Versions:** up to v1 | **In Git's history:** not found
- **Thread:** https://lore.kernel.org/git/20250402081545.94784-1-anthonywang03@icloud.com/

**Commit message of the first version:**

```text
wang-anthony03 (1):
  The exit code of the upstream in a pipe is suppressed thus we lose any
    exit codes of git commands that are piped. In order to ensure we
    pick up the exit code, we can write the output of the git command to
    a file, testing the exit codes of both the commands.

Signed-off-by: Anthony Wang <[email hidden]>
```

### 2025-04-05: t9811: avoid using pipes

- **Author:** Anthony Wang
- **Emails:** 30 | **Versions:** up to v7 | **In Git's history:** yes
- **Thread:** https://lore.kernel.org/git/20250405103718.25160-1-anthonywang03@icloud.com/

**Commit message of the first version:**

```text
The exit code of the upstream in a pipe is suppressed thus we lose any
exit codes of git commands that are piped. In order to ensure we
pick up the exit code, we can write the output of the git command to
a file, testing the exit codes of both the commands.

Signed-off-by: Anthony Wang <[email hidden]>
```

**Patrick Steinhardt**, 2025-04-07 ([email](https://lore.kernel.org/git/Z_OEAxJENE_mGkVa@pks.im/)):

```text
I was a bit puzzled why we use `grep` for the first invocation, but
`grep -q` for the other ones. It made me double check that there is no
surrounding shell that expects to read the output generated by that
line, but as far as I can see that is not the case. We might want to
drop them to avoid such confusion (and explain in the commit message why
we want to drop it).

While at it, you can also adapt all adapted calls of `grep` to instead
use `test_grep`. The benefit of that function is that it will provide
helpful debug output in case the test ever was to fail by printing
contents of the non-matching file.

Other than that the patch looks good to me, thanks!

Patrick
```

**Eric Sunshine**, 2025-04-07 ([email](https://lore.kernel.org/git/CAPig+cQ78ubvrEDtW0NKPSxtyv8-4GO8+Mxy0cjJKn2Cvwnxjw@mail.gmail.com/)):

```text
Missing sign-off.

Since process creation is so expensive on Microsoft Windows, folks on
that platform should also appreciate that this eliminates two git-tag
invocations. Nice.
```

**Eric Sunshine**, 2025-04-07 ([email](https://lore.kernel.org/git/CAPig+cQbMUQAHsx92QNLAvfkUKRFoVoWznhPQok0PN6HW3wxzQ@mail.gmail.com/)):

```text
Missing sign-off.

Rather than mentioning line 99 explicitly, it probably would be more
helpful to readers to say instead:

    ... the lack of `-q` on the "TAG_F1" `grep` implies...

For such a simple change, it probably would be more common on this
project to combine patches [2/3] (which drops `-q`) and [3/3] (which
replaces `grep` with `test_grep`), and to simply explain as a
side-note in the commit message of the combined patch why `-q` is
being dropped. However, it's also fairly subjective, and others may
feel differently, so keeping the changes as separate patches is also
valid.
```

**Karthik Nayak**, 2025-04-08 ([email](https://lore.kernel.org/git/CAOLa=ZQPgSNOAnhc8AHwzkgphz3RCF1YkPdC9LKPi8Hnhz4ijg@mail.gmail.com/)):

```text
Seems like the subject and message is combined together?

A quick check shows that there is a whitespace issue in this patch when
applied on top of master 9d22ac5122 (The third batch, 2025-04-07):

9d22ac51228304102deb62f30c3ecba6377e1237

--- 92f98eb326 Remove the pipe following the `git tag`, ensuring the
exit code is not hidden. Add explicit verification to check for
expected and unexpected tags, increasing specificity and
future-proofing a portion of the test.
t/t9811-git-p4-label-import.sh:100: indent with spaces.
+ git show-ref --verify refs/tags/TAG_F1_2 &&
t/t9811-git-p4-label-import.sh:101: indent with spaces.
+ test_must_fail git show-ref --verify refs/tags/TAG_F1_ONLY &&
A whitespace issue was found in one or more of the commits.
Run the following command to resolve whitespace issues:
git rebase --whitespace=fix @~1

Looks like this is the whitespace issue.
```

**Junio C Hamano**, 2025-04-08 ([email](https://lore.kernel.org/git/xmqqbjt6wdrk.fsf@gitster.g/)):

```text
"Improve" -> "improve".

I am not sure about "clarity", but I agree that the main thrust of
this change is no longer "avoid hiding exit status of git behind
pipe", but more about "use 'show-ref --verify' to validate the right
thing (meaning: grepping just for a string that could be a substring
is an unreliable test)".  Perhaps that is giving more clarity?
coverage to test negative outcome is "while at it", just like we
(incidentally) lost pipes that used to hide exit status, so I am not
sure if it deserves mention on the commit title.

    t9811: be more precise to check tag creation

    The tests grep tagnames they expect to exist from "git tag"
    output, which can be fooled by false positive if an unexpected
    tag whose name has the expected tagname as its substring.  Fix
    them by using "git show-ref --verify" instead.

    While we are at it, add a negative test to verify that a tag
    that is involved in earlier tests that is not supposed to appear
    in the result does indeed not appear in the resulting
    repository.

    Incidentally, this would also correct the problem the original
    had, which lost the exit status of "git tag" that was placed
[… cut, see the email for the rest]
```

**Eric Sunshine**, 2025-04-08 ([email](https://lore.kernel.org/git/CAPig+cSo2hPpA0DOn7Tr3pcYfN6jxyyo+n0Y0QetvKvNVoLqbA@mail.gmail.com/)):

```text
s/tagnames/tag names/ perhaps?

Yes, better and much more illuminating.

Do we still need the standalone `git tag` invocation above?

Similarly, it's not clear why there is a standalone `git tag`
invocation here. Does it buy us anything or am I missing something
obvious? The originating commit[*] doesn't explain its purpose.

[*] e71f6a53e2 (git p4: add test for tag import/export enabled via
config, 2012-05-11)
```

**Junio C Hamano**, 2025-04-09 ([email](https://lore.kernel.org/git/xmqqa58ptqd9.fsf@gitster.g/)):

```text
Excellent.

Is it?  I somehow thought that "git tag" is not what is being tested
by this script.  Rather, it assumed that "git tag" works perfectly
well, and validated what "git p4" left in the resulting repository
based on that assumption, i.e. "git tag" works perfectly well to
tell us what tags are in the repository.

It is true that "git tag" to list all available tags may fail, but
then catching that is outside the scope of this script no?  It is
even more so, since now we do not even depend on the correct
operation of "git tag" anymore to validate what "git p4" did---we
now use "show-ref --verify" for that, so we do not even care if "git
tag" segfaults in this part of the test, no?

Just like any real world problems, there unfortunately is no bright
red line between "yeah these are related enough and in the same spot
and it is better to clean up while we are at it" and "that is way
too much for this single topic" that can be described in a textbook.
A rule of thumb I personally use is to put me in the shoes of an
imaginary typical Git developer with moderate competence, who hasn't
seen or worked on a particular part of the system being updated.  If
I can easily imagine that the developer can clearly see a need for
clean up (in this case, "the part of the code only tests positive
results and forgets about negative check") while fixing something
[… cut, see the email for the rest]
```

**Anthony Wang**, 2025-04-09 ([email](https://lore.kernel.org/git/CAOSofofyfDpFqFzApwMnmYdFb4nk8DS7WwWmYKLPbe+okOE=Tw@mail.gmail.com/)):

```text
How does "t9811: be more precise to check importing of tags" sound?
The tags are created in the p4 repository, and what we care about is if
`git p4 sync --import-labels` correctly imports the labels from the p4
repository. Specifying tags instead of tag indicates that there are
multiple tags, which is the whole purpose of the test.

I see, that message does communicate the intentions of the changes
much better than I did. I will expand the message and write something
along the lines of what you have recommended.

The original intent of the patch was to expose the exit code of
`git tag`. By keeping the standalone `git tag` we are able to pick up
the exit code if there are any issues, such as if `git p4 sync
--import-labels` somehow breaks `git tag`. I believe this is the intent
of the standalone `git tag` in the section below, and as such, I added
it to the top section in order to test the `git tag` functionality, as we
removed the other `git tag` instances. However, I can understand
if it is unnecessary, and I will remove it.

Again, as we have removed the other `git tag` instances, it might
still have value to test the result of running the `git tag` command.

Thank you very much for the valuable feedback, it has been very
eye opening to see how you two approach patching code like this.
I wanted to bump one of my previous questions, as I am very
[… cut, see the email for the rest]
```

**Junio C Hamano**, 2025-04-15 ([email](https://lore.kernel.org/git/xmqqjz7lo4o4.fsf@gitster.g/)):

```text
The word "original" is misleading; perhaps phase it as "additional"
instead?

That is because not allowing to notice potential breakage by hiding
the exit status behind pipes is just as bad as falsely taking a
partial tagname match as success, and there is no reason to call one
"original" problem, implying the other problem(s) are different.

Other than that, looks excellent.

Thanks.
```

**Anthony Wang**, 2025-04-16 ([email](https://lore.kernel.org/git/CAOSofod9m7wHafP5=_tcMYW_oN9_icSmVX7rQioUkc_RC6pVYw@mail.gmail.com/)):

```text
Changed and resubmitted the patch. Thank you for the guidance on this
microproject, I appreciate the help as I am still new to open-source, and
I now understand the workflow and style of Git much better.
```

**Junio C Hamano**, 2025-04-18 ([email](https://lore.kernel.org/git/xmqqikn1bapz.fsf@gitster.g/)):

```text
With this we tightened the tests to insist that TAG_F1_ONLY does not
exist, but it seems that our CI tests at least on macos seems to
think that the tag should exist.

https://github.com/git/git/actions/runs/14526556144/job/40759116464#step:4:1944

And because of that, this third line which does not correspond to
any tests in the original makes the thing fail.

I think negative test was what I suggested, but I didn't know if
that particular tag used for the negative test should or should not
exist in the test at that point (I do not do Perforce, so I still do
not know the answer to that question; in any case, due to lack of p4
in my environment, my local testing did not catch this breakage).

Sorry about the confusion.

Let's add this on top.

-- >8 ---- >8 ---- >8 --
Subject: [PATCH] t9811: fix misconversion of test

The previous commit started to insist TAG_F1_ONLY to be missing,
which was not in the original.  Let's not to be overly eager in the
conversion.
[… cut, see the email for the rest]
```

**Junio C Hamano**, 2025-04-18 ([email](https://lore.kernel.org/git/xmqq34e5b2s2.fsf@gitster.g/)):

```text
Well, it turns out that it wasn't enough.

--- >8 ------ >8 ------ >8 ---
Subject: [PATCH] t9811: fix misconversion of test

The previous commit started to insist TAG_F1_ONLY to be missing,
which was not in the original.  Let's not to be overly eager in the
conversion.

Aso, the other hunk in the commit introduced shell syntax errors,
breaking the test to fail.  Fix it.

Signed-off-by: Junio C Hamano <[email hidden]>
---
 t/t9811-git-p4-label-import.sh | 3 +--
 1 file changed, 1 insertion(+), 2 deletions(-)
```

**Eric Sunshine**, 2025-04-18 ([email](https://lore.kernel.org/git/CAPig+cS79mpfStmBBN2a-PeQAwrgtbj6HJmmuv6C1QEDFcOUgw@mail.gmail.com/)):

```text
s/to be/be/

s/Aso/Also/
s/breaking/causing/
```

### 2025-04-07: t9811: avoid using pipes to expose exit codes

- **Author:** Junio C Hamano
- **Emails:** 3 | **Versions:** up to v2 | **In Git's history:** not found
- **Thread:** https://lore.kernel.org/git/xmqqo6x7nb2a.fsf@gitster.g/

**Junio C Hamano**, 2025-04-07 ([email](https://lore.kernel.org/git/xmqqo6x7nb2a.fsf@gitster.g/)):

```text
Sort of correct, but ...

Missing sign-off.

Think what these tests are trying to do.  After a "git p4 sync"
operation, they want to ensure that tags TAG_F1_1 and TAG_F1_2
exist?  Does the test want to see a tag "TAG_F1", or is it only that
the test is written in a so sloppy way that grepping for TAG_F1 will
be happy when any one of TAG_F1_1, TAG_F1_2 and TAG_F1_ONLY exists,
making its purpose of verifying that the tags are in the expected
state pretty much useless, and that is the reason why it needs to be
followed up with the two extra tests?

What is the desired state you want to ensure after "git p4 sync"
operation above?  I do not do "git p4", but you may know better than
I do, as you are the one who is patching this test file ;-)  I am
guessing that you want TAG_F1_1 and TAG_F1_2 to exist and you do not
want TAG_F1_ONLY to exist?

If so, instead of grepping around, we should be testing that in a
more direct way, perhaps with something like

	git show-ref --verify refs/tags/TAG_F1_1 &&
	git show-ref --verify refs/tags/TAG_F1_2 &&
	test_must_fail 	git show-ref --verify refs/tags/TAG_F1_ONLY &&
[… cut, see the email for the rest]
```

**Junio C Hamano**, 2025-04-07 ([email](https://lore.kernel.org/git/xmqqecy3lj0f.fsf@gitster.g/)):

```text
True, and in this case, I'd say this is better done as a single
patch to go directly to "show-ref --verify" that loses an extra
external command per tag to kill three birds with a single patch.
(1) lose the problem of pipe hiding the status, (2) clearly say
what is expected to exist and not to exist, and (3) futureproof
the test so that new tags with similar names (e.g. earlier steps
may be updated to start creating tag T_TAG_F1_1, and grep would
happily report a partial match with TAG_F1_1) will not make the
verification invalid.

Thanks.
```

**Anthony Wang**, 2025-04-07 ([email](https://lore.kernel.org/git/20250407212834.53183-1-anthonywang03@icloud.com/)):

```text
From: Anthony Wang <[email hidden]>

Would it be more correct to say that the shell only returns the exit code of the
last command in the pipeline? Then, by writing out the output of the git command
to a file, we can test the exit codes of both the commands? If not, I am not
quite sure what the additional nuance is in this case.

I see, it seems I didn't fully consider the goals of the test. It does
indeed seem like the test has some redundancies. If I am understanding
correctly, the test grepping for TAG_F1 is not even necessary, and it
seems like the tests for TAG_F1_1, TAG_F1_2 were added afterwards to
ensure that grep TAG_F1 was not passing when TAG_F1_ONLY existed. If
this is the case, would it be better to just remove the grep TAG_F1 test
and just keep the two tests for TAG_F1_1 and TAG_F1_2? This would
simplify the test and make it clearer that we are only interested in
the existence of those two tags.

Possibly, but I believe adding the test_must_fail check would be modifying
the original intent of the test, as it would pass even with the existence of
TAG_F1_ONLY. However, if we are only performing actions to cause TAG_F1_1
and TAG_F1_2 to exist, then it would be an issue if TAG_F1_ONLY existed.

My original plan was not to change any test coverage, and to only make small
changes following the goals of the microproject, but if you think it would
be beneficial to change the test to check for the absence of TAG_F1_ONLY,
[… cut, see the email for the rest]
```

### 2025-04-08: t9811: avoid using pipes to expose exit codes

- **Author:** Junio C Hamano
- **Emails:** 2 | **Versions:** up to v2 | **In Git's history:** not found
- **Thread:** https://lore.kernel.org/git/xmqqtt6zjyma.fsf@gitster.g/

**Junio C Hamano**, 2025-04-08 ([email](https://lore.kernel.org/git/xmqqtt6zjyma.fsf@gitster.g/)):

```text
I view it a bit differently.

Use of "grep" over the output of "git tag" is simply a sloppy
programming.  If the test wanted to verify "TAG_F1_1 exists", it
shouldn't have grepped for TAG_F1_1, because another tag T_TAG_F1_1
would produce a false positive hit if the earlier test gets updated.

Similarly, not verifying what should not exist is being sloppy.
People who come up with a new feature (in this case, "git p4 sync"
involving tags) tend to test positive effects to show how their
shiny new toy does things, and forgets to test lack of effects to
ensure that their shiny new toy does *not* do what they should not
do.

If the original test were written solidly and use of pipe hiding
exit code were the only problem it had, I would agree that making
minimum change should be preferrable, but the original test seems to
be so sloppy in this case.

Thanks.
```

**Anthony Wang**, 2025-04-08 ([email](https://lore.kernel.org/git/CAOSofofS311fMqnDpyFpUVC8vYcTcNy0EwKfvxfzEXWBGWvRkQ@mail.gmail.com/)):

```text
I see, I agree that the test is written just to check that the feature
does the intended thing, and not properly written as a tests. I will
make the changes and submit a new version.

To this point, I have a question about when to modify code when making
patches. My understanding is that we should try to only modify the code
neccesary to fix the bug, and not modify other parts of the code.
However, because in this case the test itself does not correctly test
for the intended behavior, we should modify because we are already
touching this piece of code. Is this correct? Would it then be desired
to check the rest of the tests in this file for further oversights and
correct them as well, or would that be overstepping boundaries? Sorry
for the questions, I just want to understand the best practices as well
as I can.

Thanks,
Anthony
```

### 2026-01-11: t5500-fetch-pack.sh: fix suppression of Git exit code in tests

- **Author:** Shreyansh Paliwal
- **Emails:** 7 | **Versions:** up to v1 | **In Git's history:** not found
- **Thread:** https://lore.kernel.org/git/xmqq8qe3pxvm.fsf@gitster.g/

**Commit message of the first version:**

```text
Hello,

While implementing the Avoid suppressing Git exit code in test scripts microproject for GSoC,
I tried to modify this test to remove this suppression. However, after making the changes
I ran the make test command to check, and the test #365 in which I made changes is failing.

Could someone please explain why this test might be failing after such a change,
is it something I am missing or is there something that makes this test not amendable directly?

P.S. Kindly ignore the commit message or format, this is only meant to discuss the failing test
before the actual commit.

Best,
Shreyansh

```

**Junio C Hamano**, 2026-01-11 ([email](https://lore.kernel.org/git/xmqq8qe3pxvm.fsf@gitster.g/)):

```text
It is unusual to take these to temporary files.  If you want to
reuse the value more than once, it is more common to take them in
variables.

The construct $(<file) is bashism, that does not work if your shell
is not bash, isn't it?  If you used a variable, e.g.,

	$(echo "object-format=$oid_algo" | packetize)

that would make the result more portable.

In any case, since the output of "echo" is sent to "| packetize",
the exit code of $(test_oid algo) would not affect the bigger
picture, and so would a failure from $(<oid_algo).  I am not sure if
this conversion has any value wrt to "suppression of exit code".  If
$(<oid_algo) construct fails to read the oid_algo file, the upstream
of "| packetize" may exit with non-zero code, but the downstream of
the pipe would hide it.

THe same comment applies to other two uses of $(<file) construct.
```

**Junio C Hamano**, 2026-01-12 ([email](https://lore.kernel.org/git/xmqqpl7fnetj.fsf@gitster.g/)):

```text
Yeah, I failed to realize that this is a(n unnecessarily) convoluted
use of command substitution inside HERE-DOC.  What mushroom were we
on when we originally wrote this crap, I have to wonder ;-)?

Thanks for spotting it.
```

**Patrick Steinhardt**, 2026-01-12 ([email](https://lore.kernel.org/git/aWSv8dlt32xg14e1@pks.im/)):

```text
There's no need for the echo at all as this can also be written as:

    packetize "object-format=$oid_algo"

Patrick
```

**Shreyansh Paliwal**, 2026-01-12 ([email](https://lore.kernel.org/git/20260112091151.309268-1-shreyanshpaliwalcmsmn@gmail.com/)):

```text
Yes, that would I believe avoid the pipe entirely and therefore
remove the exit-code suppression issue altogether.

Best,
Shreyansh
```

**Shreyansh Paliwal**, 2026-01-13 ([email](https://lore.kernel.org/git/20260113100145.436591-1-shreyanshpaliwalcmsmn@gmail.com/)):

```text
I tried using packetize directly inside the here-doc but it was throwing
the error,

	fatal: protocol error: bad line length character

this is probably because packetize is creating an extra newline in here-doc
which includes unnecessary extra bytes which is throwing off the v2 protocol,
and this is why I think echo was initially used there convolutedly.

I think a much better approach, is to use test-tool pkt-line pack,
which I believe handles the formatting issues internally,
thus making sure the requirements for the v2 protocol are followed.

Additionally, this solves the git exit code suppressing issue as well.

Below is the revised patch let me know what do you think.

Best,
Shreyansh

Signed-off-by: Shreyansh Paliwal <[email hidden]>
---
 t/t5500-fetch-pack.sh | 19 ++++++++++++-------
 1 file changed, 12 insertions(+), 7 deletions(-)
```

### 2026-01-13: t5500-fetch-pack.sh: fix suppression of Git exit code in tests

- **Author:** Shreyansh Paliwal
- **Emails:** 3 | **Versions:** up to v1 | **In Git's history:** yes
- **Thread:** https://lore.kernel.org/git/xmqqbjixljfg.fsf@gitster.g/

**Commit message of the first version:**

```text
The 'shallow since with commit graph and already-seen commit” test previously used a
convoluted here-doc that combined manual input construction with packetize, echo and
embedded Git commands. This structure hid failures from the git commands, as their
exit codes were suppressed inside echo command substitution and pipe upstream,
also making the test harder to follow.

The changes simplify and make the test more robust.

* Assign the results of Git commands to variables up front and chain them with &&,
so the test detects any failures immediately, avoiding any exit code suppression.

* Use test-tool pkt-line pack to construct the input and then pass it to git-upload
in a temp file, instead of relying on here-doc and manual packetization.
This avoids formatting issues and ensures correct v2 protocol guidelines.

```

**Junio C Hamano**, 2026-01-13 ([email](https://lore.kernel.org/git/xmqqbjixljfg.fsf@gitster.g/)):

```text
And more importantly, that is a tool specifically designed for this
kind of thing.  Very nicely spotted indeed.
```

**Shreyansh Paliwal**, 2026-01-16 ([email](https://lore.kernel.org/git/20260115212859.18913-1-shreyanshpaliwalcmsmn@gmail.com/)):

```text
Hi,

Please let me know if this needs any further changes or improvements, specially in
the commit message.

Best,
Shreyansh
```

### 2026-01-13: t0100: avoid suppressing git exit code

- **Author:** amisha
- **Emails:** 2 | **Versions:** up to v1 | **In Git's history:** not found
- **Thread:** https://lore.kernel.org/git/20260113180409.36683-1-amishhhaaaa@gmail.com/

**Commit message of the first version:**

```text
In t0100-previous.sh, the exit code of 'git cat-file' is suppressed by
piping it directly into grep. If git crashes, the test might not
notice.

Redirect the output of git to a temporary file 'actual' and grep
from that file instead. This ensures that the exit code of the
git command is properly checked.

Signed-off-by: amisha <[email hidden]>
```

**Pushkar Singh**, 2026-01-14 ([email](https://lore.kernel.org/git/CALE2CrQFZngj6_NDuf0S=_-nDrrf6b6r=C9jMyEVjwMqvh6J2w@mail.gmail.com/)):

```text
Hi Amisha,

Thanks for the patch. This makes sense, since piping into grep was indeed
suppressing the exit status of git cat-file.

One small style suggestion. Most Git tests use the helper instead of raw
grep, so this could be written as:

    git cat-file commit HEAD >actual &&
    test_grep "Merge branch 'other'" actual

This gives nicer diagnostics on failure and is consistent with other
tests.

Other than that, the approach looks good to me.

Thanks,
Pushkar
```

### 2026-01-20: t5500: simplify test implementation and fix git exit code suppression

- **Author:** Shreyansh Paliwal
- **Emails:** 2 | **Versions:** up to v2 | **In Git's history:** yes
- **Thread:** https://lore.kernel.org/git/xmqqikcw1bei.fsf@gitster.g/

**Commit message of the first version:**

```text
The 'shallow since with commit graph and already-seen commit”
test uses a convoluted here-doc that combines manual input
construction with packetize, echo and embedded Git commands.
This structure hides failures from the git commands,
as their exit codes are suppressed inside echo command
substitution and being on the upstream side of pipes.

Instead of using here-doc to construct the pack
protocol that is directly sent to the
'git upload-pack' command being tested,
capture the outputs of the git commands upfront
and use the 'test-tool pkt-line pack'
tool to construct the input in a temporary file,
and then feed it to the command.

```

**Junio C Hamano**, 2026-01-20 ([email](https://lore.kernel.org/git/xmqqikcw1bei.fsf@gitster.g/)):

```text
Very nicely written problem statement, but your line-wrap setting is
way too big.

Drop "previously".  The problem statement that describes the
status quo is written in the present tense.  I.e., "Now it is X,
which has problems Y and Z", not "It used to be X (before this
patch), which had problems Y and Z".

"and pipe upstream" -> ??? "and being on the upstream side of pipes"???

And then you tell somebody sitting in front of a keyboard to make
changes to the code to make it better.  I.e.,

    Instead of computing the pack protocol lines inside here-doc
    that is fed to the program being tested (i.e., 'git
    upload-pack'), use the "test-tool pkt-line pack" helper to
    prepare the input to the command in a file first, and then feed
    it to the command.  This has a few advantages:

     - It makes debugging of the pkt-lines that are fed to the
       command easier.

     - We no longer need to count number of bytes on each line
       ourselves; the tool does it for us.

[… cut, see the email for the rest]
```

### 2026-02-18: t: use test_seq -f and pipes in a few more places

- **Author:** Aaron Plattner
- **Emails:** 2 | **Versions:** up to v1 | **In Git's history:** yes
- **Thread:** https://lore.kernel.org/git/20260218181019.1705160-1-aplattner@nvidia.com/

**Commit message of the first version:**

```text
Several tests use a pattern that writes to a temporary file like this:

  printf "do something with %d\n" $(test_seq <count>) >tmpfile &&
  git do-something --stdin <tmpfile

Other tests use test_seq's -f parameter, but still write to a temporary file:

  test_seq -f "do something with %d" <count> >input &&
  git do-something --stdin <input

Simplify both of these patterns to

  test_seq -f "do something with %d" <count> |
  git do-something --stdin

```

**Junio C Hamano**, 2026-02-19 ([email](https://lore.kernel.org/git/xmqqbjhk7j8a.fsf@gitster.g/)):

```text
This side topic completely slipped my mind.  Thanks for following it
up.

Nice.

The original was doubly bad in that it did not even take advantage
of the fact that printf will iterate over its parameters, but now it
is nicely packaged up in a single "test_seq -f" invocation.

Everything after this patch gets applied follows this pattern, and
once the patch is written, this is not important enough to go back
and fix it, but I do not think it a bad idea to use a temporary file
in something like this.  If you were hacking on the "update-ref"
command and find this test breaking, the first thing you may want to
do is to rerun the test with "-i -v -d" options, chdir to the
$TRASH_DIRECTORY left by the failed test, inspect the "input" file
and then run "../../git-update-ref" under the debugger.  Not having
to type the input again while you are doing so would make your life
a bit easier.

Thanks.
```

### 2026-02-27: t3700: avoid suppressing git's exit code

- **Author:** Siddharth Shrimali
- **Emails:** 6 | **Versions:** up to v2 | **In Git's history:** yes
- **Thread:** https://lore.kernel.org/git/xmqqv7fiqcaj.fsf@gitster.g/

**Commit message of the first version:**

```text
When piping the output of git ls-files into grep, the exit code of
git ls-files is suppressed.

Avoid this by redirecting the output of git ls-files to a file and
then running grep on that file. This ensures that any crash in
git ls-files will be caught by the test suite.

Signed-off-by: Siddharth Shrimali <[email hidden]>
```

**Junio C Hamano**, 2026-02-27 ([email](https://lore.kernel.org/git/xmqqv7fiqcaj.fsf@gitster.g/)):

```text
A few things that I noticed.

 * If "git foo | grep bar" was expecting to hide exit code from
   "git" and check the output (e.g., "git diff --exit-code | grep foo"),
   a mechanical conversion "git diff --exit-code >out && grep foo out"
   would change the meaning of the test and break it.  I did not check
   if this patch has such an unintended breakage, though.

 * Many of them do this:

        > -	git ls-files foo | grep foo
        > +	git ls-files foo >actual &&
        > +	grep foo <actual

   or this

        > -	! ( git ls-files foo1 | grep foo1 )
        > +	git ls-files foo1 >actual &&
        > +	! grep foo1 actual

    in which we might consider using "test_grep" (and "test_grep !")
    to help the developer who wants to debug a breakage in ls-files
    by highlighting what is unexpected in the output in their broken
    version.

[… cut, see the email for the rest]
```

**Johannes Sixt**, 2026-02-28 ([email](https://lore.kernel.org/git/3c854150-2efc-4f5b-8a75-bb40808babd0@kdbg.org/)):

```text
Am 27.02.26 um 17:51 schrieb Siddharth Shrimali:

This doesn't help. The exit code of $( ) that is substituted into a
command is ignored, too. You must move the git invocation out of the
subshell.

Please keep the newline at the end of file.

-- Hannes
```

**Siddharth Shrimali**, 2026-02-28 ([email](https://lore.kernel.org/git/CAGWgyh8CnJSk53rXFcFgnM++6o1ZWTLnRzXhY4VwkNyY0-W+UQ@mail.gmail.com/)):

```text
Hi Hannes,

Thank you for the review!

It looks like our emails crossed paths; I sent out a v2 [1] just before
your comments arrived. In that version, I have addressed both of
your points:

1. Moved the git invocations out of the subshells and replaced
   the logic with 'test_grep !' to properly catch exit codes.
2. Restored the trailing newline at the end of the file.

[1] https://lore.kernel.org/git/[email hidden]/

Best regards,
Siddharth
```

**Junio C Hamano**, 2026-03-02 ([email](https://lore.kernel.org/git/xmqqh5qxzzzn.fsf@gitster.g/)):

```text
Counting the instances of these changes, there are too many hunks
that fall into this "Additionally" category to consider them "while
at it" changes.  In other words, this would want to become two
patches, one to break pipelines to expose the exit status of Git
that is upstream of a pipeline, and the other to use test_grep where
the original used grep.

The trailer block does not allow blanks inside it.  Remove the blank
line.

Wait.  What tree state is this patch meant to apply?  If you made a
botched change in an earlier attempt, your "v2" patch should *not*
be relative to the tree state _with_ that botched attempt.  It
should instead be a change relative to somewhere stable in my tree,
pretending as if your "v1" (which introduced an incomplete line to
this file, among possibly other changes) never happened.

So, I'd suggest a two-patch series that is:

 - refine your v1 to remove mistakes (like the "incomplete last
   line"; there might have been others but I do not remember),
   keeping your conversion to break pipelines, without changing
   "grep" to "test_grep".  Make it [PATCH v2 1/2].

 - turn "grep" you touched in [PATCH v2 1/2] above to use
[… cut, see the email for the rest]
```

### 2026-03-04: t3700: modernize and fix exit code suppression

- **Author:** Siddharth Shrimali
- **Emails:** 3 | **Versions:** up to v3 | **In Git's history:** yes
- **Thread:** https://lore.kernel.org/git/20260303204029.52952-1-r.siddharth.shrimali@gmail.com/

**Commit message of the first version:**

```text
This is the third version to modernize t3700 and ensure git's
exit codes are not suppressed in pipelines.

Changes in v3:
- Split the series into two distinct patches as suggested by Junio.
- Patch 1/2: Focuses strictly on breaking pipelines to expose git's
  exit status and simplifying 'wc -l' logic.
- Patch 2/2: Converts all remaining 'grep' and '! grep' calls to the
  modern 'test_grep' and 'test_grep !' helpers.
- Fixed trailer formatting in commit messages.

Siddharth Shrimali (2):
  t3700: avoid suppressing git's exit code
  t3700: use test_grep helper for better diagnostics

```

### 2026-03-04: t3310: avoid hiding failures from rev-parse in command substitutions

- **Author:** Francesco Paparatto
- **Emails:** 3 | **Versions:** up to v2 | **In Git's history:** yes
- **Thread:** https://lore.kernel.org/git/20260304121955.73794-1-francescopaparatto@gmail.com/

**Commit message of the first version:**

```text
Running `git` commands inside command substitutions like

    test "$(git rev-parse A)" = "$(git rev-parse B)"

can hide failures from the `git` invocations. Extract the
`rev-parse` calls into variables so failures are not ignored.

Suggested-by: Junio C Hamano <[email hidden]>
Signed-off-by: Francesco Paparatto <[email hidden]>
```

**Eric Sunshine**, 2026-03-04 ([email](https://lore.kernel.org/git/CAPig+cTHyB2sbBOELPb2=B5sU69OzSPU0JVn0p=2qMp=0=8vEg@mail.gmail.com/)):

```text
On Wed, Mar 4, 2026 at 7:20 AM Francesco Paparatto

Okay, surfacing failures of `git` invocations is a laudable goal. However...

...a failure exposed by `test` is not very developer-friendly since it
doesn't give any indication about what went wrong. Since the pre-merge
value of "y" (and also "z" in subsequent tests) is already in a file,
we can make the failure mode much more helpful by using `test_cmp
<expect> <actual>` which will show both the expected and actual values
when they don't match. Thus, the above transformation would be better
stated along these lines:

    git rev-parse refs/notes/m >actual &&
    test_cmp pre_merge_y actual

The same comment applies to other changes in this patch.

In this case we can do even better by taking advantage of
`test_cmp_rev`, which would allow you to express the above more simply
along these lines:

    test_cmp_rev refs/notes/m rev-parse refs/notes/w &&
    test_cmp_rev refs/notes/y NOTES_MERGE_PARTIAL^1 &&
    test_cmp_rev ! refs/notes/m NOTES_MERGE_PARTIAL^1 &&

[… cut, see the email for the rest]
```

### 2026-03-05: t3310: avoid hiding failures from rev-parse in command substitutions

- **Author:** Francesco Paparatto
- **Emails:** 11 | **Versions:** up to v4 | **In Git's history:** yes
- **Thread:** https://lore.kernel.org/git/xmqq5x7a3x9w.fsf@gitster.g/

**Commit message of the first version:**

```text
Running `git` commands inside command substitutions like

    test "$(git rev-parse A)" = "$(git rev-parse B)"

can hide failures from the `git` invocations and provide little
diagnostic information when `test` fails.

Use `test_cmp` when comparing against a stored expected value so
mismatches show both expected and actual output. Use `test_cmp_rev`
when comparing two revisions. These helpers produce clearer failure
output, making it easier to understand what went wrong.

Suggested-by: Eric Sunshine <[email hidden]>
Signed-off-by: Francesco Paparatto <[email hidden]>
```

**Junio C Hamano**, 2026-03-05 ([email](https://lore.kernel.org/git/xmqq5x7a3x9w.fsf@gitster.g/)):

```text
Hmph, did I suggest this?  I know Eric had comments on a previous
round, and the improvements in this patch seems to be influenced a
lot stronger by his input than whatever I may have said.

On top of what commit is this patch designed to apply?

Thanks.
```

**Junio C Hamano**, 2026-03-05 ([email](https://lore.kernel.org/git/xmqqv7f927x0.fsf@gitster.g/)):

```text
No.  The v1 and this one touch separate areas and can go
independently.  The thing I had trouble with was that this did not
apply to either on top of v1 (which by the way is already in 'next')
nor on top of 'master'.
```

**Junio C Hamano**, 2026-03-05 ([email](https://lore.kernel.org/git/xmqqqzpx27jt.fsf@gitster.g/)):

```text
Ah, sorry, no.  I was utterly confused.  Somehow I mixed two
unrelated patches on this same t3310 script.  What went to 'next'
was the other unrelated one, and I did not even take the v1 of this
topic.

I'll look at v3 now.

Sorry for the confusion, and thanks for helping.
```

**Eric Sunshine**, 2026-03-05 ([email](https://lore.kernel.org/git/CAPig+cTsYWVg0nrU7kMakOKQaqFSo=i_nZ=_YuCJK_hq5gdZPQ@mail.gmail.com/)):

```text
Indeed. The use of test_cmp and test_cmp_rev makes this version much
more developer-friendly than v1. Nice.

What Junio probably means is that you appear to have based v2 atop v1,
but instead you should squash v1 and v2 into a single patch, and send
that as v3 so that when the patch is finally accepted into his tree,
it will appear to have been perfect from the start (because v1 and v2
will only exist in the mailing list archive, not in the Git project
history).
```

**Francesco Paparatto**, 2026-03-05 ([email](https://lore.kernel.org/git/CAEaT9_-h2MEshMHoyoW9kWQgt_EfQJXcxWSn+cXTSL4mKME=5w@mail.gmail.com/)):

```text
Sorry about the Suggested-by line. I added it because of your earlier
comment here:

    https://public-inbox.org/git/[email hidden]/

but you're right that the concrete changes in this version were mostly
influenced by Eric's review, so I'll drop that trailer.

This patch is based on top of:

    b3ec5aec2367262f464a33d6eab7a9f49fd413f1
    ("t3310: replace test -f/-d with test_path_is_file/test_path_is_dir")

I'll reroll and send a v3 of the patch shortly.

Thanks,
Francesco
```

**Francesco Paparatto**, 2026-03-05 ([email](https://lore.kernel.org/git/CAEaT9__LELMsCVZoY57+JZ8S0AtcE4n=K2W-rqjJhz2UDPiUBA@mail.gmail.com/)):

```text
Sorry about that, and thanks for the clarification.

I've squashed the changes and rerolled the patch based on your
suggestions. I've just sent v3 to the list.

Thanks,
Francesco
```

**Eric Sunshine**, 2026-03-07 ([email](https://lore.kernel.org/git/CAPig+cQWCK48GJEnGX7bP6exu847WR8HU3Y8sna525w6NEhmmw@mail.gmail.com/)):

```text
On Thu, Mar 5, 2026 at 5:51 PM Francesco Paparatto

Thank you. This version looks much better and addresses my review
comments on the previous round. I do have one actionable
recommendation and one subjective comment, though...

Storing the output of git-rev-parse in a file only to read it back out
of that file a moment later is unnecessarily roundabout. It would
instead be cleaner to do it this way:

    oid=$(git rev-parse refs/notes/m) &&
    test_grep -q "$oid" output &&
    oid=$(git rev-parse NOTES_MERGE_PARTIAL^1) &&
    test_grep -q "$oid" output &&

Unlike this original in which git-rev-parse's exit code was lost due
to being embedded in the test_grep invocation, this rewrite is safe
because the exit code of git-rev-parse becomes the exit code of the
variable assignment, thus correctly aborts the test (due to the
&&-chain) if git-rev-parse fails.

This is purely subjective and you don't have to take the suggestion,
but although yours is a faithful rewrite (which is good), I probably
would have simplified this to:

[… cut, see the email for the rest]
```

**Francesco Paparatto**, 2026-03-07 ([email](https://lore.kernel.org/git/CAEaT9_9_F_kcPbTrisX_At6RANJ9MHCEGka6M=WRezTO+-3A-g@mail.gmail.com/)):

```text
Thanks for the review. Both suggestions make sense. I'll use the
variable assignment for the rev-parse cases and test_write_lines for
the foo/bar case. I will send v4 shortly.
```

**Eric Sunshine**, 2026-03-07 ([email](https://lore.kernel.org/git/CAPig+cTmRGBjV=yG4PvyyvFOgTZ0zK4GtkiO1xGSm1+OeM4ScQ@mail.gmail.com/)):

```text
On Sat, Mar 7, 2026 at 5:36 AM Francesco Paparatto

Thank you, this version (v4) looks good; it addresses all my review
comments. For what it's worth:

    Reviewed-by: Eric Sunshine <[email hidden]>
```

### 2026-03-07: t3310: avoid hiding failures from rev-parse in command substitutions

- **Author:** Junio C Hamano
- **Emails:** 1 | **Versions:** up to v4 | **In Git's history:** yes
- **Thread:** https://lore.kernel.org/git/xmqqecluuaar.fsf@gitster.g/

**Junio C Hamano**, 2026-03-07 ([email](https://lore.kernel.org/git/xmqqecluuaar.fsf@gitster.g/)):

```text
Yup, looking good.
```

### 2026-03-14: Unexpected exit code for --help with rev-parse --parseopt

- **Author:** brian m. carlson
- **Emails:** 27 | **Versions:** up to v3 | **In Git's history:** yes
- **Thread:** https://lore.kernel.org/git/20260315031447.GB926820@coredump.intra.peff.net/

**Commit message of the first version:**

```text
I use git rev-parse --parseopt to parse command-line options in various
script.  I've noticed that it exits 129 if the options are invalid,
which is fine, but that it also exits 129 if --help or -h are given,
which is not.

The standard philosophy is that if the user explicitly asked for help,
then help output should be printed to standard output (since that's what
the user asked for) and it should exit 0, since the program fulfilled
the user's request successfully.  If the help output is provided because
the user provided an invalid option or argument, then the output should
Go to standard error (since it's an error message) and the program
should exit unsuccessfully (since it did not fulfill the user's request
successfully).

Git gets the location of the output just fine, but currently there's no
```

**Jeff King**, 2026-03-14 ([email](https://lore.kernel.org/git/20260315031447.GB926820@coredump.intra.peff.net/)):

```text
I agree with this philosophy in general, but there's catch here with
"rev-parse --parseopt", because it's running as a separate program. It
needs to signal to the calling program that "-h" was seen, the program
should not proceed normally (because rev-parse already dumped help
output).

So if your proposal is to just exit with code 0 from rev-parse, I don't
think that works.

My first instinct is that it would have to exit with some other
well-known code, the callers would recognize that, and then exit
themselves (with code 0).

But there's a little more to the story. The output of --parseopt is meant
to be eval'd by the shell. And so when it works, we get a "set" command:

  $ git rev-parse --parseopt <input -- --output=foo
  set -- -o 'foo' --

And when there's an error, it dumps the usage text straight to stderr
and exits 129:

  $ git rev-parse --parseopt <input -- --foo
  error: unknown option `foo'
  usage: foo-cmd [<options>] <args>...
[… cut, see the email for the rest]
```

**Jeff King**, 2026-03-15 ([email](https://lore.kernel.org/git/20260315181628.GA953713@coredump.intra.peff.net/)):

```text
I would be perfectly happy to leave it as-is. The exit code _shouldn't_
matter anymore if the stdout result (with "exit 0") is being eval'd. So
in that case, maybe leaving it as-is might be the more conservative
choice, if the caller has somehow screwed up the eval and we want to
make sure they still exit.

-Peff
```

**brian m. carlson**, 2026-03-15 ([email](https://lore.kernel.org/git/abblhCBTgamxPOhD@fruit.crustytoothpaste.net/)):

```text
Yeah, I did some poking around, saw the heredoc, and came to the same
conclusion that this was a viable solution.  Since we both seem to agree
that this is a good solution and it also has the advantage of being
backward compatible (in that nobody has to change their code to get the
new behaviour[0]), this seems like the best option.

I can do that as well, even though I think that is actually
substantially more complicated than the first part.  I'll write up a
bunch of new tests for these cases in addition.

Thanks for a sober second opinion.

[0] As we all know, sometimes one has to use older systems and having
scripts break on older systems needlessly is quite inconvenient.
```

**Junio C Hamano**, 2026-03-16 ([email](https://lore.kernel.org/git/xmqqcy13mgdk.fsf@gitster.g/)):

```text
Has t1517 passed for you?

Queued directly on top of v2.53.0, I am seeing:

expecting success of 1517.169 ''git instaweb -h' outside a repository':
                test_expect_code 129 nongit git $cmd -h >usage &&
                test_grep "[Uu]sage: git $cmd " usage

test_expect_code: command exited with 0, we wanted 129 nongit git instaweb -h
not ok 169 - 'git instaweb -h' outside a repository
<<<<<
```

**Junio C Hamano**, 2026-03-17 ([email](https://lore.kernel.org/git/xmqqv7eul71y.fsf@gitster.g/)):

```text
Yes.

And if it turns out that old discussion was convincing enough, I'd
prefer to see us moving to --help/-h exiting with 0 eventually.  I
do not mind doing so at the Git 3.0 boundary, if an excuse to make
a big change is needed ;-)
```

**Jeff King**, 2026-03-17 ([email](https://lore.kernel.org/git/20260317145543.GA1828@coredump.intra.peff.net/)):

```text
Hmm. Is this just a matter of tweaking the tests, or is there something
bigger going on?

These tests are _expecting_ the 129 exit code from most commands. And
indeed, "git log -h" produces 129 for example. So it is not just shell
scripts using "rev-parse --parseopt" that do this, and those scripts are
(currently) consistent with the rest of Git.

You'd need something like this (untested) to hit the non-shell commands:
```

**Jeff King**, 2026-03-17 ([email](https://lore.kernel.org/git/20260317150759.GA9975@coredump.intra.peff.net/)):

```text
I dug around a little but couldn't find anything conclusive. The first
"129" goes back to 2007:

  https://lore.kernel.org/git/[email hidden]/

But there (and most spots where it is added) it is being used to show
options when we have an unknown option. So I _think_ what mostly
happened is that we show options in two different scenarios: on an
error, and when somebody asks for "-h". And we never differentiated the
two, and the latter just inherited the exit code for the former.

For example, when you look at ff43ec3e2d (parse-opt: create
parse_options_step., 2008-06-23), it introduces:

+       switch (parse_options_step(&ctx, options, usagestr)) {
+       case PARSE_OPT_HELP:
+               exit(129);

and only later did we add PARSE_OPT_ERROR to that switch statement. And
back then, PARSE_OPT_HELP came only from running usage_with_options().

But I couldn't find any discussion or intentional use of 129 for "-h"
output. I do suspect that there may still be some untangling to do. In
the earlier (again, untested) patch I showed, I put an exit(0) for that
PARSE_OPT_HELP case. But it may be that there's more surgery needed to
[… cut, see the email for the rest]
```

**brian m. carlson**, 2026-03-17 ([email](https://lore.kernel.org/git/ablCBkmOdoourCnO@fruit.crustytoothpaste.net/)):

```text
I thought the tests passed, but I may have neglected to run them on the
latest revision.  Go ahead and drop this for now and I'll send out a v2
either tonight or later this week.  My apologies.
```

**Jeff King**, 2026-03-17 ([email](https://lore.kernel.org/git/20260317184441.GA574291@coredump.intra.peff.net/)):

```text
I could not find anything convincing. :)

We should also apply our little grey cells and see if we can think of
any reason somebody would be unhappy with a change of exit code now. The
most I could come up with is a script like:

  #!/bin/sh
  git rev-list "$@" >tmp &&
  do_something <tmp

where you might imagine it is run as "foo.sh --objects HEAD" or
something. Right now, running:

  foo.sh -h

will bail when rev-list returns 129, but in the proposed world it would
keep going and run do_something. And you can further imagine a world
where the script then quietly produces the wrong answer, because
do_something thinks the rev-list output was empty (or actually it is
worse; it gets the help output here).

I think this is mostly a case of "if it hurts, don't do it". The "-h" is
not doing anything useful (the user does not even see the help text!),
and if the script wants to support a usage message, it should parse the
"-h" out separately.
[… cut, see the email for the rest]
```

**Junio C Hamano**, 2026-03-17 ([email](https://lore.kernel.org/git/xmqqikatj1nr.fsf@gitster.g/)):

```text
I 100% agree.  The message I earlier wrote (which contained the
mention of Git 3.0) lacked "even" before an "if".
```

**Jeff King**, 2026-03-17 ([email](https://lore.kernel.org/git/20260318012214.GC720335@coredump.intra.peff.net/)):

```text
Yeah, I'd venture to say that moving from 129 to 0 would be a strict
improvement for the cases you outlined.

Nah, I think everything I have seen points to treating this as a simple
improvement / fix that we can do in the regular way.

-Peff
```

**brian m. carlson**, 2026-03-18 ([email](https://lore.kernel.org/git/abnwxmoOw-ZLT858@fruit.crustytoothpaste.net/)):

```text
The only reason I can imagine intentionally using `-h` in a script is to
find out whether an option is supported.  For instance, I have this
alias:

    co = "!f() { if git checkout -h | grep -qs recurse-submodules; \
        then git checkout --recurse-submodules \"$@\"; \
        else git checkout \"$@\" && git sui; \
        fi; };f"

(`sui` is `submodule update --init`.)

In most cases, that's going to be upstream of a pipe, so unless you're
using `-o pipefail` (which is only in POSIX in POSIX 1003.1-2024), it's
going to succeed anyway.

I suppose one can also use it to generate a manual page, which manual
page generators do, but that seems silly when Git provides much better
ones unless you desperately need one in a different language for which
Git has translations but no manual page.

None of these seem like they're likely to care about the exit status and
I suspect that if they do, they are probably using `|| true` to ignore
the unexpected 129 exit code.

So I agree that there's unlikely to be any sort of backward
[… cut, see the email for the rest]
```

**Jeff King**, 2026-07-02 ([email](https://lore.kernel.org/git/20260702053724.GA3437623@coredump.intra.peff.net/)):

```text
The single-quotes in your inline perl will be interpreted as ending (and
restarting) the lazy-prereq snippet. So you actually get a bare:

  $SVN::Core::VERSION gt 1.1.0 or exit(42);

fed to perl (no quotes around 1.1.0). We sometimes catch these cases
automatically it results in an extra argument to test_expect_success,
etc. But here you are unlucky enough that it does not (and anyway, we do
not seem to have the same safety check for test_lazy_prereq; we'd just
ignore the extra arguments).

And of course being perl, it doesn't complain. I'm not sure how it is
interpreted, but I doubt the use of "gt" is right. My version of
SVN::Core is 1.14.5, which is (correctly) more than "1.1.0", but is
(incorrect) not more than "1.2.0".

I think the "gt" bug is inherited from lib-git-svn.sh (unless I'm just
holding it wrong), but the single-quote one is new (it happens at the
top-level in the original).

-Peff
```

**Jeff King**, 2026-07-02 ([email](https://lore.kernel.org/git/20260702083806.GA481298@coredump.intra.peff.net/)):

```text
Makes sense. We'd want to audit every spot that generates PARSE_OPT_HELP
and see if it should be PARSE_OPT_HELP_ERROR. I only see one spot
touched here:

That one makes sense. The other site that generates it is within
usage_with_options_internal(), which handles both asked-for "-h" and
unexpected errors, but still always returns PARSE_OPT_HELP.

Ah...it looks like you _do_ switch it in patch 4 (when the distinction
between the two starts to make a difference). I think it should be done
in this patch, though, since the point is generating the correct
HELP/HELP_ERROR here (even though it does not yet matter).

I wonder if we'd also want:
```

**Jeff King**, 2026-07-07 ([email](https://lore.kernel.org/git/20260708035930.GB41684@coredump.intra.peff.net/)):

```text
Thanks, I have no complaints on this version.

In the earlier thread I sketched out a hypothetical caller that might be
affected by the change, but beyond raw speculation, I don't think we
have any way of knowing how common such a thing is. So I'm inclined to
proceed and see if anybody screams during this development cycle.

-Peff
```

### 2026-03-16: t2203: avoid suppressing git status exit code

- **Author:** Jialong Wang
- **Emails:** 1 | **Versions:** up to v1 | **In Git's history:** yes
- **Thread:** https://lore.kernel.org/git/20260317011544.65952-1-jerrywang183@yahoo.com/

**Commit message of the first version:**

```text
When git status is piped into grep, the exit status of the Git
command is hidden by the pipeline. Capture the status output in a
temporary file first, and then filter it as needed, so that any
failure from git status is still noticed by the test suite.

Signed-off-by: Jialong Wang <[email hidden]>
```

### 2026-03-17: t2203: avoid suppressing git status exit code

- **Author:** Jialong Wang
- **Emails:** 2 | **Versions:** up to v1 | **In Git's history:** yes
- **Thread:** https://lore.kernel.org/git/xmqq7bral1q9.fsf@gitster.g/

**Commit message of the first version:**

```text
When git status is piped into grep, the exit status of the Git
command is hidden by the pipeline. Capture the status output in a
temporary file first, and then filter it as needed, so that any
failure from git status is still noticed by the test suite.

Signed-off-by: Jialong Wang <[email hidden]>
```

**Junio C Hamano**, 2026-03-17 ([email](https://lore.kernel.org/git/xmqq7bral1q9.fsf@gitster.g/)):

```text
We saw a patch <[email hidden]> that
looks similar, sent by you about 18 hours ago.

Please do *NOT* send an update without marking it as updating what
other patch it is replacing.  Turning "[PATCH]" to "[PATCH v2]" is a
minimum.  Explaining what changed below the three-dash line after
your sign-off would be a standard practice.  Sending the updated
patch as a reply to the original would also be a good idea.
```

### 2026-03-17: t2203: avoid suppressing git status exit code

- **Author:** Jialong Wang
- **Emails:** 1 | **Versions:** up to v1 | **In Git's history:** yes
- **Thread:** https://lore.kernel.org/git/177377552540.75212.11758229294443511273@yahoo.com/

**Jialong Wang**, 2026-03-17 ([email](https://lore.kernel.org/git/177377552540.75212.11758229294443511273@yahoo.com/)):

```text
Hi Junio,

Thanks, that was my mistake.

I resent it with the GSoC subject prefix, but I should have treated it
as a new version of the earlier patch, sent as [GSoC PATCH v2] in
reply to the original thread, with a short note about what changed.

I'll do that for future rerolls.

Thanks,
Jialong
```

### 2026-03-26: t8003: avoid suppressing git's exit code

- **Author:** Trieu Huynh
- **Emails:** 2 | **Versions:** up to v1 | **In Git's history:** yes
- **Thread:** https://lore.kernel.org/git/xmqq4im2sjnu.fsf@gitster.g/

**Commit message of the first version:**

```text
Update t8003-blame-corner-cases.sh to redirect git-blame output
to a temporary file instead of piping it directly to not hide
the exit code of git commands behind pipes, as a crash in git
might go unnoticed.

Signed-off-by: Trieu Huynh <[email hidden]>
```

**Junio C Hamano**, 2026-03-26 ([email](https://lore.kernel.org/git/xmqq4im2sjnu.fsf@gitster.g/)):

```text
I see nothing wrong in the proposed log message nor in the patch
text.  Nicely done.

Having said that, we could be a little bit more ambitious and make
this into a two-patch series, i.e.,

 [1/2] does this exact change + "grep -> test_grep"
 [2/2] modernises the style to remove blank lines at both ends of
       each test

 >  '
```

### 2026-03-28: Microproject: avoid suppressing git's exit code

- **Author:** Trieu Huynh
- **Emails:** 24 | **Versions:** up to v1 | **In Git's history:** yes
- **Thread:** https://lore.kernel.org/git/xmqqpl4nh3b3.fsf@gitster.g/

**Commit message of the first version:**

```text
Piping git command output directly to subsequent command (eg. grep)
hides the exit code of git behind the pipe.  A crash in git would go
unnoticed because the shell only sees grep's exit code.

This series extends the same fix to 16 more test files, following the
approach introduced in t8003 [1] (redirect output to a temporary file,
then use test_grep on that file).

Note: t2206 is a special case -- some tests cd into a subdirectory
that is itself a git repo and run 'git add .' on the whole working
tree.  To prevent the temporary file from being accidentally staged,
it is written as '../actual', outside the inner repo.

Related-to: https://lore.kernel.org/git/[email hidden]/T/#t
See-also: https://lore.kernel.org/git/[email hidden]/T/#t
```

**Junio C Hamano**, 2026-03-28 ([email](https://lore.kernel.org/git/xmqqpl4nh3b3.fsf@gitster.g/)):

```text
See also https://git.github.io/General-Microproject-Information/#:~:text=Only%20ONE%20quality%20focused%20microproject%20per%20applicant

Thanks.
```

**Trieu Huynh**, 2026-03-29 ([email](https://lore.kernel.org/git/ftwnrutdbvyf7phr4ad76agt2jvzgieqnxprvmoyw2vzwbhgqy@z4x2g2n3ft4r/)):

```text
Ack, I missed that point. Could you clarify how many patches or
files changed are considered appropriate for the microproject?

BRs,
```

**Tian Yuchen**, 2026-03-29 ([email](https://lore.kernel.org/git/3575e53a-a675-4e55-bc17-cce9cff1423f@gmail.com/)):

```text
The behavior of 'test_grep' is the opposite of what you might expect. It
does nothing when the input matches, and only reports an error when it
doesn't match. Therefore, 'actual' is empty here...

...and this test is bound to fail.

Regards, Yuchen
```

**Tian Yuchen**, 2026-03-30 ([email](https://lore.kernel.org/git/acce32dc-b7ef-4b28-a36f-8ab90ccdc825@gmail.com/)):

```text
What does this have to do with the title of this patch? There is no pipe
operator here, not even a single Git command. I suspect you wrote a
script to generate this series of patches. The commit messages are the
same for every patch.

As mentioned in the link provided by Junio, what matters in
microprojects is quality, not quantity. Are these patches meaningful in
and of themselves? Of course they are, but are they *necessary*? That’s
a matter of opinion. What really matters is that the Git community
evaluates your overall performance to determine whether you have the
ability to write code according to the code guidelines, test your own
work, and communicate with other developers — not how useful the patch
itself is.

Keep learning, and welcome to the Git community!

Regards, Yuchen
```

**Karthik Nayak**, 2026-03-30 ([email](https://lore.kernel.org/git/CAOLa=ZTqySjCZitN9-ZWxMuwTaOg1TR8hiLEohWVwp2=coSQtA@mail.gmail.com/)):

```text
Hello,

The microprojects are meant for contributors to get a hang of
contributing to the project. As such, we expect only a single file
change. This is also listed in the Guidelines [1].

Thanks

[1]: https://git.github.io/General-Microproject-Information/
```

**Junio C Hamano**, 2026-03-30 ([email](https://lore.kernel.org/git/xmqqbjg5fjls.fsf@gitster.g/)):

```text
The end product (i.e., a patch that could be applied to my tree) of
a microproject is not expected to have any value to improve the
project codebase.  The process has two objectives.  One is to help
new people experience the end-to-end process of sending their first
patch, getting it reviewed, engaging in a dialog with the reviewer
and communicating with others in the community, and polishing and
resubmitting the patch.  And the other is to help us see how well
each candidate can work with reviewers and others in the community.

The size of a microproject submission to allow us achieve the two
goals may ideally be one-liner change ;-) but it may be a bit too
hard to gauge the effectiveness of the candidate with such a small
patch, so in practice the lower bound would be a single file with a
few hunks, with two paragraphs in the proposed log message.

And we certainly do not need 16-patch series, each doing very
similar things and likely to be making similar mistakes at the same
time.  Interactions with reviewers on just one patch would be
sufficient for them to learn the community norm, and for us to gauge
how effective the canidate is, without doing the same or similar
exchanges for the other 15 patches.
```

**Trieu Huynh**, 2026-03-31 ([email](https://lore.kernel.org/git/fgbqroyrek47qqnzyeuhbijonj4y4h24kafwzs6z5om52lxflh@3on4ynvhgxf2/)):

```text
Hello, I appreciate all your kind comments. Thank you.
Drop this series here.

BRs,
```

### 2026-03-28: t8003: avoid suppressing git's exit code

- **Author:** Trieu Huynh
- **Emails:** 2 | **Versions:** up to v1 | **In Git's history:** yes
- **Thread:** https://lore.kernel.org/git/20260328132955.172262-1-vikingtc4@gmail.com/

**Commit message of the first version:**

```text
Update t8003-blame-corner-cases.sh to redirect git-blame output
to a temporary file instead of piping it directly to not hide
the exit code of git commands behind pipes, as a crash in git
might go unnoticed.

Signed-off-by: Trieu Huynh <[email hidden]>
```

### 2026-03-28: t6101: avoid suppressing git's exit code

- **Author:** Trieu Huynh
- **Emails:** 1 | **Versions:** up to v1 | **In Git's history:** yes
- **Thread:** https://lore.kernel.org/git/20260328135935.180646-1-vikingtc4@gmail.com/

**Commit message of the first version:**

```text
Update t6101-rev-parse-parents.sh to redirect git-rev-parse
output to a temporary file instead of piping it directly to
not hide the exit code of git commands behind pipes, as a
crash in git might go unnoticed.

Signed-off-by: Trieu Huynh <[email hidden]>
```

### 2026-07-01: rev-parse: exit 0 on --help

- **Author:** Junio C Hamano
- **Emails:** 9 | **Versions:** up to v2 | **In Git's history:** not found
- **Thread:** https://lore.kernel.org/git/xmqqcxx6mkjn.fsf@gitster.g/

**Junio C Hamano**, 2026-07-01 ([email](https://lore.kernel.org/git/xmqqcxx6mkjn.fsf@gitster.g/)):

```text
Hmph.

It is borderline for "yes, we all know it is obvious that things
should have worked this way from day one, we regret that it is not
the case, but it has been working differently and users' scripts all
have been working with the current behaviour, and it is likely that
they will all break".

Two big things that make it much less likely, saving grace, are that
this is only about "--help" (which is unlikely to be a part of
end-user script), and this makes the invocation succeed (if we were
changing from exit 0 to exit 129, we would be breaking tons more).

;-)
```

**Junio C Hamano**, 2026-07-01 ([email](https://lore.kernel.org/git/xmqq8q7umkcy.fsf@gitster.g/)):

```text
This corresponds to 42 in t/lib-git-svn.sh?  We can use any non-zero
value here, but just being curious.
```

**Junio C Hamano**, 2026-07-01 ([email](https://lore.kernel.org/git/xmqq4iiimk3v.fsf@gitster.g/)):

```text
Yuck, but ...

... it does its job ;-).
```

**Junio C Hamano**, 2026-07-01 ([email](https://lore.kernel.org/git/xmqqzf0al51j.fsf@gitster.g/)):

```text
If "have_prereq PERL" is not satisfied, SVN is not satisfied.

If NO_SVN_TESTS is an empty string (or unset), "test -n" fails, and
SVN is not satisfied.  Questionable---am I misreading this part of
the logic???

The perl script would not barf only if use SVN::* succeed and then
SVN::Core::VERSION is strictly better than '1.1.0'.  If not, i.e.,
libsvn-perl is not available, or its version is older, then we fail
with exit(42), and SVN is not satisfied.
```

**Jeff King**, 2026-07-02 ([email](https://lore.kernel.org/git/20260702084519.GB481298@coredump.intra.peff.net/)):

```text
My big concern is a script accidentally continuing when fed "--help" and
generating nonsense. But I think the eval magic explained in patch 3
makes that unlikely (any such caller was already kind-of broken).

The other issue I raised in the earlier round is that a script like:

  cat >git-foo <<\EOF
  #!/bin/sh
  git log --my-options "$@" >output || exit 1
  do_something <output
  EOF

when invoked as "git foo --help" will now call do_something with
nonsense input, rather than exiting from the "error" returned by
git-log. This only affects hacky little scripts like this that are not
otherwise parsing their own options, but sometimes those are the most
common. ;)

I'm not convinced there will be much fallout, but it is possible.

-Peff
```

**brian m. carlson**, 2026-07-02 ([email](https://lore.kernel.org/git/akZ6H84Tzzgu8L5W@fruit.crustytoothpaste.net/)):

```text
Correct.

I think that's reversed, yes.

Correct.  And yes, this came in from `t/lib-git-svn.sh`.  I'll probably
just simplify this to omit the version check since it's very unlikely
that anybody is using SVN 1.0 any more and, as Peff pointed out, this
doesn't actually work using a string comparison.
```

**Junio C Hamano**, 2026-07-03 ([email](https://lore.kernel.org/git/xmqq33xzize2.fsf@gitster.g/)):

```text
I happen to know ;-).

When you have more than two sequences of digits separated by dot,
like IP address 192.168.1.1, you are telling Perl to interpret the
sequence as a string, each byte of it is the number denoted by these
digits.  I believe this was invented primarily for IP addresses, but
it does not have to be just four digits.  To wit:

    $ perl -e 'print 65.66.67;'
    ABC
    $ perl -e 'print 65.66.67.68.69;'
    ABCDE

Of course, 65.66 is not AB, but a floating-point number that is
between integers 65 and 66:

    $ perl -e 'print 65.66;'
    65.66

True.
```

**Junio C Hamano**, 2026-07-03 ([email](https://lore.kernel.org/git/xmqqwlvbhkpz.fsf@gitster.g/)):

```text
Yeah, I agree that the above is a much more likely breakage scenario
than I imagined.

True.
```

**Jeff King**, 2026-07-04 ([email](https://lore.kernel.org/git/20260704044743.GA2255427@coredump.intra.peff.net/)):

```text
Ah, thanks. It is both exciting and horrifying that in 2026 I can still
learn new perl esoterica. :)

-Peff
```

### 2026-07-06: t1410-reflog.sh: avoid suppressing git's exit code in pipelines

- **Author:** Gatla Vishweshwar Reddy
- **Emails:** 4 | **Versions:** up to v3 | **In Git's history:** yes
- **Thread:** https://lore.kernel.org/git/xmqqechf8ryu.fsf@gitster.g/

**Commit message of the first version:**

```text
Piping git commands directly to wc -l suppresses the exit code of
git, hiding potential failures from the test suite. Capture the
output to a temporary file first, then count the lines separately
to preserve the exit code.

Signed-off-by: Gatla Vishweshwar Reddy <[email hidden]>
```

**Junio C Hamano**, 2026-07-06 ([email](https://lore.kernel.org/git/xmqqechf8ryu.fsf@gitster.g/)):

```text
If you _know_ output from certain command must be 5 lines, would it
make more sense to use test_stdout_line_count, perhaps like

	test_stdout_line_count = 5 git reflog

or something?

Can you explain the addition of these consecutive blank lines? The
same question applies to the blank lines at the end of the test in
the next hunk. I ask because formatting issues like this often
resemble unedited AI-generated code that hasn't been properly
cleaned up before submission.
```

### 2026-07-07: parse-options: add a separate case for help output on error

- **Author:** Junio C Hamano
- **Emails:** 3 | **Versions:** up to v3 | **In Git's history:** yes
- **Thread:** https://lore.kernel.org/git/xmqqmrw2xoet.fsf@gitster.g/

**Junio C Hamano**, 2026-07-07 ([email](https://lore.kernel.org/git/xmqqmrw2xoet.fsf@gitster.g/)):

```text
This part, IIUC, got updated from the previous round.  Looks
sensible.

And the above matches this part, of course.
```

**Junio C Hamano**, 2026-07-07 ([email](https://lore.kernel.org/git/xmqqldbmxo9y.fsf@gitster.g/)):

```text
Perfect.  This is stripped down because what this models after is
broken in the statement that this version does not copy, IIRC, which
may deserve to be stated here to help future readers.
```

**Junio C Hamano**, 2026-07-08 ([email](https://lore.kernel.org/git/xmqqzf01rznj.fsf@gitster.g/)):

```text
;-)  100% agreed on the issue of possible regressions.
```

### 2026-07-07: t1410-reflog.sh: avoid suppressing git's exit code in pipelines

- **Author:** Gatla Vishweshwar Reddy
- **Emails:** 3 | **Versions:** up to v4 | **In Git's history:** yes
- **Thread:** https://lore.kernel.org/git/xmqqh5maxne6.fsf@gitster.g/

**Commit message of the first version:**

```text
Piping git commands directly to wc -l suppresses the exit code of
git, hiding potential failures from the test suite. Use
test_stdout_line_count instead, which handles exit code preservation
internally while keeping the test logic clean and readable.

Signed-off-by: Gatla Vishweshwar Reddy <[email hidden]>
```

**Junio C Hamano**, 2026-07-07 ([email](https://lore.kernel.org/git/xmqqh5maxne6.fsf@gitster.g/)):

```text
The above descripotion looks reasonble.

By the way, Documentation/SubmittingPatches has this:

    Before sending another version, make sure you have answered
    meaningful review comments in the existing discussion.  Also
    give reviewers enough time to comment before sending another
    version.

Now, you no longer have new consecutive blank lines in the above,
but the above shares the same "what did the author meant to convey
with this blank line?" puzzlement.

The updated code somehow wanders around in many directions like a
drunken man.  Let's comment on each line.

This is "Does the reflog for HEAD have exactly 5 entries?" test.

As we already saw that HEAD_entry_count variable is exactly equal to
5, it is puzzling why we want to perform this computation again and
assign the result to the variable.

And then we check "Does the reflog for 'main' have exactly 5
entries?"

[… cut, see the email for the rest]
```

**Junio C Hamano**, 2026-07-08 ([email](https://lore.kernel.org/git/xmqqv7aprz8a.fsf@gitster.g/)):

```text
Correct.

Technically, the description is not telling any lies about the
solution, but the patch no longer does the caputuring or counting
itself at all.  Rather, it exclusively uses test_stdout_line_count,
which internally does the saving to a temporary and counting the
lines ;-)

The changes in the patch are mostly good, except for the loss of a
blank line that separates two test pieces in the last hunk (below).

Thanks.
```

### 2026-07-09: t1410-reflog.sh: avoid suppressing git's exit code in pipelines

- **Author:** Junio C Hamano
- **Emails:** 1 | **Versions:** up to v4 | **In Git's history:** yes
- **Thread:** https://lore.kernel.org/git/xmqqtsq8p18x.fsf@gitster.g/

**Junio C Hamano**, 2026-07-09 ([email](https://lore.kernel.org/git/xmqqtsq8p18x.fsf@gitster.g/)):

```text
This version looks good to me.

Will queue and mark the topic for 'next'.

Thanks.
```

### 2026-07-15: t7614: avoid hiding git's exit code in a pipe

- **Author:** Shlok Kulshreshtha
- **Emails:** 3 | **Versions:** up to v1 | **In Git's history:** yes
- **Thread:** https://lore.kernel.org/git/xmqq1pd4m4ea.fsf@gitster.g/

**Commit message of the first version:**

```text
The exit code of the upstream command in a pipe is ignored, so in

	git cat-file commit HEAD | sed -e "1,/^\$/d" >actual

a crash of "git cat-file" would go unnoticed: the exit code of the
pipeline is that of "sed", which happily succeeds on empty input. The
test would thus pass even though "git cat-file" failed.

Write the output of "git cat-file" to a file first and run "sed" on
that file, so that the exit codes of both commands are checked by the
&&-chain.

Signed-off-by: Shlok Kulshreshtha <[email hidden]>
```

**Junio C Hamano**, 2026-07-15 ([email](https://lore.kernel.org/git/xmqq1pd4m4ea.fsf@gitster.g/)):

```text
All look trivially correct.

Two clean-up possibilities that are clearly outside the scope of
this patch are

 * There is no need to backslash-quote the dollar sign.
   t7604-merge-custom-message.sh next door uses "1,/^$/d" just fine.

 * This "cat-file the commit object, and strip away the object
   header with sed" pattern appears quite often throughout the test
   suite.

   $ git grep -B1 -e 'sed -e "1,/^\\*$/d"' t/

   shows quite a few hits.  It might make sense to give them an easy
   to use helper script

	commit_body () {
		git cat-file commit "$1" >.commit &&
		sed -e "1,/^$/d" .commit &&
		rm -f .commit
	}

   or something like that.

[… cut, see the email for the rest]
```

**Shlok Kulshreshtha**, 2026-07-16 ([email](https://lore.kernel.org/git/20260716071254.14953-1-diy2903@gmail.com/)):

```text
Thanks for the review.

Agreed on keeping them out of this patch.  I'd like to take up the
commit_body() helper as a separate follow-up once this lands, and
convert the existing "cat-file ... | sed" call sites (including the
unnecessary backslash before the dollar sign) over to it.

Thanks,
Shlok
```

### 2026-10-14: t0410: use rev-parse to get the subtree OID

- **Author:** Dorine Tipo
- **Emails:** 10 | **Versions:** up to v2 | **In Git's history:** yes
- **Thread:** https://lore.kernel.org/git/xmqqcxtcqcfa.fsf@gitster.g/

**Commit message of the first version:**

```text
This series cleans up the 'rev-list stops traversal at missing and
promised tree' test in t0410:

 - Patch 1 replaces the 'git ls-tree | grep | head | cut' pipeline that
   finds the OID of a_dir with 'git rev-parse HEAD:a_dir'. The pipeline
   drops git's exit code, and its cut assumes a SHA-1 length, so it
   yields an abbreviated OID under SHA-256.

 - Patch 2 stores the output of 'git rev-parse' in variables before
   passing it to test_grep, so a failure in git stops the && chain.

I ran the full test suite with both SHA-1 and SHA-256, and it passes.

There are more places in t0410 that pass "$(git ...)" directly as an
argument. If this approach looks good, I'm happy to convert the rest
```

**Junio C Hamano**, 2026-10-14 ([email](https://lore.kernel.org/git/xmqqcxtcqcfa.fsf@gitster.g/)):

```text
[devil's advocate hat on]

That may avoid piping, but are they chekcing the same thing?  If
HEAD had a tree that sorts before a_dir due to a bug, the original
test would have used that tree instead of the tree of a_dir.  Later
tests may have noticed that the tree object is not what is expected
for a_dir and led to the discovery of such a bug.  The new test goes
directly to a_dir so it wouldn't catch such a bug.

[devil's advoicate hat off]

Arguably, the use of "head -1" in the original pipeline is
unnecessary as 'repo' prepared there only has a_dir/something and
nothing else, and if the extra tree that was added by a bug sorted
after a_dir, it would have hidden such a bug, instead of catching
it.  So in the sense, it would be better to assume that the tree
would be created in a shape that we expect and explicitly name the
directory we are interested in i.e., "HEAD:a_dir".

So, one thing we may want to add to the second paragraph of the
proposed log message is that the original assumed silently that the
first tree object in ls-tree output is the tree we are intrerested
in, without even validating what path the tree was stored at, and it
would be an improvement to name 'a_dir' explicitly in the test.
```

**Dorine Tipo**, 2026-10-15 ([email](https://lore.kernel.org/git/atD1oFyLb0k4oFWN@Stealth/)):

```text
Thank you, that makes sense. I'll add that to the second paragraph in v2.
I'll wait a little to see if any changes are needed on patch 2/2, then
send v2 with everything together.
```

**Laveesh Bansal**, 2026-11-14 ([email](https://lore.kernel.org/git/20261114203718.38000-1-laveeshb@laveeshbansal.com/)):

```text
Looks good to me. t0410 passes for me, also with sha256.

Reviewed-by: Laveesh Bansal <[email hidden]>
```

**Laveesh Bansal**, 2026-11-14 ([email](https://lore.kernel.org/git/20261114203854.38111-1-laveeshb@laveeshbansal.com/)):

```text
Looks good to me. t0410 passes for me too.

Reviewed-by: Laveesh Bansal <[email hidden]>
```

### 2026-10-18: t0001: avoid pipes in test scripts

- **Author:** Srujith A Poojary (via GitGitGadget)
- **Emails:** 13 | **Versions:** up to v4 | **In Git's history:** yes
- **Thread:** https://lore.kernel.org/git/pull.2260.git.1792299301663.gitgitgadget@gmail.com/

**Commit message of the first version:**

```text

Avoid piping output from git version directly into sed to ensure

that any command failure is properly caught by test scripts.

Signed-off-by: Srujith Poojary <[email hidden]>
```

**Usman Akinyemi**, 2026-10-21 ([email](https://lore.kernel.org/git/CAPSxiM-Kx1=s45W_cocO+wrcaTaH7qSdqAFBwqJ0rwFAB+k06Q@mail.gmail.com/)):

```text
We can put this in two lines, something like this:

               git version --build-options >build-options &&
               sed -ne "s/^default-ref-storage-format: //p"
build-options >expect &&

Thanks for the patch.
```

**Junio C Hamano**, 2026-10-22 ([email](https://lore.kernel.org/git/xmqqbj8lhcng.fsf@gitster.g/)):

```text
"Srujith A Poojary via GitGitGadget" <[email hidden]>

You do not want a blank line in the middle of a sentence.

Unnecessary indentation.  The only reason why you thought it was
needed was because the original was (wrongly) expressed as a single
pipeline.  Once that glitch is gone, anybody reading the resulting
code has no reason to think that this "sed" is associated stronger
to the previous "git version" than with the next "git rev-parse"
line.
```

**Srujith Poojary**, 2026-10-22 ([email](https://lore.kernel.org/git/CABh_KWhtBBKGn1RMQxqBLLpDh5hMEJwCe_2jCW=nru_wNYFQRg@mail.gmail.com/)):

```text
Hi Usman,

Thanks for the suggestion! I have updated the script to split the
command into two separate lines as recommended and resolved a trailing
whitespace issue.
I've submitted v2 of the patch to the mailing list via GitGitGadget.

Best regards,
Srujith

On Thu, Oct 22, 2026 at 4:20 PM Srujith A Poojary via GitGitGadget
```

**Srujith Poojary**, 2026-10-23 ([email](https://lore.kernel.org/git/CABh_KWhyZYaXa9Mtfu-XSW7k_KA1BnV31BjDev8wogUoHSjAfg@mail.gmail.com/)):

```text
Hi Junio,

Thanks for pointing that out! I've removed the extra indentation in v3
so the sed line aligns properly with the surrounding commands.

Best,
Srujith
```

**Srujith Poojary**, 2026-10-23 ([email](https://lore.kernel.org/git/CABh_KWjPyBGYg7sTAg5Y7ik=qkDQJCLRHFfCiOr5O+3=mCYBPg@mail.gmail.com/)):

```text
Hi,

I have submitted v3 of the t0001 patch to the mailing list.
Just a quick note on the CI: there is a single failure in win test
(5), but it is caused by t1051-large-conversion running out of memory
during a 5GB conversion test, which is unrelated to the t0001 changes.

The patch is ready for review.

Best regards,
Srujith

On Fri, Oct 23, 2026 at 10:43 AM Srujith A Poojary via GitGitGadget
```

**Patrick Steinhardt**, 2026-10-29 ([email](https://lore.kernel.org/git/auM4FazXNNwLzM3-@pks.im/)):

```text
Formatting of your commit message is off a bit with an empty line in
the middle of the sentence.

The changes look good to me though. Thanks!

Patrick
```

**Srujith Poojary**, 2026-10-29 ([email](https://lore.kernel.org/git/CABh_KWik1x+CjVoTAywGLEeURVWj7u_TmWMsAwnma4g18MMoUg@mail.gmail.com/)):

```text
Hi Patrick,

Thank you for reviewing! Good catch—I've removed the empty line in the
commit message and submitted the updated version.

Best regards,
Srujith
```

**Patrick Steinhardt**, 2026-10-30 ([email](https://lore.kernel.org/git/auRGDmW0R-Ipn-gT@pks.im/)):

```text
Thanks, this version looks good to me.

Patrick
```

**Srujith Poojary**, 2026-10-30 ([email](https://lore.kernel.org/git/CABh_KWgjkgbXhTcvTu6enOXcEDziJ4S5XZ7MMMkKLYqRxTE4xg@mail.gmail.com/)):

```text
Hi Patrick,

Thank you for the review and guidance throughout this patch!

Best regards,
Srujith
```

### 2026-10-21: t2104: avoid suppressing git's exit code

- **Author:** Cynthia Uche
- **Emails:** 4 | **Versions:** up to v1 | **In Git's history:** yes
- **Thread:** https://lore.kernel.org/git/20261021033723.5265-1-herroyalpriestess@gmail.com/

**Commit message of the first version:**

```text
The exit code of the upstream command in a pipeline is lost, so a
crash in 'git ls-files' would go unnoticed. Write the output to a
file and compare that instead.

Signed-off-by: Cynthia Uche <[email hidden]>
```

**Patrick Steinhardt**, 2026-10-21 ([email](https://lore.kernel.org/git/athxA6S50czDEUYj@pks.im/)):

```text
Makes sense, and the patch looks obviously good to me, too. Thanks!

Patrick
```

**Priestess**, 2026-10-22 ([email](https://lore.kernel.org/git/CAOcE0wLUZP+HG_X+C72U4vT4eYp=F9XK79aBdAiArYODxcYeAA@mail.gmail.com/)):

```text
Thanks for the review, Patrick.
```

**Junio C Hamano**, 2026-10-23 ([email](https://lore.kernel.org/git/xmqq8q3o7134.fsf@gitster.g/)):

```text
Thanks, both.  Queued.
```

### 2026-11-12: Microproject: t4150 exit-code fix, is this instance still free?

- **Author:** GEN-Z
- **Emails:** 1 | **Versions:** up to v1 | **In Git's history:** not found
- **Thread:** https://lore.kernel.org/git/CAOaM9kds7LPvMgHkQoOwg0r9AmQyn41TptJKZ9ZECOJfc1mWzA@mail.gmail.com/

**Commit message of the first version:**

```text
Hi,

I'm Aarambh Maan Shrestha, a 3rd-year B.Tech CSE (AI/ML) student at
SRM Institute of Science and Technology, India. I use Git daily, and
I've also re-implemented some of its plumbing (hashing, objects) in
Python as a learning project, so I'd like to apply to Git for GSoC
2027.

For my microproject I picked "Avoid suppressing git's exit code in
test scripts", the instance in t/t4150-am.sh, in the test 'am works
with multi-line in-body headers', where 'git cat-file commit HEAD' is
piped directly to grep (lines 1097-1098 on master). My plan is the
usual fix from t8003: redirect the output to a temporary file first
and use test_grep on it. I have the change ready locally and t4150
passes (87/87).
```

