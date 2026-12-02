# Microproject 3: every test file that needs a change

Scan date: **2 December 2026**. Forms:

- **A** = Git on the left of a pipe: `git log | grep x`
- **B** = Git inside `$( )` used in another command: `test "$(git config x)" = y`
- **C** = Git inside `$( )` in a heredoc (a block of text written into a file)

Each **Search** link opens a mailing list search for that test number.
Look at the results from 2025 and 2026: if you see a patch or an
"I'll work on this" email for the file, someone else has it.

Total files: **358**

| Group | Files |
|---|---|
| FREE | 289 |
| IN-REVIEW | 40 |
| OPEN-PR | 6 |
| FIXED-2026 | 9 |
| MARCH-SERIES | 14 |

## Free: nobody is working on these (as of 2 Dec 2026) (289 files)

Sorted from fewest problem lines to most.

| # | File | A | B | C | Total | Search |
|---|---|---|---|---|---|---|
| 1 | `t0003-attributes.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t0003) |
| 2 | `t0014-alias.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t0014) |
| 3 | `t0210-trace2-normal.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t0210) |
| 4 | `t0211-trace2-perf.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t0211) |
| 5 | `t0212-trace2-event.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t0212) |
| 6 | `t0600-reffiles-backend.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t0600) |
| 7 | `t0611-reftable-httpd.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t0611) |
| 8 | `t0612-reftable-jgit-compatibility.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t0612) |
| 9 | `t0614-reftable-fsck.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t0614) |
| 10 | `t1000-read-tree-m-3way.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t1000) |
| 11 | `t1011-read-tree-sparse-checkout.sh` | 0 | 0 | 1 | 1 | [search](https://lore.kernel.org/git/?q=t1011) |
| 12 | `t1050-large.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t1050) |
| 13 | `t1051-large-conversion.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t1051) |
| 14 | `t1092-sparse-checkout-compatibility.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t1092) |
| 15 | `t1402-check-ref-format.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t1402) |
| 16 | `t1408-packed-refs.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t1408) |
| 17 | `t1419-exclude-refs.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t1419) |
| 18 | `t1423-ref-backend.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t1423) |
| 19 | `t1511-rev-parse-caret.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t1511) |
| 20 | `t1513-rev-parse-prefix.sh` | 0 | 0 | 1 | 1 | [search](https://lore.kernel.org/git/?q=t1513) |
| 21 | `t1515-rev-parse-outside-repo.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t1515) |
| 22 | `t1517-outside-repo.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t1517) |
| 23 | `t2002-checkout-cache-u.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t2002) |
| 24 | `t2012-checkout-last.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t2012) |
| 25 | `t2018-checkout-branch.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t2018) |
| 26 | `t2102-update-index-symlinks.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t2102) |
| 27 | `t2201-add-update-typechange.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t2201) |
| 28 | `t3040-subprojects-basic.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t3040) |
| 29 | `t3309-notes-merge-auto-resolve.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t3309) |
| 30 | `t3310-notes-merge-manual-resolve.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t3310) |
| 31 | `t3407-rebase-abort.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t3407) |
| 32 | `t3425-rebase-topology-merges.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t3425) |
| 33 | `t3427-rebase-subtree.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t3427) |
| 34 | `t3436-rebase-more-options.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t3436) |
| 35 | `t3600-rm.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t3600) |
| 36 | `t3702-add-edit.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t3702) |
| 37 | `t3910-mac-os-precompose.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t3910) |
| 38 | `t4000-diff-format.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t4000) |
| 39 | `t4008-diff-break-rewrite.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t4008) |
| 40 | `t4011-diff-symlink.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t4011) |
| 41 | `t4012-diff-binary.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t4012) |
| 42 | `t4017-diff-retval.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t4017) |
| 43 | `t4025-hunk-header.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t4025) |
| 44 | `t4030-diff-textconv.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t4030) |
| 45 | `t4032-diff-inter-hunk-context.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t4032) |
| 46 | `t4035-diff-quiet.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t4035) |
| 47 | `t4041-diff-submodule-option.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t4041) |
| 48 | `t4044-diff-index-unique-abbrev.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t4044) |
| 49 | `t4052-stat-output.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t4052) |
| 50 | `t4064-diff-oidfind.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t4064) |
| 51 | `t4118-apply-empty-context.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t4118) |
| 52 | `t4120-apply-popt.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t4120) |
| 53 | `t4126-apply-empty.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t4126) |
| 54 | `t4201-shortlog.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t4201) |
| 55 | `t4211-line-log.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t4211) |
| 56 | `t4213-log-tabexpand.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t4213) |
| 57 | `t5316-pack-delta-depth.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t5316) |
| 58 | `t5323-pack-redundant.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t5323) |
| 59 | `t5334-incremental-multi-pack-index.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t5334) |
| 60 | `t5335-compact-multi-pack-index.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t5335) |
| 61 | `t5400-send-pack.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t5400) |
| 62 | `t5409-colorize-remote-messages.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t5409) |
| 63 | `t5501-fetch-push-alternates.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t5501) |
| 64 | `t5506-remote-groups.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t5506) |
| 65 | `t5513-fetch-track.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t5513) |
| 66 | `t5515-fetch-merge-logic.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t5515) |
| 67 | `t5531-deep-submodule-push.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t5531) |
| 68 | `t5538-push-shallow.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t5538) |
| 69 | `t5548-push-porcelain.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t5548) |
| 70 | `t5572-pull-submodule.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t5572) |
| 71 | `t5580-unc-paths.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t5580) |
| 72 | `t5801-remote-helpers.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t5801) |
| 73 | `t6001-rev-list-graft.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t6001) |
| 74 | `t6014-rev-list-all.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t6014) |
| 75 | `t6115-rev-list-du.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t6115) |
| 76 | `t6130-pathspec-noglob.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t6130) |
| 77 | `t6402-merge-rename.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t6402) |
| 78 | `t6412-merge-large-rename.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t6412) |
| 79 | `t6419-merge-ignorecase.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t6419) |
| 80 | `t7060-wtstatus.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t7060) |
| 81 | `t7424-submodule-mixed-ref-formats.sh` | 0 | 0 | 1 | 1 | [search](https://lore.kernel.org/git/?q=t7424) |
| 82 | `t7502-commit-porcelain.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t7502) |
| 83 | `t8008-blame-formats.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t8008) |
| 84 | `t9110-git-svn-use-svm-props.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t9110) |
| 85 | `t9134-git-svn-ignore-paths.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t9134) |
| 86 | `t9145-git-svn-master-branch.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t9145) |
| 87 | `t9147-git-svn-include-paths.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t9147) |
| 88 | `t9150-svk-mergetickets.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t9150) |
| 89 | `t9165-git-svn-fetch-merge-branch-of-branch.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t9165) |
| 90 | `t9166-git-svn-fetch-merge-branch-of-branch2.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t9166) |
| 91 | `t9351-fast-export-anonymize.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t9351) |
| 92 | `t9501-gitweb-standalone-http-status.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t9501) |
| 93 | `t9800-git-p4-basic.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t9800) |
| 94 | `t9811-git-p4-label-import.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t9811) |
| 95 | `t9832-unshelve.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t9832) |
| 96 | `t9835-git-p4-metadata-encoding-python2.sh` | 0 | 0 | 1 | 1 | [search](https://lore.kernel.org/git/?q=t9835) |
| 97 | `t9836-git-p4-metadata-encoding-python3.sh` | 0 | 0 | 1 | 1 | [search](https://lore.kernel.org/git/?q=t9836) |
| 98 | `t1001-read-tree-m-2way.sh` | 0 | 2 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t1001) |
| 99 | `t1012-read-tree-df.sh` | 1 | 1 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t1012) |
| 100 | `t1301-shared-repo.sh` | 0 | 2 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t1301) |
| 101 | `t1500-rev-parse.sh` | 0 | 2 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t1500) |
| 102 | `t1900-repo-info.sh` | 0 | 2 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t1900) |
| 103 | `t2103-update-index-ignore-missing.sh` | 0 | 2 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t2103) |
| 104 | `t3211-peel-ref.sh` | 0 | 2 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t3211) |
| 105 | `t3304-notes-mixed.sh` | 2 | 0 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t3304) |
| 106 | `t3305-notes-fanout.sh` | 2 | 0 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t3305) |
| 107 | `t3402-rebase-merge.sh` | 0 | 2 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t3402) |
| 108 | `t3432-rebase-fast-forward.sh` | 0 | 2 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t3432) |
| 109 | `t3507-cherry-pick-conflict.sh` | 0 | 2 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t3507) |
| 110 | `t3508-cherry-pick-many-commits.sh` | 1 | 1 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t3508) |
| 111 | `t3511-cherry-pick-x.sh` | 0 | 2 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t3511) |
| 112 | `t3650-replay-basics.sh` | 1 | 0 | 1 | 2 | [search](https://lore.kernel.org/git/?q=t3650) |
| 113 | `t3705-add-sparse-checkout.sh` | 2 | 0 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t3705) |
| 114 | `t3901-i18n-patch.sh` | 2 | 0 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t3901) |
| 115 | `t4001-diff-rename.sh` | 1 | 1 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t4001) |
| 116 | `t4002-diff-basic.sh` | 2 | 0 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t4002) |
| 117 | `t4013-diff-various.sh` | 2 | 0 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t4013) |
| 118 | `t4018-diff-funcname.sh` | 0 | 2 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t4018) |
| 119 | `t4019-diff-wserror.sh` | 1 | 1 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t4019) |
| 120 | `t4038-diff-combined.sh` | 2 | 0 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t4038) |
| 121 | `t4053-diff-no-index.sh` | 0 | 0 | 2 | 2 | [search](https://lore.kernel.org/git/?q=t4053) |
| 122 | `t5301-sliding-window.sh` | 0 | 2 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t5301) |
| 123 | `t5320-delta-islands.sh` | 1 | 1 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t5320) |
| 124 | `t5504-fetch-receive-strict.sh` | 2 | 0 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t5504) |
| 125 | `t5512-ls-remote.sh` | 1 | 1 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t5512) |
| 126 | `t5514-fetch-multiple.sh` | 0 | 2 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t5514) |
| 127 | `t5530-upload-pack-error.sh` | 0 | 2 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t5530) |
| 128 | `t5540-http-push-webdav.sh` | 0 | 2 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t5540) |
| 129 | `t5571-pre-push-hook.sh` | 0 | 0 | 2 | 2 | [search](https://lore.kernel.org/git/?q=t5571) |
| 130 | `t5583-push-branches.sh` | 0 | 0 | 2 | 2 | [search](https://lore.kernel.org/git/?q=t5583) |
| 131 | `t5601-clone.sh` | 0 | 2 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t5601) |
| 132 | `t6000-rev-list-misc.sh` | 1 | 0 | 1 | 2 | [search](https://lore.kernel.org/git/?q=t6000) |
| 133 | `t6004-rev-list-path-optim.sh` | 0 | 2 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t6004) |
| 134 | `t6007-rev-list-cherry-pick-file.sh` | 0 | 2 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t6007) |
| 135 | `t6013-rev-list-reverse-parents.sh` | 2 | 0 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t6013) |
| 136 | `t6111-rev-list-treesame.sh` | 2 | 0 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t6111) |
| 137 | `t6301-for-each-ref-errors.sh` | 1 | 1 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t6301) |
| 138 | `t6416-recursive-corner-cases.sh` | 1 | 1 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t6416) |
| 139 | `t6424-merge-unrelated-index-changes.sh` | 1 | 1 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t6424) |
| 140 | `t7006-pager.sh` | 1 | 1 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t7006) |
| 141 | `t7012-skip-worktree-writing.sh` | 0 | 2 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t7012) |
| 142 | `t7031-verify-tag-signed-ssh.sh` | 0 | 0 | 2 | 2 | [search](https://lore.kernel.org/git/?q=t7031) |
| 143 | `t7300-clean.sh` | 2 | 0 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t7300) |
| 144 | `t7501-commit-basic-functionality.sh` | 0 | 2 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t7501) |
| 145 | `t7513-interpret-trailers.sh` | 0 | 2 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t7513) |
| 146 | `t7600-merge.sh` | 0 | 0 | 2 | 2 | [search](https://lore.kernel.org/git/?q=t7600) |
| 147 | `t7602-merge-octopus-many.sh` | 0 | 2 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t7602) |
| 148 | `t8011-blame-split-file.sh` | 0 | 0 | 2 | 2 | [search](https://lore.kernel.org/git/?q=t8011) |
| 149 | `t9132-git-svn-broken-symlink.sh` | 0 | 2 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t9132) |
| 150 | `t9138-git-svn-authors-prog.sh` | 2 | 0 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t9138) |
| 151 | `t9146-git-svn-empty-dirs.sh` | 1 | 1 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t9146) |
| 152 | `t9163-git-svn-reset-clears-caches.sh` | 0 | 2 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t9163) |
| 153 | `t9169-git-svn-dcommit-crlf.sh` | 2 | 0 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t9169) |
| 154 | `t9402-git-cvsserver-refs.sh` | 1 | 1 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t9402) |
| 155 | `t0095-bloom.sh` | 0 | 3 | 0 | 3 | [search](https://lore.kernel.org/git/?q=t0095) |
| 156 | `t0610-reftable-basics.sh` | 0 | 2 | 1 | 3 | [search](https://lore.kernel.org/git/?q=t0610) |
| 157 | `t2027-checkout-track.sh` | 0 | 3 | 0 | 3 | [search](https://lore.kernel.org/git/?q=t2027) |
| 158 | `t2200-add-update.sh` | 2 | 1 | 0 | 3 | [search](https://lore.kernel.org/git/?q=t2200) |
| 159 | `t3406-rebase-message.sh` | 0 | 0 | 3 | 3 | [search](https://lore.kernel.org/git/?q=t3406) |
| 160 | `t3415-rebase-autosquash.sh` | 0 | 3 | 0 | 3 | [search](https://lore.kernel.org/git/?q=t3415) |
| 161 | `t3900-i18n-commit.sh` | 1 | 2 | 0 | 3 | [search](https://lore.kernel.org/git/?q=t3900) |
| 162 | `t4045-diff-relative.sh` | 0 | 3 | 0 | 3 | [search](https://lore.kernel.org/git/?q=t4045) |
| 163 | `t4103-apply-binary.sh` | 0 | 3 | 0 | 3 | [search](https://lore.kernel.org/git/?q=t4103) |
| 164 | `t4116-apply-reverse.sh` | 3 | 0 | 0 | 3 | [search](https://lore.kernel.org/git/?q=t4116) |
| 165 | `t4204-patch-id.sh` | 0 | 3 | 0 | 3 | [search](https://lore.kernel.org/git/?q=t4204) |
| 166 | `t5310-pack-bitmaps.sh` | 2 | 1 | 0 | 3 | [search](https://lore.kernel.org/git/?q=t5310) |
| 167 | `t5319-multi-pack-index.sh` | 1 | 2 | 0 | 3 | [search](https://lore.kernel.org/git/?q=t5319) |
| 168 | `t5331-pack-objects-stdin.sh` | 0 | 3 | 0 | 3 | [search](https://lore.kernel.org/git/?q=t5331) |
| 169 | `t5410-receive-pack.sh` | 0 | 3 | 0 | 3 | [search](https://lore.kernel.org/git/?q=t5410) |
| 170 | `t5526-fetch-submodules.sh` | 1 | 2 | 0 | 3 | [search](https://lore.kernel.org/git/?q=t5526) |
| 171 | `t6406-merge-attr.sh` | 3 | 0 | 0 | 3 | [search](https://lore.kernel.org/git/?q=t6406) |
| 172 | `t6407-merge-binary.sh` | 3 | 0 | 0 | 3 | [search](https://lore.kernel.org/git/?q=t6407) |
| 173 | `t7002-mv-sparse-checkout.sh` | 3 | 0 | 0 | 3 | [search](https://lore.kernel.org/git/?q=t7002) |
| 174 | `t7509-commit-authorship.sh` | 1 | 2 | 0 | 3 | [search](https://lore.kernel.org/git/?q=t7509) |
| 175 | `t7701-repack-unpack-unreachable.sh` | 0 | 3 | 0 | 3 | [search](https://lore.kernel.org/git/?q=t7701) |
| 176 | `t9103-git-svn-tracked-directory-removed.sh` | 0 | 3 | 0 | 3 | [search](https://lore.kernel.org/git/?q=t9103) |
| 177 | `t9114-git-svn-dcommit-merge.sh` | 0 | 3 | 0 | 3 | [search](https://lore.kernel.org/git/?q=t9114) |
| 178 | `t9129-git-svn-i18n-commitencoding.sh` | 2 | 1 | 0 | 3 | [search](https://lore.kernel.org/git/?q=t9129) |
| 179 | `t9130-git-svn-authors-file.sh` | 1 | 2 | 0 | 3 | [search](https://lore.kernel.org/git/?q=t9130) |
| 180 | `t9903-bash-prompt.sh` | 0 | 3 | 0 | 3 | [search](https://lore.kernel.org/git/?q=t9903) |
| 181 | `t0050-filesystem.sh` | 0 | 4 | 0 | 4 | [search](https://lore.kernel.org/git/?q=t0050) |
| 182 | `t1091-sparse-checkout-builtin.sh` | 0 | 1 | 3 | 4 | [search](https://lore.kernel.org/git/?q=t1091) |
| 183 | `t1512-rev-parse-disambiguation.sh` | 0 | 4 | 0 | 4 | [search](https://lore.kernel.org/git/?q=t1512) |
| 184 | `t2010-checkout-ambiguous.sh` | 0 | 4 | 0 | 4 | [search](https://lore.kernel.org/git/?q=t2010) |
| 185 | `t3201-branch-contains.sh` | 0 | 1 | 3 | 4 | [search](https://lore.kernel.org/git/?q=t3201) |
| 186 | `t3301-notes.sh` | 4 | 0 | 0 | 4 | [search](https://lore.kernel.org/git/?q=t3301) |
| 187 | `t3303-notes-subtrees.sh` | 4 | 0 | 0 | 4 | [search](https://lore.kernel.org/git/?q=t3303) |
| 188 | `t3403-rebase-skip.sh` | 0 | 4 | 0 | 4 | [search](https://lore.kernel.org/git/?q=t3403) |
| 189 | `t3423-rebase-reword.sh` | 0 | 4 | 0 | 4 | [search](https://lore.kernel.org/git/?q=t3423) |
| 190 | `t3500-cherry.sh` | 0 | 4 | 0 | 4 | [search](https://lore.kernel.org/git/?q=t3500) |
| 191 | `t4066-diff-emit-delay.sh` | 0 | 0 | 4 | 4 | [search](https://lore.kernel.org/git/?q=t4066) |
| 192 | `t4070-diff-pairs.sh` | 4 | 0 | 0 | 4 | [search](https://lore.kernel.org/git/?q=t4070) |
| 193 | `t5305-include-tag.sh` | 1 | 3 | 0 | 4 | [search](https://lore.kernel.org/git/?q=t5305) |
| 194 | `t5404-tracking-branches.sh` | 0 | 4 | 0 | 4 | [search](https://lore.kernel.org/git/?q=t5404) |
| 195 | `t5413-connectivity-check.sh` | 2 | 2 | 0 | 4 | [search](https://lore.kernel.org/git/?q=t5413) |
| 196 | `t6114-keep-packs.sh` | 0 | 3 | 1 | 4 | [search](https://lore.kernel.org/git/?q=t6114) |
| 197 | `t6404-recursive-merge.sh` | 0 | 2 | 2 | 4 | [search](https://lore.kernel.org/git/?q=t6404) |
| 198 | `t6422-merge-rename-corner-cases.sh` | 0 | 4 | 0 | 4 | [search](https://lore.kernel.org/git/?q=t6422) |
| 199 | `t7402-submodule-rebase.sh` | 0 | 4 | 0 | 4 | [search](https://lore.kernel.org/git/?q=t7402) |
| 200 | `t7512-status-help.sh` | 0 | 0 | 4 | 4 | [search](https://lore.kernel.org/git/?q=t7512) |
| 201 | `t9108-git-svn-glob.sh` | 0 | 4 | 0 | 4 | [search](https://lore.kernel.org/git/?q=t9108) |
| 202 | `t9162-git-svn-dcommit-interactive.sh` | 0 | 4 | 0 | 4 | [search](https://lore.kernel.org/git/?q=t9162) |
| 203 | `t9804-git-p4-label.sh` | 4 | 0 | 0 | 4 | [search](https://lore.kernel.org/git/?q=t9804) |
| 204 | `t9815-git-p4-submit-fail.sh` | 4 | 0 | 0 | 4 | [search](https://lore.kernel.org/git/?q=t9815) |
| 205 | `t2400-worktree-add.sh` | 0 | 5 | 0 | 5 | [search](https://lore.kernel.org/git/?q=t2400) |
| 206 | `t3506-cherry-pick-ff.sh` | 0 | 5 | 0 | 5 | [search](https://lore.kernel.org/git/?q=t3506) |
| 207 | `t5318-commit-graph.sh` | 1 | 4 | 0 | 5 | [search](https://lore.kernel.org/git/?q=t5318) |
| 208 | `t5326-multi-pack-bitmaps.sh` | 0 | 4 | 1 | 5 | [search](https://lore.kernel.org/git/?q=t5326) |
| 209 | `t6022-rev-list-missing.sh` | 0 | 5 | 0 | 5 | [search](https://lore.kernel.org/git/?q=t6022) |
| 210 | `t7605-merge-resolve.sh` | 0 | 5 | 0 | 5 | [search](https://lore.kernel.org/git/?q=t7605) |
| 211 | `t9107-git-svn-migrate.sh` | 0 | 5 | 0 | 5 | [search](https://lore.kernel.org/git/?q=t9107) |
| 212 | `t1007-hash-object.sh` | 2 | 4 | 0 | 6 | [search](https://lore.kernel.org/git/?q=t1007) |
| 213 | `t1020-subdirectory.sh` | 0 | 6 | 0 | 6 | [search](https://lore.kernel.org/git/?q=t1020) |
| 214 | `t1415-worktree-refs.sh` | 4 | 2 | 0 | 6 | [search](https://lore.kernel.org/git/?q=t1415) |
| 215 | `t2404-worktree-config.sh` | 0 | 6 | 0 | 6 | [search](https://lore.kernel.org/git/?q=t2404) |
| 216 | `t3413-rebase-hook.sh` | 0 | 6 | 0 | 6 | [search](https://lore.kernel.org/git/?q=t3413) |
| 217 | `t5306-pack-nobase.sh` | 1 | 5 | 0 | 6 | [search](https://lore.kernel.org/git/?q=t5306) |
| 218 | `t6112-rev-list-filters-objects.sh` | 0 | 6 | 0 | 6 | [search](https://lore.kernel.org/git/?q=t6112) |
| 219 | `t6137-pathspec-wildcards-literal.sh` | 6 | 0 | 0 | 6 | [search](https://lore.kernel.org/git/?q=t6137) |
| 220 | `t6421-merge-partial-clone.sh` | 6 | 0 | 0 | 6 | [search](https://lore.kernel.org/git/?q=t6421) |
| 221 | `t9001-send-email.sh` | 6 | 0 | 0 | 6 | [search](https://lore.kernel.org/git/?q=t9001) |
| 222 | `t9109-git-svn-multi-glob.sh` | 0 | 6 | 0 | 6 | [search](https://lore.kernel.org/git/?q=t9109) |
| 223 | `t9210-scalar.sh` | 0 | 6 | 0 | 6 | [search](https://lore.kernel.org/git/?q=t9210) |
| 224 | `t0028-working-tree-encoding.sh` | 5 | 2 | 0 | 7 | [search](https://lore.kernel.org/git/?q=t0028) |
| 225 | `t2017-checkout-orphan.sh` | 0 | 7 | 0 | 7 | [search](https://lore.kernel.org/git/?q=t2017) |
| 226 | `t2101-update-index-reupdate.sh` | 0 | 0 | 7 | 7 | [search](https://lore.kernel.org/git/?q=t2101) |
| 227 | `t3308-notes-merge.sh` | 1 | 6 | 0 | 7 | [search](https://lore.kernel.org/git/?q=t3308) |
| 228 | `t3400-rebase.sh` | 2 | 5 | 0 | 7 | [search](https://lore.kernel.org/git/?q=t3400) |
| 229 | `t5606-clone-options.sh` | 0 | 7 | 0 | 7 | [search](https://lore.kernel.org/git/?q=t5606) |
| 230 | `t9128-git-svn-cmd-branch.sh` | 0 | 7 | 0 | 7 | [search](https://lore.kernel.org/git/?q=t9128) |
| 231 | `t0021-conversion.sh` | 0 | 8 | 0 | 8 | [search](https://lore.kernel.org/git/?q=t0021) |
| 232 | `t2009-checkout-statinfo.sh` | 0 | 8 | 0 | 8 | [search](https://lore.kernel.org/git/?q=t2009) |
| 233 | `t3430-rebase-merges.sh` | 0 | 6 | 2 | 8 | [search](https://lore.kernel.org/git/?q=t3430) |
| 234 | `t3501-revert-cherry-pick.sh` | 3 | 4 | 1 | 8 | [search](https://lore.kernel.org/git/?q=t3501) |
| 235 | `t4074-diff-shifted-matched-group.sh` | 0 | 8 | 0 | 8 | [search](https://lore.kernel.org/git/?q=t4074) |
| 236 | `t5403-post-checkout-hook.sh` | 0 | 8 | 0 | 8 | [search](https://lore.kernel.org/git/?q=t5403) |
| 237 | `t5550-http-fetch-dumb.sh` | 0 | 4 | 4 | 8 | [search](https://lore.kernel.org/git/?q=t5550) |
| 238 | `t5616-partial-clone.sh` | 1 | 7 | 0 | 8 | [search](https://lore.kernel.org/git/?q=t5616) |
| 239 | `t7011-skip-worktree-reading.sh` | 0 | 8 | 0 | 8 | [search](https://lore.kernel.org/git/?q=t7011) |
| 240 | `t9168-git-svn-partially-globbed-names.sh` | 0 | 8 | 0 | 8 | [search](https://lore.kernel.org/git/?q=t9168) |
| 241 | `t1509-root-work-tree.sh` | 0 | 9 | 0 | 9 | [search](https://lore.kernel.org/git/?q=t1509) |
| 242 | `t3311-notes-merge-fanout.sh` | 3 | 6 | 0 | 9 | [search](https://lore.kernel.org/git/?q=t3311) |
| 243 | `t4020-diff-external.sh` | 0 | 0 | 9 | 9 | [search](https://lore.kernel.org/git/?q=t4020) |
| 244 | `t5555-http-smart-common.sh` | 0 | 0 | 9 | 9 | [search](https://lore.kernel.org/git/?q=t5555) |
| 245 | `t5703-upload-pack-ref-in-want.sh` | 0 | 0 | 9 | 9 | [search](https://lore.kernel.org/git/?q=t5703) |
| 246 | `t6002-rev-list-bisect.sh` | 0 | 0 | 9 | 9 | [search](https://lore.kernel.org/git/?q=t6002) |
| 247 | `t6437-submodule-merge.sh` | 2 | 7 | 0 | 9 | [search](https://lore.kernel.org/git/?q=t6437) |
| 248 | `t9100-git-svn-basic.sh` | 3 | 6 | 0 | 9 | [search](https://lore.kernel.org/git/?q=t9100) |
| 249 | `t5502-quickfetch.sh` | 9 | 1 | 0 | 10 | [search](https://lore.kernel.org/git/?q=t5502) |
| 250 | `t5607-clone-bundle.sh` | 0 | 0 | 10 | 10 | [search](https://lore.kernel.org/git/?q=t5607) |
| 251 | `t4151-am-abort.sh` | 0 | 12 | 0 | 12 | [search](https://lore.kernel.org/git/?q=t4151) |
| 252 | `t5322-pack-objects-sparse.sh` | 12 | 0 | 0 | 12 | [search](https://lore.kernel.org/git/?q=t5322) |
| 253 | `t5503-tagfollow.sh` | 0 | 12 | 0 | 12 | [search](https://lore.kernel.org/git/?q=t5503) |
| 254 | `t7601-merge-pull-config.sh` | 0 | 12 | 0 | 12 | [search](https://lore.kernel.org/git/?q=t7601) |
| 255 | `t7102-reset.sh` | 2 | 11 | 0 | 13 | [search](https://lore.kernel.org/git/?q=t7102) |
| 256 | `t4034-diff-words.sh` | 0 | 14 | 0 | 14 | [search](https://lore.kernel.org/git/?q=t4034) |
| 257 | `t9116-git-svn-log.sh` | 14 | 0 | 0 | 14 | [search](https://lore.kernel.org/git/?q=t9116) |
| 258 | `t9164-git-svn-dcommit-concurrent.sh` | 14 | 0 | 0 | 14 | [search](https://lore.kernel.org/git/?q=t9164) |
| 259 | `t4301-merge-tree-write-tree.sh` | 2 | 3 | 10 | 15 | [search](https://lore.kernel.org/git/?q=t4301) |
| 260 | `t5300-pack-object.sh` | 1 | 0 | 14 | 15 | [search](https://lore.kernel.org/git/?q=t5300) |
| 261 | `t7007-show.sh` | 0 | 0 | 15 | 15 | [search](https://lore.kernel.org/git/?q=t7007) |
| 262 | `t7403-submodule-sync.sh` | 0 | 15 | 0 | 15 | [search](https://lore.kernel.org/git/?q=t7403) |
| 263 | `t7610-mergetool.sh` | 0 | 15 | 0 | 15 | [search](https://lore.kernel.org/git/?q=t7610) |
| 264 | `t5332-multi-pack-reuse.sh` | 0 | 4 | 12 | 16 | [search](https://lore.kernel.org/git/?q=t5332) |
| 265 | `t6433-merge-toplevel.sh` | 16 | 0 | 0 | 16 | [search](https://lore.kernel.org/git/?q=t6433) |
| 266 | `t6600-test-reach.sh` | 6 | 0 | 10 | 16 | [search](https://lore.kernel.org/git/?q=t6600) |
| 267 | `t7603-merge-reduce-heads.sh` | 0 | 16 | 0 | 16 | [search](https://lore.kernel.org/git/?q=t7603) |
| 268 | `t9104-git-svn-follow-parent.sh` | 1 | 15 | 0 | 16 | [search](https://lore.kernel.org/git/?q=t9104) |
| 269 | `t1403-show-ref.sh` | 0 | 17 | 0 | 17 | [search](https://lore.kernel.org/git/?q=t1403) |
| 270 | `t6050-replace.sh` | 0 | 17 | 0 | 17 | [search](https://lore.kernel.org/git/?q=t6050) |
| 271 | `t0602-reffiles-fsck.sh` | 0 | 18 | 0 | 18 | [search](https://lore.kernel.org/git/?q=t0602) |
| 272 | `t3455-history-squash.sh` | 0 | 14 | 4 | 18 | [search](https://lore.kernel.org/git/?q=t3455) |
| 273 | `t7201-co.sh` | 1 | 18 | 0 | 19 | [search](https://lore.kernel.org/git/?q=t7201) |
| 274 | `t2402-worktree-list.sh` | 0 | 20 | 0 | 20 | [search](https://lore.kernel.org/git/?q=t2402) |
| 275 | `t6030-bisect-porcelain.sh` | 0 | 20 | 0 | 20 | [search](https://lore.kernel.org/git/?q=t6030) |
| 276 | `t6120-describe.sh` | 2 | 17 | 3 | 22 | [search](https://lore.kernel.org/git/?q=t6120) |
| 277 | `t7003-filter-branch.sh` | 2 | 20 | 0 | 22 | [search](https://lore.kernel.org/git/?q=t7003) |
| 278 | `t5516-fetch-push.sh` | 4 | 19 | 0 | 23 | [search](https://lore.kernel.org/git/?q=t5516) |
| 279 | `t7611-merge-abort.sh` | 0 | 24 | 0 | 24 | [search](https://lore.kernel.org/git/?q=t7611) |
| 280 | `t7110-reset-merge.sh` | 0 | 27 | 0 | 27 | [search](https://lore.kernel.org/git/?q=t7110) |
| 281 | `t4300-merge-tree.sh` | 0 | 1 | 27 | 28 | [search](https://lore.kernel.org/git/?q=t4300) |
| 282 | `t6020-bundle-misc.sh` | 25 | 1 | 2 | 28 | [search](https://lore.kernel.org/git/?q=t6020) |
| 283 | `t5701-git-serve.sh` | 0 | 1 | 28 | 29 | [search](https://lore.kernel.org/git/?q=t5701) |
| 284 | `t9350-fast-export.sh` | 5 | 18 | 6 | 29 | [search](https://lore.kernel.org/git/?q=t9350) |
| 285 | `t7505-prepare-commit-msg-hook.sh` | 0 | 15 | 15 | 30 | [search](https://lore.kernel.org/git/?q=t7505) |
| 286 | `t5407-post-rewrite-hook.sh` | 0 | 1 | 33 | 34 | [search](https://lore.kernel.org/git/?q=t5407) |
| 287 | `t9904-url-parse.sh` | 0 | 100 | 0 | 100 | [search](https://lore.kernel.org/git/?q=t9904) |
| 288 | `t3404-rebase-interactive.sh` | 5 | 75 | 44 | 124 | [search](https://lore.kernel.org/git/?q=t3404) |
| 289 | `t6601-path-walk.sh` | 0 | 0 | 370 | 370 | [search](https://lore.kernel.org/git/?q=t6601) |

## Under review: another patch series touches these files right now (avoid) (40 files)

| # | File | A | B | C | Total | Search |
|---|---|---|---|---|---|---|
| 1 | `t0007-git-var.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t0007) |
| 2 | `t0020-crlf.sh` | 0 | 11 | 0 | 11 | [search](https://lore.kernel.org/git/?q=t0020) |
| 3 | `t1006-cat-file.sh` | 1 | 6 | 0 | 7 | [search](https://lore.kernel.org/git/?q=t1006) |
| 4 | `t1016-compatObjectFormat.sh` | 4 | 22 | 0 | 26 | [search](https://lore.kernel.org/git/?q=t1016) |
| 5 | `t1060-object-corruption.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t1060) |
| 6 | `t1300-config.sh` | 0 | 5 | 0 | 5 | [search](https://lore.kernel.org/git/?q=t1300) |
| 7 | `t1414-reflog-walk.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t1414) |
| 8 | `t1450-fsck.sh` | 0 | 2 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t1450) |
| 9 | `t1501-work-tree.sh` | 3 | 0 | 0 | 3 | [search](https://lore.kernel.org/git/?q=t1501) |
| 10 | `t1503-rev-parse-verify.sh` | 0 | 5 | 0 | 5 | [search](https://lore.kernel.org/git/?q=t1503) |
| 11 | `t1506-rev-parse-diagnosis.sh` | 0 | 4 | 1 | 5 | [search](https://lore.kernel.org/git/?q=t1506) |
| 12 | `t3001-ls-files-others-exclude.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t3001) |
| 13 | `t3200-branch.sh` | 4 | 102 | 0 | 106 | [search](https://lore.kernel.org/git/?q=t3200) |
| 14 | `t3203-branch-output.sh` | 2 | 0 | 3 | 5 | [search](https://lore.kernel.org/git/?q=t3203) |
| 15 | `t3510-cherry-pick-sequence.sh` | 5 | 0 | 0 | 5 | [search](https://lore.kernel.org/git/?q=t3510) |
| 16 | `t4200-rerere.sh` | 5 | 0 | 0 | 5 | [search](https://lore.kernel.org/git/?q=t4200) |
| 17 | `t4202-log.sh` | 5 | 0 | 23 | 28 | [search](https://lore.kernel.org/git/?q=t4202) |
| 18 | `t4205-log-pretty-formats.sh` | 2 | 2 | 0 | 4 | [search](https://lore.kernel.org/git/?q=t4205) |
| 19 | `t5302-pack-index.sh` | 5 | 2 | 0 | 7 | [search](https://lore.kernel.org/git/?q=t5302) |
| 20 | `t5324-split-commit-graph.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t5324) |
| 21 | `t5329-pack-objects-cruft.sh` | 1 | 16 | 0 | 17 | [search](https://lore.kernel.org/git/?q=t5329) |
| 22 | `t5505-remote.sh` | 2 | 38 | 0 | 40 | [search](https://lore.kernel.org/git/?q=t5505) |
| 23 | `t5510-fetch.sh` | 1 | 14 | 0 | 15 | [search](https://lore.kernel.org/git/?q=t5510) |
| 24 | `t5533-push-cas.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t5533) |
| 25 | `t5537-fetch-shallow.sh` | 0 | 0 | 1 | 1 | [search](https://lore.kernel.org/git/?q=t5537) |
| 26 | `t5541-http-push-smart.sh` | 0 | 2 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t5541) |
| 27 | `t5552-skipping-fetch-negotiator.sh` | 0 | 5 | 0 | 5 | [search](https://lore.kernel.org/git/?q=t5552) |
| 28 | `t5702-protocol-v2.sh` | 0 | 25 | 5 | 30 | [search](https://lore.kernel.org/git/?q=t5702) |
| 29 | `t6040-tracking-info.sh` | 9 | 0 | 0 | 9 | [search](https://lore.kernel.org/git/?q=t6040) |
| 30 | `t6302-for-each-ref-filter.sh` | 4 | 0 | 2 | 6 | [search](https://lore.kernel.org/git/?q=t6302) |
| 31 | `t7063-status-untracked-cache.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t7063) |
| 32 | `t7400-submodule-basic.sh` | 7 | 45 | 0 | 52 | [search](https://lore.kernel.org/git/?q=t7400) |
| 33 | `t7406-submodule-update.sh` | 0 | 6 | 0 | 6 | [search](https://lore.kernel.org/git/?q=t7406) |
| 34 | `t7450-bad-git-dotfiles.sh` | 1 | 3 | 0 | 4 | [search](https://lore.kernel.org/git/?q=t7450) |
| 35 | `t7500-commit-template-squash-signoff.sh` | 0 | 3 | 5 | 8 | [search](https://lore.kernel.org/git/?q=t7500) |
| 36 | `t7508-status.sh` | 2 | 0 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t7508) |
| 37 | `t7703-repack-geometric.sh` | 0 | 2 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t7703) |
| 38 | `t9200-git-cvsexportcommit.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t9200) |
| 39 | `t9300-fast-import.sh` | 24 | 23 | 19 | 66 | [search](https://lore.kernel.org/git/?q=t9300) |
| 40 | `t9301-fast-import-notes.sh` | 14 | 1 | 1 | 16 | [search](https://lore.kernel.org/git/?q=t9301) |

## Open pull request: a 2026 GitHub pull request mentions these (avoid) (6 files)

| # | File | A | B | C | Total | Search |
|---|---|---|---|---|---|---|
| 1 | `t2030-unresolve-info.sh` | 0 | 2 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t2030) |
| 2 | `t3420-rebase-autostash.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t3420) |
| 3 | `t4216-log-bloom.sh` | 0 | 3 | 0 | 3 | [search](https://lore.kernel.org/git/?q=t4216) |
| 4 | `t5551-http-fetch-smart.sh` | 0 | 6 | 0 | 6 | [search](https://lore.kernel.org/git/?q=t5551) |
| 5 | `t7104-reset-hard.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t7104) |
| 6 | `t7810-grep.sh` | 9 | 0 | 0 | 9 | [search](https://lore.kernel.org/git/?q=t7810) |

## Already fixed in 2026 (partly): someone did this file this year (avoid) (9 files)

| # | File | A | B | C | Total | Search |
|---|---|---|---|---|---|---|
| 1 | `t0001-init.sh` | 0 | 2 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t0001) |
| 2 | `t0410-partial-clone.sh` | 1 | 12 | 0 | 13 | [search](https://lore.kernel.org/git/?q=t0410) |
| 3 | `t2104-update-index-skip-worktree.sh` | 0 | 3 | 0 | 3 | [search](https://lore.kernel.org/git/?q=t2104) |
| 4 | `t2203-add-intent.sh` | 1 | 3 | 2 | 6 | [search](https://lore.kernel.org/git/?q=t2203) |
| 5 | `t3700-add.sh` | 2 | 8 | 0 | 10 | [search](https://lore.kernel.org/git/?q=t3700) |
| 6 | `t5500-fetch-pack.sh` | 6 | 15 | 0 | 21 | [search](https://lore.kernel.org/git/?q=t5500) |
| 7 | `t6101-rev-parse-parents.sh` | 0 | 1 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t6101) |
| 8 | `t7004-tag.sh` | 37 | 1 | 0 | 38 | [search](https://lore.kernel.org/git/?q=t7004) |
| 9 | `t7614-merge-signoff.sh` | 0 | 0 | 1 | 1 | [search](https://lore.kernel.org/git/?q=t7614) |

## Rejected March 2026 series: fixes were posted on the list (avoid) (14 files)

| # | File | A | B | C | Total | Search |
|---|---|---|---|---|---|---|
| 1 | `t0100-previous.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t0100) |
| 2 | `t1400-update-ref.sh` | 1 | 36 | 0 | 37 | [search](https://lore.kernel.org/git/?q=t1400) |
| 3 | `t2206-add-submodule-ignored.sh` | 15 | 0 | 0 | 15 | [search](https://lore.kernel.org/git/?q=t2206) |
| 4 | `t3412-rebase-root.sh` | 3 | 4 | 0 | 7 | [search](https://lore.kernel.org/git/?q=t3412) |
| 5 | `t3701-add-interactive.sh` | 4 | 0 | 0 | 4 | [search](https://lore.kernel.org/git/?q=t3701) |
| 6 | `t3903-stash.sh` | 2 | 30 | 0 | 32 | [search](https://lore.kernel.org/git/?q=t3903) |
| 7 | `t4039-diff-assume-unchanged.sh` | 1 | 2 | 0 | 3 | [search](https://lore.kernel.org/git/?q=t4039) |
| 8 | `t4140-apply-ita.sh` | 1 | 0 | 0 | 1 | [search](https://lore.kernel.org/git/?q=t4140) |
| 9 | `t4150-am.sh` | 12 | 12 | 0 | 24 | [search](https://lore.kernel.org/git/?q=t4150) |
| 10 | `t4153-am-resume-override-opts.sh` | 1 | 2 | 0 | 3 | [search](https://lore.kernel.org/git/?q=t4153) |
| 11 | `t5304-prune.sh` | 1 | 8 | 0 | 9 | [search](https://lore.kernel.org/git/?q=t5304) |
| 12 | `t6006-rev-list-format.sh` | 1 | 1 | 1 | 3 | [search](https://lore.kernel.org/git/?q=t6006) |
| 13 | `t6411-merge-filemode.sh` | 2 | 0 | 0 | 2 | [search](https://lore.kernel.org/git/?q=t6411) |
| 14 | `t6423-merge-rename-directories.sh` | 1 | 7 | 0 | 8 | [search](https://lore.kernel.org/git/?q=t6423) |
