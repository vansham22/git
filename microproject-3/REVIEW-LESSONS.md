# Review lessons for Microproject 3

**Microproject:** "Avoid suppressing `git`'s exit code in test scripts" (Git SoC 2026 list)
**My file:** `t/t6407-merge-binary.sh` (lines 14, 24, 31)
**Written:** 3 December 2026

These lessons come from about **4,800 emails** on the Git mailing list
(2024 to November 2026). They include every 2025–2026 patch for this
microproject and every reply reviewers wrote to them. Each lesson links
to the email it came from. The per-search summaries are in
[`mailing-list/`](mailing-list/).

---

## Contents

1. [What the microproject is really for](#1-what-the-microproject-is-really-for)
2. [Status of my file](#2-status-of-my-file)
3. [What happened to other people's patches](#3-what-happened-to-other-peoples-patches)
4. [Rules for the code change](#4-rules-for-the-code-change)
5. [Rules for the commit message](#5-rules-for-the-commit-message)
6. [Rules for sending and re-sending](#6-rules-for-sending-and-re-sending)
7. [How to behave on the list](#7-how-to-behave-on-the-list)
8. [The 12 most common mistakes](#8-the-12-most-common-mistakes)
9. [The best example to copy: t7614](#9-the-best-example-to-copy-t7614)
10. [My t6407 patch, checked against every rule](#10-my-t6407-patch-checked-against-every-rule)
11. [Checklist before pressing send](#11-checklist-before-pressing-send)
12. [Accepted patches to read](#12-accepted-patches-to-read)
13. [Words used on the list](#13-words-used-on-the-list)

---

## 1. What the microproject is really for

The code change matters **much less** than how I handle the review.

> "The end product (i.e., a patch that could be applied to my tree) of a
> microproject is not expected to have any value to improve the project
> codebase. The process has two objectives. One is to help new people
> experience the end-to-end process of sending their first patch, getting
> it reviewed, engaging in a dialog with the reviewer and communicating
> with others in the community, and polishing and resubmitting the patch.
> And the other is to help us see how well each candidate can work with
> reviewers and others in the community."
> — Junio C Hamano, maintainer, 30 Mar 2026
> ([email](https://lore.kernel.org/git/xmqqbjg5fjls.fsf@gitster.g/))

> "It is expected that a microproject submission would never be perfect
> in the first attempt. Do not let it discourage you if you received
> review comments …"
> — Junio C Hamano, 31 Jan 2025
> ([email](https://lore.kernel.org/git/xmqqjzaa4g6m.fsf@gitster.g/))

> "The primary objective for a micro-project is to get used to the
> workflow, i.e. working with the community mainly via this mailing list,
> how you explain your changes in your proposed commit log message, how to
> work with those who gave you reviews, how your updated submission should
> look like, etc."
> — Junio C Hamano, 8 Mar 2025
> ([email](https://lore.kernel.org/git/xmqqo6ybb48p.fsf@gitster.g/))

**What reviewers watch for**, in Junio's words (31 Jan 2025):

1. Following the coding guidelines
2. Choosing the right size for each commit
3. Writing the commit message clearly, in the same style as existing commits
4. Formalities, such as signing off the patch

**Right size:**

> "In practice the lower bound would be **a single file with a few hunks,
> with two paragraphs in the proposed log message**."
> — Junio C Hamano, 30 Mar 2026
> ([email](https://lore.kernel.org/git/xmqqbjg5fjls.fsf@gitster.g/))

**Only one:**

> "The microprojects are meant for contributors to get a hang of
> contributing to the project. As such, we expect only a single file change."
> — Karthik Nayak, 30 Mar 2026
> ([email](https://lore.kernel.org/git/CAOLa=ZTqySjCZitN9-ZWxMuwTaOg1TR8hiLEohWVwp2=coSQtA@mail.gmail.com/))

---

## 2. Status of my file

| File | Status on 3 Dec 2026 | Evidence |
|---|---|---|
| **t6407** | ✅ **Free** | 0 emails since June 2026 ([search-3](mailing-list/search-3-t6407-and-backups.md)). No patch from 2020 to 2025 changed or discussed the pipe lines ([t6407 report](mailing-list/t6407-merge-binary.md)). Nothing in `seen` or `next` touches the file |
| t6013 (backup) | ✅ Free | 0 emails since June 2026 |
| t1415 (backup) | ⚠️ Possible | Changed in June–July 2026 (`grep` → `test_grep`). Its pipes are still there |
| t3501 | ❌ Not a backup any more | A patch from Oct–Nov 2026 ("sequencer: refuse to revert shallow boundary commits") is changing it |

**Useful history for my commit message:** in March 2022, the series
"tests: don't ignore git exit codes" changed t6407 (patch "merge tests:
use test_must_fail instead of ad-hoc pattern") but **left the three
`git ls-files | sed` pipes untouched**.

**Timing:** GSoC 2027 applicants have started posting (a t4150 question
on 12 Nov 2026). More will come. Send soon.

---

## 3. What happened to other people's patches

Every 2025–2026 patch for this microproject that I found:

| When | File | Result | Versions | What we learn |
|---|---|---|---|---|
| Feb 2025 | t6423 | ✅ Accepted (2 Feb 2025). The author, Ayush Chandekar, was **selected for GSoC 2025** | v2 | Use imperative mood; fix spelling; mark rerolls as v2 |
| Apr 2025 | t9811 | ✅ Accepted at **v7** (16 Apr 2025), but it **broke Git's CI on macOS**; Junio had to fix it 2 days later | **v7** | It's a Perforce test nobody could run locally. Choose a test you can run |
| Jan 2026 | t5500 | ✅ Accepted | v2 | Present tense; shorter lines; use the right helper |
| Jan 2026 | t0100 | ❌ No v2 sent after the review | v1 | **Always answer the review** |
| Feb–Mar 2026 | t3700 | ✅ Accepted | v3 | Too many "while at it" changes → split into 2 patches; base v2 on master |
| Mar 2026 | t3310 | ✅ Accepted | v4 | `test_cmp` gives better failure output than `test`; squash v1 + v2 |
| Mar 2026 | t2203 | ✅ Accepted | v1 (sent twice) | Sending the same patch again without `v2` annoyed the maintainer |
| Mar 2026 | t8003, t6101 | ✅ Accepted | v1 | "I see nothing wrong in the proposed log message nor in the patch text. Nicely done." |
| Mar 2026 | **16 files at once** | ❌ **Rejected** | v1 | **One file only** |
| Jul 2026 | t1410 | ✅ Accepted | v4 | Stray blank lines were said to "resemble unedited AI-generated code" |
| Jul 2026 | **t7614** | ✅ Accepted | **v1** | **Same pattern as t6407**. "All look trivially correct." |
| Oct 2026 | t2104 | ✅ Accepted | v1 | "the patch looks obviously good to me" |
| Oct 2026 | t0001 | ✅ Accepted | v4 | No extra indentation; no blank line in the middle of a sentence |
| Oct 2026 | t0410 | ✅ Accepted | v2 | Check that the new version tests the same thing as before |
| Nov 2026 | t4150 | Asked "is this free?" | — | t4150 is in the rejected March series |

Full details: [search-1](mailing-list/search-1-pipe-exit-code-patches.md).

---

## 4. Rules for the code change

### 4.1 Split the pipe into two steps joined with `&&`

```sh
# before
git ls-files -s | sed -e "s/ 0	/ 1	/" >E1 &&

# after
git ls-files -s >out &&
sed -e "s/ 0	/ 1	/" out >E1 &&
```

### 4.2 Give the file name to the next command directly. Don't use `<`

> "It is probably better to use sort/uniq without input redirection
> because your `sort/uniq input >output` can be easily extended to
> `sort/uniq input-a input-b input-c >output` but `sort/uniq <input >output`
> cannot be extended the same way …"
> — Junio C Hamano, 2 Feb 2025
> ([email](https://lore.kernel.org/git/xmqq34gv3nch.fsf@gitster.g/))

✅ `sed -e "…" out >E1`  ❌ `sed -e "…" <out >E1`

### 4.3 No extra indentation on the second line

> "Unnecessary indentation. The only reason why you thought it was needed
> was because the original was (wrongly) expressed as a single pipeline."
> — Junio C Hamano, 22 Oct 2026, on t0001
> ([email](https://lore.kernel.org/git/xmqqbj8lhcng.fsf@gitster.g/))

> "We wouldn't normally indent the `grep` line like this."
> — Eric Sunshine, 6 Oct 2024, on t3404
> ([email](https://lore.kernel.org/git/CAPig+cTb4mgpXnN79UrXvjvCnqGZhaR51oZX_Ds=HwdqQYFN9w@mail.gmail.com/))

Every line in a test body starts with **exactly one TAB**.

### 4.4 Don't add or remove blank lines

> "Can you explain the addition of these consecutive blank lines? … I ask
> because formatting issues like this often resemble unedited
> AI-generated code that hasn't been properly cleaned up before submission."
> — Junio C Hamano, 6 Jul 2026, on t1410
> ([email](https://lore.kernel.org/git/xmqqechf8ryu.fsf@gitster.g/))

A later version of the same patch was criticised for **removing** a
blank line between two tests. Leave all existing blank lines alone.

### 4.5 Keep the newline at the end of the file

> "Please keep the newline at the end of file."
> — Johannes Sixt, 28 Feb 2026, on t3700
> ([email](https://lore.kernel.org/git/3c854150-2efc-4f5b-8a75-bb40808babd0@kdbg.org/))

### 4.6 Make sure the meaning of the test doesn't change

> "If `git foo | grep bar` was expecting to hide exit code from `git` and
> check the output (e.g., `git diff --exit-code | grep foo`), a mechanical
> conversion `git diff --exit-code >out && grep foo out` would change the
> meaning of the test and break it."
> — Junio C Hamano, 27 Feb 2026, on t3700
> ([email](https://lore.kernel.org/git/xmqqv7fiqcaj.fsf@gitster.g/))

**For t6407:** `git ls-files -s` is always expected to **succeed**, so the
change is safe.

> "That may avoid piping, but are they checking the same thing?"
> — Junio C Hamano, 14 Oct 2026, on t0410
> ([email](https://lore.kernel.org/git/xmqqcxtcqcfa.fsf@gitster.g/))

### 4.7 `$( )` inside another command also hides the exit code

> "This doesn't help. The exit code of `$( )` that is substituted into a
> command is ignored, too. You must move the git invocation out of the
> subshell."
> — Johannes Sixt, 28 Feb 2026
> ([email](https://lore.kernel.org/git/3c854150-2efc-4f5b-8a75-bb40808babd0@kdbg.org/))

(t6407 has no `$( )` problems, only pipes.)

### 4.8 Use the test helpers where they fit

| Instead of | Use | Why | Source |
|---|---|---|---|
| `grep word file` | `test_grep word file` | Prints the file when the check fails | Patrick Steinhardt, 7 Apr 2025 ([email](https://lore.kernel.org/git/Z_OEAxJENE_mGkVa@pks.im/)); Pushkar Singh, 14 Jan 2026 ([email](https://lore.kernel.org/git/CALE2CrQFZngj6_NDuf0S=_-nDrrf6b6r=C9jMyEVjwMqvh6J2w@mail.gmail.com/)) |
| `git … \| wc -l` and compare | `test_stdout_line_count = 5 git …` | Saves and counts for you | Junio C Hamano, 6 Jul 2026 ([email](https://lore.kernel.org/git/xmqqechf8ryu.fsf@gitster.g/)) |
| `test "$(git …)" = "$x"` | `git … >actual && test_cmp expect actual` | Shows both values when they differ | Eric Sunshine, Mar 2026, on t3310 |
| `head \| sed …` | `sed` alone | "sed is more capable" | Junio C Hamano, 6 Apr 2026 ([email](https://lore.kernel.org/git/xmqqldez9232.fsf@gitster.g/)) |

**For t6407:** the lines use `sed`, which has no helper, so none of these apply.

### 4.9 Only one kind of change per patch

> "There are too many hunks that fall into this 'Additionally' category to
> consider them 'while at it' changes. In other words, this would want to
> become two patches …"
> — Junio C Hamano, 2 Mar 2026, on t3700
> ([email](https://lore.kernel.org/git/xmqqh5qxzzzn.fsf@gitster.g/))

Fixing only some of the problems in a file is fine:

> "There are still quite a few instances of `git` upstream of a pipe
> remaining in t3404 even after this patch. But that's okay; fixing all of
> them would have made the patch far longer and more tiresome to review."
> — Eric Sunshine, Oct 2024

### 4.10 An optional, more ambitious version

For t8003, Junio suggested (26 Mar 2026,
[email](https://lore.kernel.org/git/xmqq4im2sjnu.fsf@gitster.g/)):

> "We could be a little bit more ambitious and make this into a two-patch
> series, i.e., [1/2] does this exact change …, [2/2] modernises the style
> to remove blank lines at both ends of each test."

t6407 also has blank lines at both ends of each test. **Plan:** send
only the pipe fix first, and do the second patch only if a reviewer asks.

---

## 5. Rules for the commit message

### 5.1 The subject line

- Format: `t6407: <what was done>`. Look at `git shortlog --no-merges` for examples.
- Don't put "Newbie", "GSoC" or "microproject" in the title text:

> "Your title tells us the commit touches t6423, was done by a Newbie, for a
> GSoC application, as a microproject. Among these, the _ONLY_ relevant
> information in the longer span for the project is that it touched
> t6423. What kind of thing the commit did to t6423 is a lot more
> important …"
> — Junio C Hamano, 31 Jan 2025
> ([email](https://lore.kernel.org/git/xmqqjzaa4g6m.fsf@gitster.g/))

A tag in the square brackets is fine and common: `[GSoC PATCH] t6407: …`.
`git am` removes the bracket part automatically.

### 5.2 The body: two paragraphs

1. **The problem**, in the **present tense**
2. **The fix**, as an **order** (imperative mood)

> "The problem statement that describes the status quo is written in the
> present tense. I.e., 'Now it is X, which has problems Y and Z', not 'It
> used to be X (before this patch), which had problems Y and Z'."
> — Junio C Hamano, 20 Jan 2026, on t5500
> ([email](https://lore.kernel.org/git/xmqqikcw1bei.fsf@gitster.g/))

A good fix paragraph, in Junio's own wording (4 Feb 2025,
[email](https://lore.kernel.org/git/xmqqjza5x3go.fsf@gitster.g/)):

> "Instead of placing a git command on the upstream side of a pipe,
> redirect its output to a file and process the file contents in two
> separate steps to avoid losing the exit status."

### 5.3 Words and style to avoid

| Avoid | Why | Source |
|---|---|---|
| "This commit …" / "This patch …" | Redundant. Describe the change directly | Usman Akinyemi, 27 Oct 2026 ([email](https://lore.kernel.org/git/CAPSxiM85tDse=qD8cEP42uyGFV9JTJYV8_98SWTm1wTmWj7kPw@mail.gmail.com/)) |
| "Improves …" | Use the imperative: "Improve …", and say **how** | Junio C Hamano, 28 Oct 2026 ([email](https://lore.kernel.org/git/xmqqy0bhdid1.fsf@gitster.g/)) |
| "previously", "used to" | Use the present tense | Junio, 20 Jan 2026 |
| Line numbers ("line 99") | Describe the code instead | Eric Sunshine, Apr 2025 |
| Spelling mistakes | "supress" → "suppress", "propogated" → "propagated" | Meet Soni, 2 Feb 2025 ([email](https://lore.kernel.org/git/CAPhwyn2qeN_tZOEyhD6=TLEdQbcCEV1thxpDwNzApqaET0+5og@mail.gmail.com/)) |
| Calling one problem "original" when there are two | Both are equally real problems | Junio, 15 Apr 2025 ([email](https://lore.kernel.org/git/xmqqjz7lo4o4.fsf@gitster.g/)) |
| Very long lines | Wrap at about 72 characters ("your line-wrap setting is way too big") | Junio, 20 Jan 2026 |
| A blank line in the middle of a sentence | Breaks the paragraph | Junio, 22 Oct 2026; Patrick Steinhardt, 29 Oct 2026 ([email](https://lore.kernel.org/git/auM4FazXNNwLzM3-@pks.im/)) |
| Introductions or greetings in the message | Not part of project history. Put them below `---` or in a separate email | Junio, 31 Jan 2025 |

### 5.4 Sign-off

- Last line: `Signed-off-by: Full Name <email>`. `git commit -s` adds it.
- **No blank lines inside the block of trailer lines** (Junio, 2 Mar 2026).
- **Use one name everywhere:**

> "Can you stick to a single name when you present yourself to the community?"
> — Junio C Hamano, 26 Feb 2026
> ([email](https://lore.kernel.org/git/xmqqv7fjw6yx.fsf@gitster.g/))

- Missing sign-off is the most common formality mistake (Eric Sunshine on t9811, 7 Apr 2025).

### 5.5 Notes for reviewers go below the `---` line

> "It is common to have such a 'not quite suited for the permanent commit
> log message, but may help reviewers and others who are reading the patch
> while it is still being worked on' material under the three-dash line
> below your sign-off."
> — Junio C Hamano, 13 Oct 2026
> ([email](https://lore.kernel.org/git/xmqqv775xyz9.fsf@gitster.g/))

Good things to write below `---`:
- That this is a microproject
- That you searched the list and found nobody else working on the file
- For v2 and later: what changed since the last version

---

## 6. Rules for sending and re-sending

### 6.1 The first version
- Subject: `[PATCH] t6407: …` or `[GSoC PATCH] t6407: …`
- Send with `git send-email` or GitGitGadget. Both are accepted.
- **Plain text only.** The list rejects HTML email.
- Try it first: send the patch to yourself and apply it with `git am`
  (Junio's advice, 31 Jan 2025).

### 6.2 After a review
1. **Reply to every comment** in the same thread. Agree, or explain politely.
2. **Wait** for other reviewers:

> "Before sending another version, make sure you have answered meaningful
> review comments in the existing discussion. Also give reviewers enough
> time to comment before sending another version."
> — Documentation/SubmittingPatches, quoted by Junio, 7 Jul 2026
> ([email](https://lore.kernel.org/git/xmqqh5maxne6.fsf@gitster.g/))

### 6.3 Sending v2
- Mark it **`[PATCH v2]`** and send it **as a reply to v1's thread**.
- Explain what changed **below `---`**.

> "Please do *NOT* send an update without marking it as updating what other
> patch it is replacing. Turning '[PATCH]' to '[PATCH v2]' is a minimum.
> Explaining what changed below the three-dash line after your sign-off
> would be a standard practice. Sending the updated patch as a reply to
> the original would also be a good idea."
> — Junio C Hamano, 17 Mar 2026
> ([email](https://lore.kernel.org/git/xmqq7bral1q9.fsf@gitster.g/))

- **v2 replaces v1 completely.** Build it on Git's `master`, not on top of v1:

> "You should squash v1 and v2 into a single patch, and send that as v3 so
> that when the patch is finally accepted into his tree, it will appear to
> have been perfect from the start."
> — Eric Sunshine, 5 Mar 2026
> ([email](https://lore.kernel.org/git/CAPig+cTsYWVg0nrU7kMakOKQaqFSo=i_nZ=_YuCJK_hq5gdZPQ@mail.gmail.com/))

### 6.4 Watch the CI results
- GitGitGadget and Git's GitHub mirror run all tests on many systems.
- t9811 (2025) passed on the author's computer but **failed on macOS** in CI:

> "It seems that our CI tests at least on macos seems to think that the tag should exist."
> — Junio C Hamano, 18 Apr 2025
> ([email](https://lore.kernel.org/git/xmqqikn1bapz.fsf@gitster.g/))

- If a CI failure is unrelated to your change, say so (as the t0001 author did).

### 6.5 When it's accepted
Junio writes "Will queue" or "marked for 'next'". The patch then
appears in "What's cooking" and later in `master`.

---

## 7. How to behave on the list

- **No permission needed** to send a patch:
  > "You do not need to take permission before sending patches to the Git community."
  > — Usman Akinyemi, 5 Oct 2025
  > ([email](https://lore.kernel.org/git/CAPSxiM-veMq2TRJwzbRPpewrpCPYdieTjs3uR2L4e3ORQDsWgg@mail.gmail.com/))
- **Learn from others first:**
  > "Reading others' patches and reviews they have received will prepare a
  > newcomer to avoid making the same mistakes as they already have made."
  > — Junio C Hamano, 29 Oct 2026
  > ([email](https://lore.kernel.org/git/xmqq7bj02wak.fsf@gitster.g/))
- **A microproject is a "Hello world"**, not a big contribution:
  > "A microproject by definition is a trivial 'Hello world' project that is
  > to help new contributors dip their toes in the water."
  > — Junio C Hamano, 10 Mar 2026
  > ([email](https://lore.kernel.org/git/xmqqtsunvbm2.fsf@gitster.g/))
- **Don't apologise too much.** Junio to a newcomer who apologised: "Nothing to
  apologize for … the microproject time is an opportunity for both sides …
  to meet in the middle and learn to work together better."
- **Reviewers have little time.** Keep the patch small and easy to check.
- **After the microproject**, help in other ways: review others' patches,
  answer questions. ("Note about getting involved early", Kaartic
  Sivaraam, 28 Nov 2026,
  [email](https://lore.kernel.org/git/a079bc60-c064-40f3-a5f3-2723c9b572ef@gmail.com/))
- **AI tools:** the official microproject rules ask applicants to read the
  "AI guidelines" and use AI carefully. Write the patch and the emails
  yourself, and be ready to explain every line.

---

## 8. The 12 most common mistakes

| # | Mistake | Real case | How to avoid it |
|---|---|---|---|
| 1 | Changing many files | 16-file series, Mar 2026 | One file |
| 2 | Re-sending without `v2` | t2203, Mar 2026 | `git format-patch -v2`, reply in the same thread |
| 3 | v2 built on top of v1 | t3310, t3700 | Squash; base on `master` |
| 4 | Stray or removed blank lines | t1410, Jul 2026 | Check `git diff` before committing |
| 5 | Extra indentation | t0001, t3404 | One TAB, like the lines around it |
| 6 | "This commit …" | t5300, t6423 | Imperative: "Write …", "Avoid …" |
| 7 | Past tense for the problem | t5500 | Present tense |
| 8 | Missing `Signed-off-by` | t9811 | `git commit -s` |
| 9 | Spelling mistakes | t6423 | Spell-check the message |
| 10 | No reply to a review | t0100 | Always answer |
| 11 | A test you can't run (`p4`, `svn`, `cvs`) | t9811 | Choose a test that runs on your computer |
| 12 | Too many changes "while at it" | t3700 | Split into separate patches, or leave them out |

---

## 9. The best example to copy: t7614

Accepted in July 2026 on the first version. Junio's review: "All look
trivially correct." It's the same pattern as t6407: three places, each
splitting `git … | sed …` into two steps.
([email](https://lore.kernel.org/git/20260715113344.3490-1-diy2903@gmail.com/),
review: [email](https://lore.kernel.org/git/xmqq1pd4m4ea.fsf@gitster.g/))

```text
Subject: [PATCH] t7614: avoid hiding git's exit code in a pipe

The exit code of the upstream command in a pipe is ignored, so in

	git cat-file commit HEAD | sed -e "1,/^\$/d" >actual

a crash of "git cat-file" would go unnoticed: the exit code of the
pipeline is that of "sed", which happily succeeds on empty input. The
test would thus pass even though "git cat-file" failed.

Write the output of "git cat-file" to a file first and run "sed" on
that file, so that the exit codes of both commands are checked by the
&&-chain.

Signed-off-by: Shlok Kulshreshtha <…>
---
This is a microproject ("Avoid suppressing git's exit code in test
scripts"), applying the same fix as c6f44e1da5 (t9813: avoid using
pipes) to another script. A search of the list did not turn up anyone
working on t7614; please let me know if it is already taken.

 t/t7614-merge-signoff.sh | 9 ++++++---
 1 file changed, 6 insertions(+), 3 deletions(-)
```

and one of its three hunks:

```diff
 	git merge main --signoff --no-edit &&
-	git cat-file commit HEAD | sed -e "1,/^\$/d" >actual &&
+	git cat-file commit HEAD >commit &&
+	sed -e "1,/^\$/d" commit >actual &&
 	test_cmp expected-signed actual
```

**Why it worked:**
- Paragraph 1 shows the exact problem line and explains the problem in the present tense.
- Paragraph 2 gives the fix as an order.
- The note below `---` says it's a microproject, names the example commit, and says the list was searched.
- Each pipe became two lines: one TAB, no extra indentation, no blank-line changes.

---

## 10. My t6407 patch, checked against every rule

**The change:** a real diff, made from the current file and tested
(`# passed all 3 test(s)`). It changes 3 places. Git shows them as
2 hunks, because the last two places are close together.

```diff
@@ -11,7 +11,8 @@ test_expect_success setup '
 
 	cat "$TEST_DIRECTORY"/test-binary-1.png >m &&
 	git add m &&
-	git ls-files -s | sed -e "s/ 0	/ 1	/" >E1 &&
+	git ls-files -s >out &&
+	sed -e "s/ 0	/ 1	/" out >E1 &&
 	test_tick &&
 	git commit -m "initial" &&
 
@@ -21,14 +22,16 @@ test_expect_success setup '
 	echo nitfol >>m &&
 	git add a m &&
 	git ls-files -s a >E0 &&
-	git ls-files -s m | sed -e "s/ 0	/ 3	/" >E3 &&
+	git ls-files -s m >out &&
+	sed -e "s/ 0	/ 3	/" out >E3 &&
 	test_tick &&
 	git commit -m "main adds some" &&
 
 	git checkout side &&
 	echo rezrov >>m &&
 	git add m &&
-	git ls-files -s m | sed -e "s/ 0	/ 2	/" >E2 &&
+	git ls-files -s m >out &&
+	sed -e "s/ 0	/ 2	/" out >E2 &&
 	test_tick &&
 	git commit -m "side modifies" &&
 
```

| Rule | OK? | Note |
|---|---|---|
| One file | ✅ | `t/t6407-merge-binary.sh` |
| A few hunks | ✅ | 2 hunks, 3 changed places |
| File given to `sed` directly (4.2) | ✅ | `sed … out`, not `<out` |
| One TAB, no extra indentation (4.3) | ✅ | |
| No blank lines added or removed (4.4) | ✅ | Check with `git diff` |
| Same meaning (4.6) | ✅ | `git ls-files -s` always expected to succeed |
| TAB inside the `sed` pattern unchanged | ✅ | Must stay a real TAB, not spaces |
| Temporary file name doesn't clash | ✅ | `out` isn't used elsewhere, and isn't removed by `rm -f a* m*` |
| Tests pass | ✅ | `cd t && ./t6407-merge-binary.sh` → 3/3 |

**Model commit message.** Rewrite it in your own words before sending:

```text
t6407: avoid hiding git's exit code in pipes

The setup test pipes the output of "git ls-files -s" into "sed" to
prepare the expected index entries. The exit code of a pipe is that
of its last command, so if "git ls-files" fails, for example in a
build with the leak checker where git prints its output and then
exits with an error, the test does not notice and goes on with a
wrong expectation.

Write the output of "git ls-files" to a file first and run "sed" on
that file, so that a failure of "git" stops the &&-chain.

Signed-off-by: Your Name <your.email@example.com>
---
This is my microproject ("Avoid suppressing git's exit code in test
scripts"). I searched the list and found nobody working on t6407.
An earlier series made the merge steps in this test check git's exit
code ("merge tests: use test_must_fail instead of ad-hoc pattern")
but left these pipes in the setup.
```

---

## 11. Checklist before pressing send

**The code**
- [ ] Only `t/t6407-merge-binary.sh` changed (`git diff --stat`)
- [ ] Each changed line starts with exactly one TAB
- [ ] The TAB inside each `sed` pattern is still a TAB
- [ ] No blank lines added or removed
- [ ] The file still ends with a newline
- [ ] `cd t && ./t6407-merge-binary.sh` → `# passed all 3 test(s)`

**The commit message**
- [ ] Subject `t6407: …`, short, no full stop at the end
- [ ] Paragraph 1: the problem, in the present tense
- [ ] Paragraph 2: the fix, as an order (imperative)
- [ ] No "This commit", no line numbers, no greetings
- [ ] Lines wrapped at about 72 characters
- [ ] Spell-checked
- [ ] `Signed-off-by:` with my real name, the same name as in my emails

**Sending**
- [ ] Branch made from the latest `master`
- [ ] Note below `---`: microproject, list searched
- [ ] Sent as plain text (tested by sending to myself first)
- [ ] For v2+: `[PATCH v2]`, sent as a reply in the same thread, changes listed below `---`

---

## 12. Accepted patches to read

| Patch | Why read it | Link |
|---|---|---|
| t7614 (Jul 2026) | Same pattern as mine (`\| sed`), accepted at v1 | [patch](https://lore.kernel.org/git/20260715113344.3490-1-diy2903@gmail.com/) |
| t2104 (Oct 2026) | Short, accepted at v1 | [patch](https://lore.kernel.org/git/20261021033723.5265-1-herroyalpriestess@gmail.com/) |
| t8003 (Mar 2026) | "Nicely done" from Junio | [patch](https://lore.kernel.org/git/20260328132955.172262-1-vikingtc4@gmail.com/) |
| t0001 (Oct 2026) | Full v1 → v4 review journey | [v4](https://lore.kernel.org/git/pull.2260.v4.git.1793284463139.gitgitgadget@gmail.com/) |
| t1410 (Jul 2026) | v1 → v4, `test_stdout_line_count` | [v4](https://lore.kernel.org/git/20260709051229.40363-1-gatlavishweshwarreddy26@gmail.com/) |
| t3310 (Mar 2026) | v1 → v4, `test_cmp`, squashing | [v4](https://lore.kernel.org/git/20260307103631.89829-1-francescopaparatto@gmail.com/) |

---

## 13. Words used on the list

| Word | Meaning |
|---|---|
| hunk | One changed section of a file in a patch |
| reroll / iteration | Sending a new version (v2, v3 …) |
| squash | Combine several commits into one |
| trailer | A line like `Signed-off-by:` at the end of the commit message |
| three-dash line | The `---` line. Text below it is not saved in Git's history |
| upstream of a pipe | The command on the **left** of `\|` |
| queue / "Will queue" | The maintainer accepts the patch into his tree |
| next / seen / master | Git's branches: `seen` = picked up, `next` = nearly accepted, `master` = accepted |
| "What's cooking" | The maintainer's regular email listing every patch series and its status |
| CI | The automatic tests that run on every submitted patch |
| nit | A tiny, optional suggestion |
| `s/old/new/` | Shorthand in reviews for "replace *old* with *new*" |
