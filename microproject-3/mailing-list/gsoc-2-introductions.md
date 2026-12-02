# gsoc-2 introductions

**Search on lore.kernel.org/git:** `(s:GSoC OR s:GSOC) s:introduc d:2025-01-01..`

**What it is for:** Applicants introducing themselves, and everything in those threads.

| | |
|---|---|
| Emails | 86 |
| Replies | 47 |
| New messages | 39 |
| Conversations | 2 |
| First email | 2026-02-08 |
| Last email | 2026-06-24 |

"In Git?" means a patch with the same title is in Git's `master` history (checked on 3 December 2026 against history from January 2024). "no" can also mean the patch was accepted under a different title.

If the first email of a conversation is not in this download (only a later reply matched the search), the Author column shows whoever wrote the earliest email that is in the download.


## All conversations

| # | First | Last | Emails | Versions | In Git? | Tests | Subject | Author | Reviewers |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-02-08 | 2026-02-19 | 4 | v3 | no |  | [Make read_attr() repository-aware by introducing a lazy bare state](https://lore.kernel.org/git/20260208062949.596-1-kumarayushjha123@gmail.com/) | Ayush Jha | Phillip Wood |
| 2 | 2026-06-01 | 2026-06-24 | 82 | v8 | **yes** |  | [teach git repo info to handle path keys](https://lore.kernel.org/git/289C2CFD-EE70-43E4-87D9-DA3393A572C6@gmail.com/) | K Jayatheerth | Junio C Hamano; Justin Tobler; Kristoffer Ha… |

## Reviewer comments, conversation by conversation

Only the new text of each reply is shown (quoted lines starting with `>` are removed).
Patches show only their commit message. Follow the link to read the full email.

### 2026-02-08: Make read_attr() repository-aware by introducing a lazy bare state

- **Author:** Ayush Jha
- **Emails:** 4 | **Versions:** up to v3 | **In Git's history:** not found
- **Thread:** https://lore.kernel.org/git/20260208062949.596-1-kumarayushjha123@gmail.com/

**Commit message of the first version:**

```text
This patch series is v3 of an earlier RFC that aimed to remove the
dependency on the global `the_repository` from read_attr().

Based on feedback from Lucas Seiki Oshiro and Junio C Hamano, this
iteration introduces a repository-scoped, lazily initialized "bare"
state in struct repo_settings, exposed via repo_settings_get_is_bare().
The read_attr() function is then updated to use this helper instead of
is_bare_repository().

The series is split as follows:
  1/2 repo-settings: add repo_settings_get_is_bare
  2/2 attr: use local repository state in read_attr

Comments and suggestions are welcome.

```

**Phillip Wood**, 2026-02-19 ([email](https://lore.kernel.org/git/0d6c5b14-1c53-4372-8395-7c7cba9fbf0b@gmail.com/)):

```text
Hi Ayush

Doesn't the lazy initialization here suffer from the same problems that
Junio explained in https://lore.kernel.org/[email hidden] ?
Changing config settings that are currently parsed eagerly to being
parsed lazily opens up a whole can of worms and is best avoided. As
Junio said Bello Olamide is exploring a different approach that avoids
the lazy parsing.

Thanks

Phillip
```

**Ayush Jha**, 2026-02-19 ([email](https://lore.kernel.org/git/CAFNBzOeUcSYBfQwDSV7ZVrAdDNqNohmVG=JuYzxQC0DgM2snUQ@mail.gmail.com/)):

```text
Hi all,

I wanted to gently follow up on this RFC series in case it may have
been missed in the thread. I would really appreciate any feedback
whenever you have time.

If there are concerns, suggestions, or areas that need clarification,
I’d be happy to revise the series accordingly.

Thank you for your time and review.

Best regards,
Ayush
```

**Ayush Jha**, 2026-02-19 ([email](https://lore.kernel.org/git/CAFNBzOeSa-wiLDWO7P7MdVvMAbAJwt7DL8N3SgWA1HfnUG10gw@mail.gmail.com/)):

```text
Hi Phillip,

After revisiting this earlier patch in light of the recent discussion,
and based on my current understanding, I agree that this change falls
under the same lazy-parsing concerns that Junio previously
highlighted.

Thank you for pointing that out.

Best regards,
Ayush
```

