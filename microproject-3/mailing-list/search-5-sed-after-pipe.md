# search-5 sed after a pipe

**Search on lore.kernel.org/git:** `b:"| sed" (s:"exit code" OR s:pipe) d:2024-01-01..`

**What it is for:** Pipe-fix patches that contain a pipe into sed, which is the pattern in t6407.

| | |
|---|---|
| Emails | 144 |
| Replies | 93 |
| New messages | 51 |
| Conversations | 9 |
| First email | 2024-08-04 |
| Last email | 2026-10-30 |

"In Git?" means a patch with the same title is in Git's `master` history (checked on 3 December 2026 against history from January 2024). "no" can also mean the patch was accepted under a different title.

If the first email of a conversation is not in this download (only a later reply matched the search), the Author column shows whoever wrote the earliest email that is in the download.


## All conversations

| # | First | Last | Emails | Versions | In Git? | Tests | Subject | Author | Reviewers |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2024-08-04 | 2024-08-05 | 15 | v3 | no | t7004 | [t7004-tag: do not prepare except outside test_expect_success](https://lore.kernel.org/git/CAPig+cSAG4hcLRg9nAg7JGssm5Eh87-z4kWSu_RLgJZuzhyX8w@mail.gmail.com/) | AbdAlRahman Gad | Eric Sunshine; Junio C Hamano; Patrick Stein… |
| 2 | 2024-08-05 | 2024-08-06 | 21 | v4 | **yes** | t7004 | [t7004: Modernize the style](https://lore.kernel.org/git/xmqqzfpqzdgk.fsf@gitster.g/) | AbdAlRahman Gad | Eric Sunshine; Junio C Hamano |
| 3 | 2024-10-06 | 2024-10-07 | 63 | v7 | **yes** | t3404 | [t3404: avoid losing exit status to pipes](https://lore.kernel.org/git/CAPig+cTb4mgpXnN79UrXvjvCnqGZhaR51oZX_Ds=HwdqQYFN9w@mail.gmail.com/) | Usman Akinyemi (via GitGitGad… | (name not given); Eric Sunshine; Kristoffer … |
| 4 | 2024-10-08 | 2024-10-11 | 9 | v3 | no | t6050 | [t6050: avoid pipes in git related commands](https://lore.kernel.org/git/20241008162117.6452-1-chizobajames21@gmail.com/) | (name not given) | Chizoba ODINAKA; Eric Sunshine; Patrick Stei… |
| 5 | 2024-10-11 | 2024-10-22 | 16 | v7 | **yes** | t6050 | [t6050: avoid pipes with downstream Git commands](https://lore.kernel.org/git/xmqq8quuiq4x.fsf@gitster.g/) | (name not given) | Chizoba ODINAKA; Eric Sunshine; Junio C Hama… |
| 6 | 2026-03-26 | 2026-03-26 | 2 | v1 | **yes** | t8003 | [t8003: avoid suppressing git's exit code](https://lore.kernel.org/git/xmqq4im2sjnu.fsf@gitster.g/) | Trieu Huynh | Junio C Hamano |
| 7 | 2026-03-28 | 2026-03-28 | 2 | v1 | **yes** | t8003 | [t8003: avoid suppressing git's exit code](https://lore.kernel.org/git/20260328132955.172262-1-vikingtc4@gmail.com/) | Trieu Huynh |  |
| 8 | 2026-07-15 | 2026-07-16 | 3 | v1 | **yes** | t7614 | [t7614: avoid hiding git's exit code in a pipe](https://lore.kernel.org/git/xmqq1pd4m4ea.fsf@gitster.g/) | Shlok Kulshreshtha | Junio C Hamano |
| 9 | 2026-10-18 | 2026-10-30 | 13 | v4 | **yes** | t0001 | [t0001: avoid pipes in test scripts](https://lore.kernel.org/git/pull.2260.git.1792299301663.gitgitgadget@gmail.com/) | Srujith A Poojary (via GitGit… | Junio C Hamano; Patrick Steinhardt; Srujith … |

## Reviewer comments, conversation by conversation

Only the new text of each reply is shown (quoted lines starting with `>` are removed).
Patches show only their commit message. Follow the link to read the full email.

### 2024-08-04: t7004-tag: do not prepare except outside test_expect_success

- **Author:** AbdAlRahman Gad
- **Emails:** 15 | **Versions:** up to v3 | **In Git's history:** not found
- **Thread:** https://lore.kernel.org/git/CAPig+cSAG4hcLRg9nAg7JGssm5Eh87-z4kWSu_RLgJZuzhyX8w@mail.gmail.com/

**Commit message of the first version:**

```text
- remove whitespace after the redirect operators.

- move number of expect files prepared outside of
  test_expect_success to be inside the tests that use it.

- split some lines that have two commands into two lines
  one command each.

- turn some "<<\EOF" into "<<-\EOF" and indent their body.

- avoid using pipes in the output from "test-tool ref-store"
  and write the output to a file.

- change test_expect_success that are seperated from its name
  to be on the same line.
```

**Eric Sunshine**, 2024-08-04 ([email](https://lore.kernel.org/git/CAPig+cSAG4hcLRg9nAg7JGssm5Eh87-z4kWSu_RLgJZuzhyX8w@mail.gmail.com/)):

```text
This patch also changes bare `EOF` to `\EOF` which correctly signals
to the reader that no variable interpolation or other processing is
happening inside the here-doc body. Such a change of semantics is
significant enough that it normally warrants mention in the commit
message. In fact, often the `EOF` to `\EOF` change would be done in
its own commit. However, it's probably not worth a reroll in this
case; v3 is likely a good place to stop unless a reviewer finds a
problem which demands v4.
```

**Junio C Hamano**, 2024-08-04 ([email](https://lore.kernel.org/git/xmqqv80g5j7k.fsf@gitster.g/)):

```text
There are other "prepare for next test" remaining even after
applying this patch, though.

Good.

Good too.

The creation of $commit, holding the timestamp in $time, calling the
get_tag_header helper helper function, and addition of the message
to 'expect' file.  Moving all of them inside expect_success block is
perfectly in line with the theme of this step.

Ditto here.  In addition, there is a blank line lacking after the
above test piece and before the next one.

Ditto.

Ditto.

Ditto.

Ditto.

Ditto.

[… cut, see the email for the rest]
```

**AbdAlRahman Gad**, 2024-08-04 ([email](https://lore.kernel.org/git/a3d28946-2ec1-4388-8eab-0ac0c5298cf6@gmail.com/)):

```text
Thanks for the feedback.
I'll keep that in mind in the upcoming patches.
```

**Patrick Steinhardt**, 2024-08-05 ([email](https://lore.kernel.org/git/ZrCdDHqKfwWbr_Zn@tanuki/)):

```text
s/Modernaize/Modernize.

Also, please note that we typically wrap commit messages after 72
characters.

It would also be helpful to make the commit subject a bit more
informative. Right now you only say "redirection operation", which
doesn't really give the reader much of a clue what the commit does to
those. Better would be something like

    t7004: remove space after redirect operator

This gives the reader a much better signal of what the patch does.

Patrick
```

**Patrick Steinhardt**, 2024-08-05 ([email](https://lore.kernel.org/git/ZrCdK_DbYyxT2D5e@tanuki/)):

```text
The commit body should be a full sentence and thus should start with an
upper-case letter and end with punctuation.

I'd also drop the "-tag" from "t7004-tag" in the commit subject, as we
typically only mention the tag number.

Patrick
```

**Patrick Steinhardt**, 2024-08-05 ([email](https://lore.kernel.org/git/ZrCdME2Q7gT0KDrr@tanuki/)):

```text
Same remark here regarding the style of this commit message. I also
think that the message is both overly verbose and not telling enough at
the same point in time, because you require the reader to implicitly
derive what the change is that you are doing. Proposal:

    One of the tests in t7004 has multiple commands on a single line,
    which is discouraged. Adapt these by splitting up these into one
    line per command.

Patrick
```

**Patrick Steinhardt**, 2024-08-05 ([email](https://lore.kernel.org/git/ZrCeaU4VKxPYTPiJ@tanuki/)):

```text
Instead of what? It would help to mention that the change converts from
<<\EOF to <<\-EOF, where the latter allows us to indent the body.

I'd also suggest a commit title like "t7004: use indented here docs", as
"here doc modernizations" doesn't quite give you a hint what the
modernization looks like.

Patrick
```

**Patrick Steinhardt**, 2024-08-05 ([email](https://lore.kernel.org/git/ZrCebm52L16N2Agu@tanuki/)):

```text
We do not say "changed something to something", but rather use
imperative wording as if we were instructing the code itself to change.
So maybe something like the following:

    There are several tests in t7004 where the test description that
    follows `test_expect_success` is on a separate line, violating our
    coding style. Adapt these to be on the same line.

Patrick
```

### 2024-08-05: t7004: Modernize the style

- **Author:** AbdAlRahman Gad
- **Emails:** 21 | **Versions:** up to v4 | **In Git's history:** yes
- **Thread:** https://lore.kernel.org/git/xmqqzfpqzdgk.fsf@gitster.g/

**Commit message of the first version:**

```text
- Remove whitespace after the redirect operators.

- Move number of expect files prepared outside of
  test_expect_success to be inside the tests that use it.

- Split some lines that have two commands into two lines
  one command each.

- Turn some "<<\EOF" into "<<-\EOF" and indent their body.

- Avoid using pipes in the output from "test-tool ref-store"
  and write the output to a file.

- Change test_expect_success that are seperated from its name
  to be on the same line.
```

**Junio C Hamano**, 2024-08-05 ([email](https://lore.kernel.org/git/xmqqzfpqzdgk.fsf@gitster.g/)):

```text
As you can see from "git shortlog --no-merges --since=6.months", we
do not capitalize the first word of the title description of each
patch.

Also, I haven't looked at the individual patches, it seems the patch
is somewhoat whitespace damaged.

    $ git am -s ./+ag8-v4
    Applying: t7004: remove space after redirect operators
    .git/rebase-apply/patch:169: indent with spaces.
            git checkout stable &&
    .git/rebase-apply/patch:193: indent with spaces.
            git tag v4.0
    warning: 2 lines add whitespace errors.
    Applying: t7004: do not lose exit status to pipe
    Applying: t7004: one command per line
    Applying: t7004: do not prepare things outside test_expect_success
    .git/rebase-apply/patch:1188: indent with spaces.
            git tag v4.0
    warning: 1 line adds whitespace errors.
    Applying: t7004: use indented here-doc
    Applying: t7004: description on the same line as test_expect_success
    Applying: t7004: test description and test body seperated with backslash
    Applying: t7004: use single quotes instead of double quotes
    .git/rebase-apply/patch:133: indent with spaces.
[… cut, see the email for the rest]
```

**Eric Sunshine**, 2024-08-05 ([email](https://lore.kernel.org/git/CAPig+cSzq+6bua=T7w0M-+7+2zbzfD6ihXLkWfondZ8NbqUG4A@mail.gmail.com/)):

```text
We need to exercise a bit of caution when making this sort of change
because a "..." string differs from a '...' string in shell. For
instance, in a "..." string, interpolation occurs as the string is
scanned by the shell, whereas a '...' string is taken as a literal.
Thus, in the above, when it was using a double-quoted string,
expressions such as `$(git rev-parse HEAD)` and `$hash1` were being
evaluated and interpolated into the string _before_ the
test_expect_success() function is even called. On the other hand, with
a single-quoted string, those expression do not get evaluated when the
string is scanned, thus remain as-is when passed to
test_expect_success() as an argument, and they are evaluated only
later when test_expect_success() invokes `eval` on that argument.
Depending upon the situation, this difference in evaluation context
may have a significant impact.

As a practical example, consider a test with a body like this:

    echo nothing >nothing &&
    git add nothing &&
    git commit -m nothing &&
    hash=$(git rev-parse HEAD) &&
    ...

If this body is inside a double-quoted string, then `$(git rev-parse
HEAD)` will be evaluated and its value assigned to `hash` _before_
[… cut, see the email for the rest]
```

**Eric Sunshine**, 2024-08-05 ([email](https://lore.kernel.org/git/CAPig+cS6-gqZbJSz3wBcummyycJVudKybVZW=D33WHk-Fa9ytQ@mail.gmail.com/)):

```text
It's not just `test_tool` we care about; we also (importantly) don't
want to see `git` itself upstream of a pipe, and there are many such
instances remaining in this script. Here are some common examples:

    test $(git tag -l | wc -l) -eq 0 &&
    git cat-file tag "$1" | sed -e "/BEGIN PGP/q"
    git tag -l | grep "^tag-one-line" >actual &&
    forged=$(git cat-file tag ... | sed -e ... | git mktag) &&
    git tag -l --no-sort "foo*" | sort >actual &&

By the way, these days, rather than:

    test $(git tag -l | wc -l) -eq 0 &&

we would say:

    test_stdout_line_count = 0 git tag -l &&

which nicely avoids placing `git` upstream of a pipe.
```

**Eric Sunshine**, 2024-08-05 ([email](https://lore.kernel.org/git/CAPig+cQehwONpjnjPVJEVvviistiSLODLNx-yFBusEPaihnf+w@mail.gmail.com/)):

```text
When you reroll, it might be a good idea to explain _why_ we don't
want to run code outside of `test_expect_success`: in particular, if
such code fails for some reason, we won't necessarily hear about it in
a timely fashion (or perhaps at all). By placing all code inside
`test_expect_success` it ensures that we know immediately if it fails.

It's completely outside the scope of this particular patch, but
another modernization which could be done in a separate patch (or a
separate patch series -- it doesn't need to be part of this series)
would be to take advantage of `write_script` which eliminates some of
the boilerplate-work that the above code is doing. For instance:

    write_script fakeeditor <<-\EOF
    cp "$1" actual
    EOF

Notice that `write_script` takes care of emitting the `#!/bin/sh` line
and the `chmod +x`.
```

**Junio C Hamano**, 2024-08-06 ([email](https://lore.kernel.org/git/xmqqo765vcbu.fsf@gitster.g/)):

```text
I know it is just your finger slipping, but the variable "hash" is
not assigned to before test_expect_success is called even with the
body inside dq.

What happens is that the value of HEAD is expanded in the string
that will be evaled by test_expect_success so the 4th line in the
above becomes "hash=3469a23659d8197190d2765cf9f31dec5ab602fa &&";
as the resulting string is then eval'ed by test_expect_success,
the end result is as you descirbed, i.e., ...

... $hash does not get the name of the commit object resulting from
the "git commit" command before it.

Yes, these has to be done carefully, both for titles and bodies.

Thanks.
```

**AbdAlRahman Gad**, 2024-08-06 ([email](https://lore.kernel.org/git/3cba795c-631b-4e86-a1f2-ddefe76ef0f4@gmail.com/)):

```text
Thanks for the review. Could this be done in a separate patch series? As
modifying a patch in the beginning of a patch series requires lots of
time to adapt the rest of the series to the change.
```

**AbdAlRahman Gad**, 2024-08-06 ([email](https://lore.kernel.org/git/fa477ba6-18d2-461f-86fb-4fff75464b9c@gmail.com/)):

```text
Thanks! I'll do that in the next version.

There is only two cases in this file. I'll add a patch to the end of v5.
```

**AbdAlRahman Gad**, 2024-08-06 ([email](https://lore.kernel.org/git/749fcee3-5bb1-49ff-b476-6bb75f4b92f8@gmail.com/)):

```text
Thanks! I'll fix that and send a v5.
```

**AbdAlRahman Gad**, 2024-08-06 ([email](https://lore.kernel.org/git/207c4f3c-c444-4405-bed7-34186efa1144@gmail.com/)):

```text
Thanks for the through explanation! Should I not include this patch in
v5 as the test body is error-prune or should I revert changing the
double-quotes to single-quotes for test description and keep the changes
to the test body and send the patch with v5?
```

**Eric Sunshine**, 2024-08-06 ([email](https://lore.kernel.org/git/CAPig+cSrwb42EphyaDbV_bt=GjxTfq4rYzGf7DA86Z1=2Nqycw@mail.gmail.com/)):

```text
Ugh, you're quite correct, of course. The "and its value assigned to
`hash`" part was one of those last-moment-edits which come back to
haunt the author. That's not so much a finger slip as an outright
bungle. Thanks for catching and correcting this.

Including an actual example of the resulting string, as you did here,
does a much better job of illustrating the issue than my bungled
last-moment-edit.
```

**Eric Sunshine**, 2024-08-06 ([email](https://lore.kernel.org/git/CAPig+cQPXh-wmNYGSEX_3-C3ydF-O7k22tAx8hB_N55ZYo-aDQ@mail.gmail.com/)):

```text
Overall, the changes made by this patch are valuable since it brings
the script more in line with modern practice and because single-quotes
around the test body make it easier for readers to reason about test
behavior. Coupled with the fact that none of the tests broke by
changing the bodies from double- to single-quote, it's a good idea to
keep this patch in v5 but omit the parts which break the test
descriptions.
```

**Eric Sunshine**, 2024-08-06 ([email](https://lore.kernel.org/git/CAPig+cRQSVZrOrHUaQCG91PbWpgUEbpFVAM5sriRgTSrkCnMvg@mail.gmail.com/)):

```text
As the person doing the work and submitting the patches, you choose
how much effort to put in. If you feel that fixing all the "`git`
upstream of a pipe" problems is better left for a future
"modernization" series, then that's almost certainly fine. Since
reviewers are trying to help you polish your patches, they usually
prefer to review shorter series than longer ones anyhow. If you decide
not to make these changes, though, be sure to explain your decision in
the cover letter so that reviewers understand why such a cleanup is
missing from the current series.

Having said that, if you're not going to fix all the "`git` upstream
of a pipe" cases, then you might consider dropping this patch from the
current series since it is merely touching the "tip of the iceberg" by
fixing only these two minor cases while leaving all the more
significant cases unfixed. But other reviewers may feel differently.

If you're worried about the ripple effect of making significant
changes to this patch which sits near the beginning of the series,
then one way to sidestep the issue is to relocate this patch to the
end of the series. This is possible because, unlike many other patch
series in which there is inherent order in the patches where each
change must follow the preceding change, that is not the case with
this patch series. The specific order of patches in this series is
pretty much immaterial. So, moving this patch to the end of the series
would cause only a tiny ripple since it touches only two small chunks
[… cut, see the email for the rest]
```

### 2024-10-06: t3404: avoid losing exit status to pipes

- **Author:** Usman Akinyemi (via GitGitGadget)
- **Emails:** 63 | **Versions:** up to v7 | **In Git's history:** yes
- **Thread:** https://lore.kernel.org/git/CAPig+cTb4mgpXnN79UrXvjvCnqGZhaR51oZX_Ds=HwdqQYFN9w@mail.gmail.com/

**Commit message of the first version:**

```text
Changes since v1:

 * Added "tr -d '[:space:]'" to handle whitespace on macOS

Signed-off-by: Usman Akinyemi [email hidden]

Usman Akinyemi (2):
  [Outreachy][Patch v1] t3404: avoid losing exit status to pipes
  [Outreachy][Patch v2] t3404: avoid losing exit status to pipes

 t/t3404-rebase-interactive.sh | 71 +++++++++++++++++++++++------------
 1 file changed, 48 insertions(+), 23 deletions(-)

base-commit: 90fe3800b92a49173530828c0a17951abd30f0e1
Published-As: https://github.com/gitgitgadget/git/releases/tag/pr-git-1805%2FUnique-Usman%2Favoid_git_pipes-v1
```

**Eric Sunshine**, 2024-10-06 ([email](https://lore.kernel.org/git/CAPig+cTb4mgpXnN79UrXvjvCnqGZhaR51oZX_Ds=HwdqQYFN9w@mail.gmail.com/)):

```text
On Sun, Oct 6, 2024 at 1:33 AM Usman Akinyemi via GitGitGadget

Thanks for the submission. A few comments...

This second patch fixes problems with the first patch, but since this
is an entirely new submission, you should instead "squash" these two
patches together and then force-push them to the same branch that you
used when submitting them via GitGitGadget, and re-submit them as a
single patch. When you squash them, keep the commit message from the
first patch.

Reviewers do appreciate that you explained what changed since the
previous version, but we'd like to see that information as commentary
in the patch cover letter, not as the commit message of the patch
itself. In GitGitGadget, the way you would do so is to write this as
the "Description" of the pull-request (possibly replacing or amending
the previous description).

Some more observations below...

The reason this was failing for you was because you quoted $count. Had
you instead written:

    test 1 = $count

[… cut, see the email for the rest]
```

**Eric Sunshine**, 2024-10-06 ([email](https://lore.kernel.org/git/CAPig+cTO5_mDyEX=druLh6HkFazi=SBmDser8GdsVQP4iVaKug@mail.gmail.com/)):

```text
On Sun, Oct 6, 2024 at 1:33 AM Usman Akinyemi via GitGitGadget

Okay, makes sense.

One minor style comment below...

We wouldn't normally indent the `grep` line like this. Now that you've
dropped the patch, it would be best to lose the extra indentation, as
well:

    git cat-file commit HEAD@{2} >actual &&
    grep "^# This is a combination of 3 commits\." actual &&
    ...
```

**Eric Sunshine**, 2024-10-06 ([email](https://lore.kernel.org/git/CAPig+cTkj-wXqgLNM5hyKa9c3U3AT6L2oUpdbTg7nGUHpa=1Vg@mail.gmail.com/)):

```text
On Sun, Oct 6, 2024 at 2:31 AM Usman Akinyemi

I'm not sure which three patches you mean. Does the third patch, the
"new one on the same branch", fix problems from the earlier two
patches? Or does your third patch implement the suggestion regarding
test_line_count()?

A patch series consists of one or more patches in sequence. Patches
within a series don't conflict with one another; later patches build
upon earlier patches. You create a series of commits on a single Git
branch. When you submit that branch as a pull-request via
GitGitGadget, it turns the commits on that branch into a series of
patch emails to the Git mailing list, one per commit.

Before submitting the patches via GitGitGadget, you polish them
locally to repair any problems before submitting them for review.
Rather than making subsequent commits fix problems with earlier
commits, you instead should fix the bad commits by using "git rebase
--interactive ..." to either "fixup", "squash", or otherwise edit the
bad commits. Once you are happy with the commits, submit them. This
way, reviewers only see your polished result, not the series of steps
you made to arrive at the polished results.

You do the same thing after reviewers point out problems or ask for
changes. Edit and re-polish the existing commits to address reviewer
[… cut, see the email for the rest]
```

**Eric Sunshine**, 2024-10-06 ([email](https://lore.kernel.org/git/CAPig+cRePbX6OyE6WhFp1GEZenZyC7HFeA3188F_nErt7Gin6A@mail.gmail.com/)):

```text
On Sun, Oct 6, 2024 at 4:31 AM Usman Akinyemi via GitGitGadget

Thanks. This version of the patch looks fine.

I notice that there are still quite a few instances of `git` upstream
of a pipe remaining in t3404 even after this patch. But that's okay;
fixing all of them would have made the patch far longer and more
tiresome to review, so it is not a problem that you selectively
converted only `git show` and `git cat-file` cases. It probably would
have been helpful to reviewers if the patch's commit message mentioned
that it only converts some of the instances, but it's not worth
rerolling the patch just for that.

So, I think it makes sense to stop here and consider this microproject
successful (unless some other reviewer notices some problem or
requests some other change).
```

**Eric Sunshine**, 2024-10-06 ([email](https://lore.kernel.org/git/CAPig+cQfoMe2H=1QwnSmGNxcEG0abjfLQAC1W7tYaQiMjYvuOg@mail.gmail.com/)):

```text
On Sun, Oct 6, 2024 at 5:32 AM Usman Akinyemi

You don't have to ask permission; if you feel like converting the test
to use test_line_count(), you are welcome to do so.
```

**Usman Akinyemi**, 2024-10-06 ([email](https://lore.kernel.org/git/CAPSxiM_RKpp2_Y7HqhhFJqnavKpToViAjE3s6AiwCwUjGa8H4g@mail.gmail.com/)):

```text
Hi  Eric Sunshine,
thanks for the review. I really appreciate it. I have a couple of
doubts to clear.

My next patch should be the squash of my three patches which include
my first two patches and the new one on the same branch ?
Two patch series means two different commits on different patches ?
But, since they both depend on each other would not they lead to merge
conflict ?
Also, to be clear, "Description" is the body of the commit message if
I use the gitgitgadget while the "commit message" is the header ?

Thank you.
```

**Usman Akinyemi**, 2024-10-06 ([email](https://lore.kernel.org/git/CAPSxiM9eJafyL4NiKHCjR83ZpL8FA_6sf=SYBjqEXP6tFrTzRw@mail.gmail.com/)):

```text
Noted and thanks.
```

**Eric Sunshine**, 2024-10-06 ([email](https://lore.kernel.org/git/CAPig+cTVf=W5KXkE2iTxCSPmZjOSbmf90J_JugDuTH_xudcW2g@mail.gmail.com/)):

```text
Your observation about outdated/confusing "[foo]" annotations is
certainly something the submitter should take into consideration for
future submissions, but does not seem worthy of a reroll, IMHO. First,
`git am` will strip those off automatically, so they won't become part
of the permanent project history anyhow when/if Junio picks up the
patch. Second, asking for a reroll for something which does not impact
the correctness of either the patch or the commit message just makes
busy-work for the submitter and wastes reviewer time (which is a
limited resource on this project). Third, the point of a microproject
is to expose the submitter to the workflow of the Git project and to
the review process, and for reviewers to see how the submitter
responds. That goal has already been achieved in this case, and
rerolling for something so minor provides no additional benefit in
that regard.
```

**Usman Akinyemi**, 2024-10-06 ([email](https://lore.kernel.org/git/CAPSxiM99CoYzC04-OKRdmddHv2_=9GBgTCJeSEACZ=jQm5gLsA@mail.gmail.com/)):

```text
Thanks, I really appreciate your explanation. Thank you very much. By
the third patch, I meant the new one which I will be adding.

Thanks for this. I will submit the first patch, get feedback then
approach the second one.
```

**Usman Akinyemi**, 2024-10-06 ([email](https://lore.kernel.org/git/CAPSxiM-=wtsd_XH3FY+C+1V_MwNkiMtRDwOKQH4r+6Cfj5Vydw@mail.gmail.com/)):

```text
Thanks Eric Sunshine, I appreciate your time and review. I am more
eager to continue working on it after review from the others. And also
would like to work on the test_line_count also if permitted. Thank you
very much.
```

**Usman Akinyemi**, 2024-10-06 ([email](https://lore.kernel.org/git/CAPSxiM-bx7KdhP0OyajfiTczg-WqiJDPso1EAxLzntLqcuOUkA@mail.gmail.com/)):

```text
Hello,

I really appreciate all the maintainers for their help and time.

I am a bit confused now, I am already working on converting the
test_line_count right now. Can I update the patch or do something
regarding the first patch ?

Thank you.
```

**Usman Akinyemi**, 2024-10-06 ([email](https://lore.kernel.org/git/CAPSxiM85QuiJK+0HYDPT-4-hoBpeZ42uzG+ZoMdPEZYC1C_yZw@mail.gmail.com/)):

```text
Thanks Shejialuo and Eric, I really appreciate both of your time and
help. I am not frustrated at all and I see any changes as a perfect
opportunity to learn something new. I have also learned from my
mistake and your guidance and would keep it in mind for future
submissions.

In that case, I will send the second patch.
Thank you.
```

**Usman Akinyemi**, 2024-10-06 ([email](https://lore.kernel.org/git/CAPSxiM_+LCH04ZbTZm8oZWDc=Mz2JNJ_Uw7u+gO4e_ie4yPw5g@mail.gmail.com/)):

```text
Thanks very much Jialuo,

My understanding of this, kindly tell me if I am wrong.

1. Make a new commit for test_line_count on the same branch right ?
2. I should remove the "Outreachy][Patch v1]" in the first patch to
enhance the commit message right?

Thank you.
```

**Usman Akinyemi**, 2024-10-06 ([email](https://lore.kernel.org/git/CAPSxiM9eExGxy5biEr_23tCKXaUQg=tsD57VR7e2SVdvVJR+Kg@mail.gmail.com/)):

```text
Hello,

Kindly, help take a look if this is okay now.

Also, I wanted to change this also to use test_line_count,
 test 0 = $(grep -c "^[^#]" < .git/rebase-merge/git-rebase-todo)

 But, I tried a different approach and the test kept failing.

Similar as

git show >output &&
count=$(grep NEVER output | wc -l) &&
test 0 = $count &&

Thank you.

On Sun, Oct 6, 2024 at 4:06 PM Usman Akinyemi via GitGitGadget
```

**Usman Akinyemi**, 2024-10-06 ([email](https://lore.kernel.org/git/CAPSxiM-jKgsuqkF_aHDJxiTz0FWwuT==FYxJPKUP0O_wwDahEg@mail.gmail.com/)):

```text
Thanks for this. I will definitely take note of this next time. Thank you.

On Sun, Oct 6, 2024 at 4:21 PM Kristoffer Haugsbakk
```

**Kristoffer Haugsbakk**, 2024-10-06 ([email](https://lore.kernel.org/git/92496582-8414-4d5b-8883-8b0a0b3c0988@app.fastmail.com/)):

```text
You don’t have to sign off on your cover letter.  Just the patches. :)

Of course do what you prefer.
```

**Kristoffer Haugsbakk**, 2024-10-06 ([email](https://lore.kernel.org/git/5a0f09e0-d181-44e8-ab04-5b544bddd21a@app.fastmail.com/)):

```text
Nice commit message.
```

**shejialuo**, 2024-10-06 ([email](https://lore.kernel.org/git/ZwJwsuf5ZOKiWbS1@ArchLinux/)):

```text
[snip]

Except that, the commit title should not either include
"[Outreachy][Patch v1]" here. From these two reasons, I think we should
reroll the patch.

Thanks,
Jialuo
```

**shejialuo**, 2024-10-06 ([email](https://lore.kernel.org/git/ZwKCxHzbWxNQ92KR@ArchLinux/)):

```text
Thanks for your detailed explanation here. I don't know that "git am"
could strip those off automatically. I thought the maintainer would
delete "[foo]" manually. So, my main intention here is that I want the
submitter to make it more perfect to reduce the overhead of the
maintainer and also pay attention to this for further submissions.

And from my perspective, the reroll would not bring much overhead for
the submitter, so I expressed my words in the previous email. I know you
concerned that my words would frustrate the Usman. And I wanna say this
is not my intention here. I think Usamn has already done a great job for
this microproject to understand the workflow of the Git project. So,
actually we are on the same boat here.

Let me withdraw my previous words ("We should reroll the patch"). This
patch is good and don't need a reroll.

Thanks,
Jialuo
```

**shejialuo**, 2024-10-06 ([email](https://lore.kernel.org/git/ZwKKhzbeyQ5e_H9Q@ArchLinux/)):

```text
Hi Usman:

I have just scanned the review from Eric.

If you decide to do this. As Eric has commented in [1], you should add a
new commit (a new patch) followed by current patch to convert to the
`test_line_count`. Then you should re-send the series to the mailing
list. And thus you could enhance the commit message of the first patch.
If you do not decide to do this (the current patch is enough for the
microproject), you don't need to reroll for the minor things.

So, you should never update the current patch for converting the test
using `test_line_count`. Instead, create a new commit to do this. and
BTW you could change the commit message of the first patch if you want.

Thanks,
Jialuo

[1] https://lore.kernel.org/git/CAPig+cTb4mgpXnN79UrXvjvCnqGZhaR51oZX_Ds=[email hidden]/
```

**shejialuo**, 2024-10-06 ([email](https://lore.kernel.org/git/ZwKSR48mlSME9J0w@ArchLinux/)):

```text
For 1, it is correct. For 2, if you decide to change the commit message
of the first patch, you should also follow the advice from Eric in [1].

[1] https://lore.kernel.org/git/[email hidden]/
```

**Eric Sunshine**, 2024-10-07 ([email](https://lore.kernel.org/git/CAPig+cQHqXrhBQbTx0msqzhNpeK1Uzv2XKZ2SmTmgaFiCcktZQ@mail.gmail.com/)):

```text
Okay, that makes sense. Fortunately, the behavior of git-am means that
we don't have to worry about that particular issue.

It's true that I try to be careful to avoid asking submitters to do
unnecessary work, but my bigger concern is that there are many patches
being submitted but very few people reviewing them, so it is a good
idea to avoid piling more work on reviewers if possible.

By the way, I appreciate that you are helping to review patches on
this list; not just this series, but also larger and more complicated
series such as the one for making git-worktree employ relative paths.

Agreed.
```

**Eric Sunshine**, 2024-10-07 ([email](https://lore.kernel.org/git/CAPig+cQ1xC9ky8+NZO0ywmYAa6Vxe2ZUbs_Ae4OTTcWM8tHY_Q@mail.gmail.com/)):

```text
On Sun, Oct 6, 2024 at 12:18 PM Usman Akinyemi

What is the actual error you encountered?

By the way, we have a handy function, test_must_be_empty(), which can
be used if you expect the output to not contain anything. As an
example:

    git show >output &&
    grep NEVER output >actual &&
    test_must_be_empty actual
```

**Eric Sunshine**, 2024-10-07 ([email](https://lore.kernel.org/git/CAPig+cR7w-ZgkN8qDe+_zy_WJi6puoLVk9Wk+9TRuzW_-dAA=A@mail.gmail.com/)):

```text
On Sun, Oct 6, 2024 at 12:06 PM Usman Akinyemi via GitGitGadget

Thanks. Both patches in this series look fine.

Let's consider this a successfully-completed microproject.
```

**Eric Sunshine**, 2024-10-07 ([email](https://lore.kernel.org/git/CAPig+cTGESaCMfCzP7Zt3Y6JmG_uroCn1cd6_12W1QKLU7hk8A@mail.gmail.com/)):

```text
Thanks. I was just about to respond with the same answer. As a bit of
extra explanation, the &&-chaining means that every command in the
chain must return "success" (status 0), but the return code of `grep`
depends upon whether or not it matched any lines. In this case, it
returned non-zero which caused the test to fail.
```

**Usman Akinyemi**, 2024-10-07 ([email](https://lore.kernel.org/git/CAPSxiM9Z3q5Oz0PkadC72J0cU2F9D8Rh5eAtNz7aZoUZxp6PUA@mail.gmail.com/)):

```text
Thanks for your review, I really appreciate it. I tried this approach,
but I was getting this particular error for the testing.

not ok 32 - multi-fixup does not fire up editor
#
# git checkout -b multi-fixup E &&
# base=$(git rev-parse HEAD~4) &&
# (
# set_fake_editor &&
# FAKE_COMMIT_AMEND="NEVER" \
# FAKE_LINES="1 fixup 2 fixup 3 fixup 4" \
# git rebase -i $base
# ) &&
# test $base = $(git rev-parse HEAD^) &&
# git show >output &&
# grep NEVER output >actual &&
# test_must_be_empty actual &&
# git checkout @{-1} &&
# git branch -D multi-fixup
#
Below is the particular test case

test_expect_success 'multi-fixup does not fire up editor' '
git checkout -b multi-fixup E &&
base=$(git rev-parse HEAD~4) &&
[… cut, see the email for the rest]
```

**Usman Akinyemi**, 2024-10-07 ([email](https://lore.kernel.org/git/CAPSxiM-Lm-1AvpFuEOtYuA2rDEJ0PY9YTV9SwahW0vBdRdjeGA@mail.gmail.com/)):

```text
Thank you very much for the review. I really appreciate it. I had to
make this separate commit as recommended in the resources you provided
and reviews from other reviewers.
```

**Patrick Steinhardt**, 2024-10-07 ([email](https://lore.kernel.org/git/ZwN3sz_gPGqKAWqO@pks.im/)):

```text
Please note that we tend to not top-post on this mailing list. Instead,
your reply should be either inline in the quoted parts in case you want
to reply to individual parts of it, or below the quoted part as others
are doing :)

Patrick
```

**Patrick Steinhardt**, 2024-10-07 ([email](https://lore.kernel.org/git/ZwN6BNPHiXyKGd1t@pks.im/)):

```text
Well-described.

One thing to note is that it would be preferable to use `test_grep`
instead of `grep` here. `test_grep` brings in some additional benefits
over plain `grep` like better diagnosis of issues, and it would also
print the file if things didn't match. That makes it way easier e.g. in
our CI to see what the actual output was.

There is no need to reroll this patch series just because of that
though, as your changes are a strict improvement by themselves already.
But if you do end up rerolling it would be nice to incorporate this.

I was wondering whether the following might be nicer:

    git show >output &&
    grep ONCE output >output.filtered &&
    test_line_count = 1 output.filtered

But after seeing this I don't strongly lean into one or another
direction. So please feel free to use either your current or my proposed
style, I'm fine with either.

Nice cleanups while at it.

Patrick
```

**Patrick Steinhardt**, 2024-10-07 ([email](https://lore.kernel.org/git/ZwN6D_-Ak1FoE0ix@pks.im/)):

```text
Oh, you already do the change I proposed on the first commit. It's a bit
funny that we first change things one way and then touch it up again in
another commit as it leaves the reviewer wondering for a bit.

But I guess that's okay, especially for a microproject. So overall I
don't see a strong reason to reroll this series, thanks!

Patrick
```

**Usman Akinyemi**, 2024-10-07 ([email](https://lore.kernel.org/git/CAPSxiM9=CzKzjjQCmqeyt5mNf4jFMTwNzN7pzPhAgbLsM8Um+g@mail.gmail.com/)):

```text
Thanks Eric and Partrick. Thanks for the explanation. I will update
the patch then.
```

**Usman Akinyemi**, 2024-10-07 ([email](https://lore.kernel.org/git/CAPSxiM-b3aNRWM7+aYX83NUnYdVvJ3O1Hm30KhkXCMccmTF0Xw@mail.gmail.com/)):

```text
Since, I am updating a patch. I will update this commit message also.
Thank you for the review.
```

**(name not given)**, 2024-10-07 ([email](https://lore.kernel.org/git/b4a725aa-eb90-4640-8e45-b24b9f89eab6@gmail.com/)):

```text
Hi Usman

This is a good description of the reason for making this change.

This patch seems to fix all of the instances of "git show" rather than
some. It also fixes a few instances of "git cat-file" (note there is no
trailing "s" in the command name). It is not immediately clear to me why
those instances of "git cat-file" were selected for conversion but not
others. However they are a worthwhile improvement and converting them
all in this patch would make it bit too big to comfortably review so I'm
happy with the changes as they are.

The patch itself looks good.

Thanks

Phillip
```

**(name not given)**, 2024-10-07 ([email](https://lore.kernel.org/git/75485b2f-4ce4-40f4-bed2-343b3adc830e@gmail.com/)):

```text
Hi Patrick

It looks like Eric suggested making this change in a separate patch.
While they could perhaps be made in the same patch fixing the pipelines
and using test_line_count are essentially independent changes so I think
splitting them into two patches is good practice and makes sense from
pedagogical point of view.

Best Wishes

Phillip
```

**Patrick Steinhardt**, 2024-10-07 ([email](https://lore.kernel.org/git/ZwOW96K1_12Kzefo@pks.im/)):

```text
That makes sense. The expectation here is that `output` shouldn't
contain the string "NEVER" at all. And as grep(1) would fail when it
doesn't find a match the whole test would fail like this. So the below
would likely be the best solution.

Patrick
```

**Usman Akinyemi**, 2024-10-07 ([email](https://lore.kernel.org/git/CAPSxiM8UFdS_T5CHSOUPt6ax=i1KuNf7-9XWnNeQQCtOiR6KCg@mail.gmail.com/)):

```text
Thanks for the review. I think it is better to fix it now. I already
did. Thank you.
```

**Usman Akinyemi**, 2024-10-07 ([email](https://lore.kernel.org/git/CAPSxiM8FpPyCgvRqrH1gEhZEskGRAeBO_2+_1FamTHaezr9+Cw@mail.gmail.com/)):

```text
Thank you very much and I appreciate all the guidance from all
reviewers. I Learned a great lot of new things.
Going forward, what should be my next step? Can I work on other tasks
now or wait for this to be merged? Are there any other things also
expected from my side as an outreachy applicant ? Thank you  very
much.
```

**Usman Akinyemi**, 2024-10-07 ([email](https://lore.kernel.org/git/CAPSxiM8cpX9NYB02fAPA7WbLsLrvmFfsE2=VN=Ncguif7mQN9Q@mail.gmail.com/)):

```text
Thanks a lot, I really appreciate it.
```

**Patrick Steinhardt**, 2024-10-07 ([email](https://lore.kernel.org/git/ZwO30-cFO9w3frca@pks.im/)):

```text
The title of this commit still has the "[Outreachy][Patch v1]" prefix
that you likely want to remove.

I think this line got here by accident :)

We do not use a space after redirects, so this should be
"<.git/rebase-merge/done" and ">actual".

Other than that this patch looks good to me, thanks!

Patrick
```

**Patrick Steinhardt**, 2024-10-07 ([email](https://lore.kernel.org/git/ZwO96ACW05R_9DPb@pks.im/)):

```text
There's still the space between `<` and `.git/rebase-merge/git-rebase-todo`.
But overall this version looks good enough to me, so I don't think this
requires a reroll. Thanks!

Patrick
```

**Patrick Steinhardt**, 2024-10-07 ([email](https://lore.kernel.org/git/ZwPCDAjeQVf4VFc_@pks.im/)):

```text
Thanks, this version looks good to me now.

Patrick
```

**Patrick Steinhardt**, 2024-10-07 ([email](https://lore.kernel.org/git/ZwPG3QHarKerpN3K@pks.im/)):

```text
For now I'd recommend to wait a couple of days until the patch series
you have sent gets picked up by Junio and merged to `next`. You should
watch out for the "What's cooking?" reports that he sends out every
couple days and observe how your topic progresses in it. Note that
things may go a bit slower right now due to the pending Git v2.47
release, so it may take a while before he picks your topic.

When things go smoothly: congrats, you have checked the first box and
have successfully completed your microproject :) I'd recommend to keep
on reading the mailing list to get familiar with how things work over
here and get some familiarity with the code in question.

You are of course free to send additional patches, but this is not a
requirement. If you still want to do so I'd recommend to not pick up a
microproject, but try to find a work item on your own, e.g. by searching
for "#leftoverbits" in our mailing list. The reason for why I don't
recommend to pick up another microproject is so that other applicants
have items to work on, and it decreases the likelihood that your changes
collide with the work of another intern.

Patrick
```

**Usman Akinyemi**, 2024-10-07 ([email](https://lore.kernel.org/git/CAPSxiM_eyWJAfFV7jZzerBZaG1RY3h78rd+hVcRBUjdgGtCkrg@mail.gmail.com/)):

```text
Thanks for the review. I just improved the commit subject now.
Thanks Philip.
```

**Phillip Wood**, 2024-10-07 ([email](https://lore.kernel.org/git/4f79f144-9f48-4fbe-b646-2d146e57606a@gmail.com/)):

```text
Hi Usman

I missed this when I read the earlier version of this series but our
commit subjects use the imperative so we would say

     t3403: employ test_line_count() to replace test

or

     t3404: replace test with test_line_count()

I agree with Patrick that we should let this series settle for a couple
of days to allow others to comment before sending any new version.

This series is looking good, congratulations

Phillip
```

### 2024-10-08: t6050: avoid pipes in git related commands

- **Author:** (name not given)
- **Emails:** 9 | **Versions:** up to v3 | **In Git's history:** not found
- **Thread:** https://lore.kernel.org/git/20241008162117.6452-1-chizobajames21@gmail.com/

**Commit message of the first version:**

```text

In pipes, the exit code of a chain of commands is determined by
the downstream command. For more accurate info on exit code tests,
write output of upstreams into a file.

Signed-off-by: Chizoba ODINAKA <[email hidden]>
```

**Patrick Steinhardt**, 2024-10-09 ([email](https://lore.kernel.org/git/ZwYwm2-ixmyYVqo8@pks.im/)):

```text
Nit: it isn't really about accuracy, but rather about losing the return
code entirely. I'd also mention as part of your observation that t6050
still contains this pattern, which isn't currently obvious from just
reading the commit message standalone.

I'd also propose the following subject: "t6050: avoid pipes with
downstream Git commands", which reflects the fact that Git commands can
be at the end of the pipe without much of an issue.

We don't typically chain multiple commands on the same line, as it
becomes hard to read very fast. So these should all be split across
multiple lines. The same is true for other tests you have converted.

Furthermore, I'd recommend to replace "grep" with "test_grep", which is
a convenience wrapper that provides more context in case the grep might
have failed. It would for example output the contents of "actual", which
helps quite a lot in the context of failing CI jobs.

Thanks!

Patrick
```

**Chizoba ODINAKA**, 2024-10-10 ([email](https://lore.kernel.org/git/CACwP9ar1MtZYK06RsRre5d7Zo-OtNdUvqFwpxjcHVvYuzWS4Dg@mail.gmail.com/)):

```text
Thanks Patrick for the review, and for pointing this out, I totally
agree with you.
And I will effect this proposal the next change.

I made these recommended changes.

Thank you.
Chizoba
```

**Phillip Wood**, 2024-10-10 ([email](https://lore.kernel.org/git/90dea722-0762-4a37-a216-6883f4889c67@gmail.com/)):

```text
Hi Chizoba

I would perhaps say "final command" rather than "downstream command" as
in a pipeline "cmd1 | cmd2 | cmd3" cmd2 and cmd3 are downstream of cmd1
but it is the exit code of cmd3 that will be used

We're interested in checking the exit code of git, but not other
commands so it would be helpful to make that clear. Usman's patch [1]
has a good explanation of this.

This patch also changes instances of "grep" to "test_grep" so the commit
message needs to explain the reason for that change which is that it
gives a better debugging experience if the test fails.

The patch is looking pretty good, most of the conversions look correct.
I've left a few comments below

[1]
https://lore.kernel.org/git/[email hidden]

You don't need to repeat this command now that we are saving the output
of "git cat-file commit $HASH2"

We can drop this line for the same reason as above

[… cut, see the email for the rest]
```

**Chizoba ODINAKA**, 2024-10-10 ([email](https://lore.kernel.org/git/CACwP9aqEoRchNN-4iuSxrhtt5k-yHMsjmyQjaG9uV4xUsQ7geg@mail.gmail.com/)):

```text
Hi Philip,
Yes, final command is a more appropriate explain.
I just read that sentence again, it obviously needs some clarity. "In order not
to miss the exit code of any Git command, avoid using pipe and write
output into a file"
has more clarity. I will look up on Usman's patch [1], before my next changes.

I had included that in my "Changes in v2", appended beneath my "Sign-off-by".
"Changes in v2:
- split multiple commands chain on the same line across multiple line,
  for easier readability
- replace "grep" with "test_grep", for more context in case of a "grep"
  failure"
Maybe it was not so obvious that you didn't notice, or it is not the
traditional way of including it.

Thanks Philip for the review, I will make the needed changes in my
next patch. And look into
the index-pack proposal in a new patch, since it is outside this scope.

Thanks
Chizoba
```

**(name not given)**, 2024-10-11 ([email](https://lore.kernel.org/git/712557bd-f3f1-4489-95df-a55f90f1dbda@gmail.com/)):

```text
Hi Chizoba

It's great that you listed the changes between versions below the "---"
line - that is really helpful for reviewers. However those comments are
not part of the commit message when the patch is applied. It is
important for the commit message to explain the reasons for all the
changes in a patch so that someone reading it later can understand why
the change was made. Therefore the grep->test_grep change should be
explained in the commit message. In general one should avoid making
unrelated changes in the same commit. In this case I think one can argue
that the changes are small enough that combining them is fine.

That's great, I look forward to reviewing it

Let's finish this patch first. I'm not sure what the best way to improve
that test is at the moment.

Best Wishes

Phillip
```

**Eric Sunshine**, 2024-10-11 ([email](https://lore.kernel.org/git/CAPig+cRLdzAEA-G=L81yR9dmm8Y-5VEU7ybyohKmbq9=0bDUaQ@mail.gmail.com/)):

```text
Isn't this conversion broken? The `sort` command emits the sorted
content to its standard output stream; it does not sort the file in
place. So this is doing the sort but then simply throwing the output
away, not capturing it to a file for comparison via `test_cmp`.
```

### 2024-10-11: t6050: avoid pipes with downstream Git commands

- **Author:** (name not given)
- **Emails:** 16 | **Versions:** up to v7 | **In Git's history:** yes
- **Thread:** https://lore.kernel.org/git/xmqq8quuiq4x.fsf@gitster.g/

**Commit message of the first version:**

```text

In pipes, the exit code of a chain of commands is determined by
the final command. In order not to miss the exit code of a failed
Git command, avoid pipes instead write output of Git commands
into a file.
For better debugging experience, instances of "grep" were changed
to "test_grep". "test_grep" provides more context in case of a
failed "grep".

Signed-off-by: Chizoba ODINAKA <[email hidden]>
```

**Junio C Hamano**, 2024-10-11 ([email](https://lore.kernel.org/git/xmqq8quuiq4x.fsf@gitster.g/)):

```text
I'd suggest looking at your commit title again.  "with downstream
Git commands" sounds like the git being tested is at the tail, not
in front, of a pipeline, which would be perfectly OK arrangement to
see what its exit status is.

The updated patch does indeed use such a construct, e.g.

here.

    Subject: [Outreachy][PATCH v3] t6050: don't lose exit status of Git to pipes

or something, perhaps.

Other than that, looking very good.  Big thanks to all of you.
```

**Junio C Hamano**, 2024-10-11 ([email](https://lore.kernel.org/git/xmqqzfnaedh6.fsf@gitster.g/)):

```text
Good eyes.
```

**Eric Sunshine**, 2024-10-12 ([email](https://lore.kernel.org/git/CAPig+cSRJXoZfXdBmWt8md78t-6c2NBjeR=PK=RaKqLoCjxXMw@mail.gmail.com/)):

```text
Although `sort -o` is POSIX, it may not be supported by all platforms
on which Git is built. Moreover, as far as I can tell, `sort -o` is
not used at all in the Git test suite, so we should be wary of using
it here. Therefore, rather than introducing a novel use of this
command, which might possibly break on some platform, instead stick
with what is known to work without problem:

    git replace -l --format medium >output &&
    sort output >actual &&
```

**Chizoba ODINAKA**, 2024-10-12 ([email](https://lore.kernel.org/git/CACwP9aoDGN_Oaw3-JyjyaH-jKO5wbFYhkeJrV4gTRr2TcRfE1g@mail.gmail.com/)):

```text
Fixed. Thanks Eric.
```

**Phillip Wood**, 2024-10-14 ([email](https://lore.kernel.org/git/879cac32-f59c-4adb-973e-4a8fc1770f8e@gmail.com/)):

```text
Hi Chizoba

It's really helpful to list the changes like this, but please do so
below the "---" line so it does not become part of the commit message
when the patch is applied. The range-diff looks good, with a fixed up
commit message I think we can declare victory for this microproject.

Best Wishes

Phillip
```

**Chizoba ODINAKA**, 2024-10-14 ([email](https://lore.kernel.org/git/CACwP9aq-F=-y32h2-maiEtJ4rJgG0k5VdzVodnjFrCvKJLEuGQ@mail.gmail.com/)):

```text
Fixed.

Thanks Philip
```

**Taylor Blau**, 2024-10-14 ([email](https://lore.kernel.org/git/Zw2T3PmdbgRGrIdF@nand.local/)):

```text
Nit: it looks like there is an extra space between the closing '"' quote
character and the filename 'actual'.

Hmm. In other instances, actual seems like an OK name choice, but here I
wonder if 'in' would be more appropriate, since we're feeding it as
input to another Git command.

Other than those couple of comments, these all look pretty reasonable to
me.

Thanks,
Taylor
```

**Chizoba ODINAKA**, 2024-10-15 ([email](https://lore.kernel.org/git/CACwP9aqecUKmN37JYW2qYRhe6nw-Owp5Cp-6Xjb1k7=_zaYmbQ@mail.gmail.com/)):

```text
Hi Taylor

Thanks for spotting this out. I will fix this up in the next patch.
Given that it's actually (puns intended) an output from the Git command in the
preceding line, isn't a neutral name, like 'actual' a better choice than 'in'.
Thanks for the comments.
Chizoba
```

**Chizoba ODINAKA**, 2024-10-22 ([email](https://lore.kernel.org/git/CACwP9apQ0mwpw13K5N8PVMcBZrSrYWH4ry_abH8RPrNo8A3WbA@mail.gmail.com/)):

```text
Hi

This patch version has implemented all recommended changes.
Thanks
Chizoba
```

**Patrick Steinhardt**, 2024-10-22 ([email](https://lore.kernel.org/git/Zxcx6otjnmn6LLJ4@pks.im/)):

```text
Thanks, this version looks good to me!

Patrick
```

**Taylor Blau**, 2024-10-22 ([email](https://lore.kernel.org/git/ZxfXVvPtpT7SN10s@nand.local/)):

```text
Thanks, both. Let's start merging this one down.

Thanks,
Taylor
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

