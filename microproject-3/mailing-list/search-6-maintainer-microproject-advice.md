# search-6 maintainer microproject advice

**Search on lore.kernel.org/git:** `f:gitster s:microproject d:2025-01-01..`

**What it is for:** Conversations in which the maintainer (Junio C Hamano) wrote about microprojects.

| | |
|---|---|
| Emails | 52 |
| Replies | 27 |
| New messages | 25 |
| Conversations | 9 |
| First email | 2025-01-31 |
| Last email | 2026-11-06 |

"In Git?" means a patch with the same title is in Git's `master` history (checked on 3 December 2026 against history from January 2024). "no" can also mean the patch was accepted under a different title.

If the first email of a conversation is not in this download (only a later reply matched the search), the Author column shows whoever wrote the earliest email that is in the download.


## All conversations

| # | First | Last | Emails | Versions | In Git? | Tests | Subject | Author | Reviewers |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2025-01-31 | 2025-02-03 | 4 | v1 | no | t6423 | [Test Script t6423 Microproject](https://lore.kernel.org/git/xmqqjzaa4g6m.fsf@gitster.g/) | ayu-ch | Ayush Chandekar; Junio C Hamano |
| 2 | 2025-03-08 | 2025-03-12 | 7 | v1 | no |  | [Microproject: Updating Documentation](https://lore.kernel.org/git/xmqqo6ybb48p.fsf@gitster.g/) | JAYATHEERTH K | Junio C Hamano; Karthik Nayak; Mahendra Dani |
| 3 | 2026-02-26 | 2026-02-26 | 2 | v1 | no | t7605 | [Introduction - Mansi, microproject t7605](https://lore.kernel.org/git/CAO_P5U2ePS55_w2OiipW48AwMhvTJZtZnYVJqKuJdXRZhztazg@mail.gmail.com/) | Mansi Maanu | Junio C Hamano |
| 4 | 2026-03-10 | 2026-03-10 | 2 | v1 | no |  | [Question about microprojects for GSoC](https://lore.kernel.org/git/CABWZVhraW4zD132R0iv1uhBwS=uuQZduksCCYN_+4+OcBKBodQ@mail.gmail.com/) | MOHAMED AYMAN | Junio C Hamano |
| 5 | 2026-03-28 | 2026-03-31 | 24 | v1 | **yes** | t0100,t1400,t2206,t3412,t3701… | [Microproject: avoid suppressing git's exit code](https://lore.kernel.org/git/xmqqpl4nh3b3.fsf@gitster.g/) | Trieu Huynh | Junio C Hamano; Karthik Nayak; Tian Yuchen |
| 6 | 2026-10-13 | 2026-10-16 | 4 | v1 | no |  | [describe: pluralize tag/commit count messages](https://lore.kernel.org/git/20261013204351.428800-1-antekborowski11@gmail.com/) | Antoni Borowski | Jeff King; Junio C Hamano |
| 7 | 2026-10-16 | 2026-10-16 | 2 | v2 | no |  | [describe: do not translate --debug output](https://lore.kernel.org/git/xmqqpkx9fq8o.fsf@gitster.g/) | Antoni Borowski | Junio C Hamano |
| 8 | 2026-10-29 | 2026-11-02 | 5 | v1 | no | t0081 | [Microproject idea: modernize a file-existence check in t/t0081-find-p…](https://lore.kernel.org/git/CAFpMFfA17dnuLSRt97BrM0u3cHAifJybr_Zc2ahr_zq2nspgsw@mail.gmail.com/) | Immaculate Mecha | Junio C Hamano; Okhuomon Ajayi |
| 9 | 2026-11-06 | 2026-11-06 | 2 | v2 | no |  | [describe: do not translate --debug output](https://lore.kernel.org/git/xmqq7bipbcqq.fsf@gitster.g/) | Junio C Hamano |  |

## Reviewer comments, conversation by conversation

Only the new text of each reply is shown (quoted lines starting with `>` are removed).
Patches show only their commit message. Follow the link to read the full email.

### 2025-01-31: Test Script t6423 Microproject

- **Author:** ayu-ch
- **Emails:** 4 | **Versions:** up to v1 | **In Git's history:** not found
- **Thread:** https://lore.kernel.org/git/xmqqjzaa4g6m.fsf@gitster.g/

**Commit message of the first version:**

```text
Hello everyone,
I am Ayush Chandekar, a second-year undergraduate student at IIT Roorkee.
I've been using Git ever since I started learning about development. When I
started out, I used to solve some problems/exercises related to git. It was
very crucial for getting better and now as I'm looking forward to start my
contribution to open source, I find Git! I read almost all the docs on the website, blogs
and tried to understand as much code as I can. I just want to take a moment
to appreciate how great all the documentation is. It's honestly the best
I've ever seen out of any org. It developed an urge of giving back to git
after I'd spent so much time developing things. I even started a small
project of making my own git (obviously mini version).

Coming to the topic, I saw that we need to submit a microproject, and I
started to find my microproject. I stumbled upon the thread which mentioned
skip bitmap traversal for --left-right in git rev-list. I tried to
```

**Junio C Hamano**, 2025-01-31 ([email](https://lore.kernel.org/git/xmqqjzaa4g6m.fsf@gitster.g/)):

```text
Welcome.

The why our "microprojects" are designed to be technically too
trivial is because we want to get the formality and the process
behind as early as possible.  If you look at the output of "git log
--no-merges -200" (and the equivalent "git shortlog") from our
recent past, you may notice that a contributor must adopt certain
discipline in writing commits for this project, including but not
limited to:

 - to be familiar with and adhere to the coding guidelines;

 - to choose the right granularity to make commits;

 - to write the proposed commit log message clearly and in the same
   style as existing commits;

 - other formalities like signing off your patches.

It is expected that a microproject submission would never be perfect
in the first attempt.  Do not let it discourage you if you received
review comments that point out the differences between what you did
in your microproject submission and what we expect to see in our
patches.  During the "send patches -> get review comments -> send
updated patches -> ..." cycle, you'll learn the proper interaction
[… cut, see the email for the rest]
```

**Ayush Chandekar**, 2025-02-02 ([email](https://lore.kernel.org/git/CAE7as+YC-u84ef=LRP-FB_0ApJbaP6Le6k6QrV58itiGMHsk1Q@mail.gmail.com/)):

```text
Thank you so much for your response!
I also deeply apologize for the lack of etiquette. I will submit another patch
which is the same but follows the guidelines.

Thanks for the feedback

Regards,
Ayush
```

**Junio C Hamano**, 2025-02-03 ([email](https://lore.kernel.org/git/xmqqldun2czo.fsf@gitster.g/)):

```text
Nothing to apologize for, and I certainly did not see any lack of
netiquette.  Each community has its peculiar procedure, and the
microproject time is an opportunity for both sides, i.e. the
established members of the community and the newcomers, to meet in
the middle and learn to work together better.

Thanks.
```

### 2025-03-08: Microproject: Updating Documentation

- **Author:** JAYATHEERTH K
- **Emails:** 7 | **Versions:** up to v1 | **In Git's history:** not found
- **Thread:** https://lore.kernel.org/git/xmqqo6ybb48p.fsf@gitster.g/

**Commit message of the first version:**

```text
Hey Git community, I'm Jayatheerth (he/him) you can call me Jay.

I'm pretty new to open source and since I know C, Python, Rust and
Shell scripting and experience with Git, I wanted to contribute to Git
itself.
I always wanted to contribute to open source code as I use them on a
daily basis and I would love to stay even after GSOC...

So I had a question. I went through the documentation in Git source
code as I'm new to Git and I found that there were several outdated
elements and issues.

Since Git suggests starting with a small microproject I wanted to ask
for advice if updating MyFirstContribution.adoc would be a good micro
project or am I looking in the wrong way?
```

**Junio C Hamano**, 2025-03-08 ([email](https://lore.kernel.org/git/xmqqo6ybb48p.fsf@gitster.g/)):

```text
All good suggestions, but we also welcome students who try to
scratch their own itch, as long as it is small enough to be suitable
as a microproject material.  And it is fine to ask if doing X
qualifies as a microproject or if it is too involved.

The primary objective for a micro-project is to get used to the
workflow, i.e. working with the community mainly via this mailing
list, how you explain your changes in your proposed commit log
message, how to work with those who gave you reviews, how your
updated submission should look like, etc., etc.  Given that, it is
rare that anything is too trivial as a microproject material, but
you would not want to choose something too involved, as it would
slow you down in learning the procedure, which is the main focus on
the microproject period.

Another thing I noticed in the original message that is worth
reacting is that you do not need to ask for permission to start
working on anything around here.  "Am I allowed to do X for my
microproject" is not the question you want to ask; rather "I see
document X says A, B, and C, but A is outdated and I think it is
better to phrase it like D.  Would it be a suitable microproject
material?" is something we can work with. Answers may depend on the
nature of A, B, C, and D and would range from "nah, A is fine and D
is not better because ...; don't do it" to "great, yes A may have
been suitable a decade ago, but no longer relevant, and D would be a
[… cut, see the email for the rest]
```

**Mahendra Dani**, 2025-03-08 ([email](https://lore.kernel.org/git/CABGrwBDLO9=FCjUW_LfJ_RZ95bRXWHFFNvdJfOuiYocGXdj3Mg@mail.gmail.com/)):

```text
On Sat, Mar 8, 2025 at 9:11 PM JAYATHEERTH K
Hi Jay!

That's amazing.

Ok. Can you provide references to the issues?

I'd suggest trying to submit a microproject listed in [1]. Further,
please go through the General Microproject Information[2] and
MyFirstContribution[3].

[[ References ]]
1. https://git.github.io/SoC-2025-Microprojects/
2. https://git.github.io/General-Microproject-Information/
3. https://git-scm.com/docs/MyFirstContribution

Thanks,
Mahendra.
```

**JAYATHEERTH K**, 2025-03-09 ([email](https://lore.kernel.org/git/CA+rGoLfTJSHQZTvNBgfcMmGjJwqak+wGHh9PRhHfqHSxB2p6-g@mail.gmail.com/)):

```text
Hey Junio and Mahendra, Thanks for your responses, they’ve been super
helpful in guiding me as a new contributor!

I've gone through the links posted by Mahendra and read the micro
projects list too.
I've also explored that we as students can have our own idea as long
as it doesn't get too involved.
These emails actually cleared up a lot about how microprojects are evaluated

This really helps set expectations as learning the workflow is my main
goal here, so I’ve picked small fixes that I think will help me get
familiar with the process.

Got it, I’ll focus on being specific about what I see and what I’d change.
Here’s what I found in "MyFirstContribution.adoc" and "config.h" my
proposed fixes:

1. Outdated Function Signature in Documentation In the "Adding a New
Command" section
(https://github.com/git/git/blob/master/Documentation/MyFirstContribution.adoc#adding-a-new-command),
the signature for cmd_psuh() is:
int cmd_psuh(int argc, const char **argv, const char *prefix);
But the current Git codebase (builtin.h) expects:
int cmd_psuh(int argc, const char **argv, const char *prefix, struct
repository *repo);
[… cut, see the email for the rest]
```

**JAYATHEERTH K**, 2025-03-09 ([email](https://lore.kernel.org/git/CA+rGoLfwetxdij9ZLZx7bcxNXfzTi7hRSSkJu+AMhVX6W02v9g@mail.gmail.com/)):

```text
A small clarification on this I made a small error where I said
git_config(...) was not defined, I actually did a grep check and found
the wrapper function(#ifdef USE_THE_REPOSITORY_VARIABLE) , here's my
updated proposed fix

To update the MyFirstContribution.adoc to use repo_config as the *repo
is getting involved with the cmd_psuh. As this would be confusing for
many people at the start.

Thank you,
Jay
```

**Karthik Nayak**, 2025-03-10 ([email](https://lore.kernel.org/git/CAOLa=ZTVOBNMLHE0Wa=vpYdcy56V+S1QdQM1Rk8XWQye32tL0g@mail.gmail.com/)):

```text
Yes, this would be nice for users who try to follow the guide.

This seems worthwhile too!

I think for new commands and also for new users, it is not worthwhile to
get into how the `USE_THE_REPOSITORY_VARIABLE` macro works.

So I think it'd be best to modify the documentation to use
'repo_config()' as you suggested here.

This is a bit hard, since this is linked to an external repository.
Generally the code referred to in this document doesn't seldom change,
so I think the easiest way to update this would be to raise a PR to
Emily's repository with the update, so the link could stay the same.
CC'd Emily in this email.

I also see some more potential fixes to the documentation, which you
could also overtake (if you wish too :))
- Remove [email hidden] [1].
- Rename 'Documentation/git-psuh.txt' -> 'Documentation/git-psuh.adoc'.

[1]: https://public-inbox.org/git/[email hidden]/

I think the changes you suggested would be great to have. Looking
forward to the patche[s].
[… cut, see the email for the rest]
```

**JAYATHEERTH K**, 2025-03-12 ([email](https://lore.kernel.org/git/CA+rGoLdwGfFD0K+DW-XOJEOx6m-BmOg82T1g_y2u5ieD5vVyWw@mail.gmail.com/)):

```text
Hey Karthik,

I've looked into the mail and have added a PR to Git [1]
I also sent an email [2] starting a new thread with the patch details.

1 - https://github.com/git/git/pull/1913
2- https://lore.kernel.org/git/[email hidden]/T/#u

Looking forward to feedback.

Thank you,
Jay
```

### 2026-02-26: Introduction - Mansi, microproject t7605

- **Author:** Mansi Maanu
- **Emails:** 2 | **Versions:** up to v1 | **In Git's history:** not found
- **Thread:** https://lore.kernel.org/git/CAO_P5U2ePS55_w2OiipW48AwMhvTJZtZnYVJqKuJdXRZhztazg@mail.gmail.com/

**Commit message of the first version:**

```text
Hi,

My name is Mansi Singh. I am a Master's student in Information Systems
at Northeastern University (Seattle) with 3+ years of software
development experience at Nokia Solutions and Grant Thornton, where I
built automation tools and AI assistants.

I am applying for GSoC 2026 and interested in the "Improve the git
repo command" project idea.

As my microproject, I replaced old-style 'test -f' path checks with
test_path_is_file helpers in t/t7605-merge-resolve.sh. All 4 tests
pass after the change.

Patch submitted via GitGitGadget: https://github.com/gitgitgadget/git/pull/2050
```

**Junio C Hamano**, 2026-02-26 ([email](https://lore.kernel.org/git/xmqqv7fjw6yx.fsf@gitster.g/)):

```text
Can you stick to a single name when you present yourself to the
community?  We've seen a patch signed off by "Mansi", sent from a
person with e-mail accout "Mansi Singh" via GitGitGadget, and now an
introduction sent by "Mansi Maanu", signed "Mansi", identifying
hearself as "Mansi Singh".

It is a bit too confising.

I presume that "Mansi Singh" is the most official name you want to
present yourself as to this community?  If so, please use that as
the author identity and on the Signed-off-by: line of your patches.

Anyway, welcome to the community.
```

### 2026-03-10: Question about microprojects for GSoC

- **Author:** MOHAMED AYMAN
- **Emails:** 2 | **Versions:** up to v1 | **In Git's history:** not found
- **Thread:** https://lore.kernel.org/git/CABWZVhraW4zD132R0iv1uhBwS=uuQZduksCCYN_+4+OcBKBodQ@mail.gmail.com/

**Commit message of the first version:**

```text
Hello,

My name is Mohamed Ayman and I am an engineering student specializing
in embedded systems. I am interested in applying to Google Summer of
Code with the Git project.

I am currently setting up my development environment and reviewing the
recommended microprojects to become familiar with the Git workflow and
contribution process.

If anyone has advice on a good starting microproject or areas where new
contributors could help, I would greatly appreciate the guidance.

Best regards,
Mohamed Ayman
```

**Junio C Hamano**, 2026-03-10 ([email](https://lore.kernel.org/git/xmqqtsunvbm2.fsf@gitster.g/)):

```text
Where did you hear about the need for GSoC applicant to finish one
microproject as a requirement for application?  That place should
have links to microprojects ideas.

https://git.github.io/General-Microproject-Information/ is one of
the canonical starting point.

No microprojects done by new contributors "could help" us, as a
microproject by definition is a trivial "Hello world" project that
is to help new contributors dip their toes in the water, getting
introduced to the development process.  Look at the list archive
https://lore.kernel.org/git and see what other aspiring GSoC
applicants are already working on.

Have fun.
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

### 2026-10-13: describe: pluralize tag/commit count messages

- **Author:** Antoni Borowski
- **Emails:** 4 | **Versions:** up to v1 | **In Git's history:** not found
- **Thread:** https://lore.kernel.org/git/20261013204351.428800-1-antekborowski11@gmail.com/

**Commit message of the first version:**

```text
These two verbose messages hardcoded the English plural form
("tags"/"commits") inside _(), which is wrong both grammatically
(e.g. "found 1 tags") and for i18n, since other languages have
different plural rules than English.

Switch both to Q_() so gettext picks the correct singular/plural
form based on the count.

Signed-off-by: Antoni Borowski <[email hidden]>
```

**Jeff King**, 2026-10-14 ([email](https://lore.kernel.org/git/20261014092923.GA1344504@coredump.intra.peff.net/)):

```text
OK. The patch looks obviously correct, though I do find it a little
funny that we bother to translate these debug messages in the first
place.

I wonder if there is even really value in keeping "--debug" here at all.
But that is a somewhat bigger change.

The patch here seems OK to me in the meantime (and totally fine for a
microproject).

-Peff
```

**Junio C Hamano**, 2026-10-14 ([email](https://lore.kernel.org/git/xmqq4ieotc9x.fsf@gitster.g/)):

```text
Yeah, but a microproject that convincingly argues that output from
the "--debug" option should not even be translated and undoes _()
would make a much better case to see how a new person works well ;-).
```

### 2026-10-16: describe: do not translate --debug output

- **Author:** Antoni Borowski
- **Emails:** 2 | **Versions:** up to v2 | **In Git's history:** not found
- **Thread:** https://lore.kernel.org/git/xmqqpkx9fq8o.fsf@gitster.g/

**Commit message of the first version:**

```text
The --debug flag is aimed at developers debugging describe's search
strategy, not at end users. Translating this output makes it harder
to grep for known strings, compare logs across locales, or paste
output into upstream bug reports written in English — all things
developers routinely need to do.

transport-helper.c already follows this convention: its "Debug: ..."
messages are plain C strings with no gettext wrapper.

Drop the _() wrapper from describe_commit()'s and describe()'s
debug-only fprintf() calls accordingly, and prefix them with
"Debug: " to match transport-helper.c's style.

Signed-off-by: Antoni Borowski <[email hidden]>
```

**Junio C Hamano**, 2026-10-16 ([email](https://lore.kernel.org/git/xmqqpkx9fq8o.fsf@gitster.g/)):

```text
Nicely described.  One nit in the proposed log message is that you
are not removing any Q_() at all ;-).
```

### 2026-10-29: Microproject idea: modernize a file-existence check in t/t0081-find-pack.sh

- **Author:** Immaculate Mecha
- **Emails:** 5 | **Versions:** up to v1 | **In Git's history:** not found
- **Thread:** https://lore.kernel.org/git/CAFpMFfA17dnuLSRt97BrM0u3cHAifJybr_Zc2ahr_zq2nspgsw@mail.gmail.com/

**Commit message of the first version:**

```text
Hi,

I'm preparing a microproject contribution for Outreachy and have been
exploring a small test cleanup in Git.

In t/t0081-find-pack.sh, line 35 currently uses:

test -f "$head_commit_pack" &&

I'm considering replacing it with Git's test helper:

test_path_is_file "$head_commit_pack" &&

I checked the file's history using git blame and confirmed that this
is the only test -f, test -e, or test -d check in that script.
```

**Okhuomon Ajayi**, 2026-10-29 ([email](https://lore.kernel.org/git/CAFpMFfA17dnuLSRt97BrM0u3cHAifJybr_Zc2ahr_zq2nspgsw@mail.gmail.com/)):

```text
On Thu, Oct 29, 2026 at 9:10 AM Immaculate Mecha

Hi Immaculate,

Welcome! I think Shashank S already changed this exact line in t0081

https://lore.kernel.org/git/[email hidden]/

Before choosing a microproject, it helps to search the list archive
at https://lore.kernel.org/git/ for the file name, and to check the
"What's cooking" reports, to make sure nobody is already working on
it.

Good luck!
Okhuomon
```

**Junio C Hamano**, 2026-10-29 ([email](https://lore.kernel.org/git/xmqq7bj02wak.fsf@gitster.g/)):

```text
Great advice.  Reading others' patches and reviews they have
received will prepare a newcomer to avoid making the same mistakes
as they already have made.  Reading Documentation/SubmittingPatches
would also help, but that goes without saying ;-)
```

**Immaculate Mecha**, 2026-10-29 ([email](https://lore.kernel.org/git/CAKUOgLy_jS-x5jZcQZmjHzLV=TnPi56iQ9v00hUXmX9Kudorjg@mail.gmail.com/)):

```text
Hi,

Thank you for the welcome and for pointing me to the existing work.
I'll review the mailing-list archive and the What's cooking reports
more carefully before choosing another microproject.

Best,
Immaculate

On Thu, Oct 29, 2026 at 12:03 PM Okhuomon Ajayi
```

**Immaculate Mecha**, 2026-11-02 ([email](https://lore.kernel.org/git/CAKUOgLy8iSh8RtSNoTp6KtLhe0SkU04DcTstERdbnN7xSDb9bQ@mail.gmail.com/)):

```text
Hello, i sent this project request "[Outreachy] GIT_DIR inherited by
shell aliases in linked worktrees" , and i haven't gotten feedback yet
on whether i should proceed or not. I will appreciate your feedback.
```

### 2026-11-06: describe: do not translate --debug output

- **Author:** Junio C Hamano
- **Emails:** 2 | **Versions:** up to v2 | **In Git's history:** not found
- **Thread:** https://lore.kernel.org/git/xmqq7bipbcqq.fsf@gitster.g/

**Junio C Hamano**, 2026-11-06 ([email](https://lore.kernel.org/git/xmqq7bipbcqq.fsf@gitster.g/)):

```text
OK, looking good.

Let's mark the topic as ready for 'next'.

Shame we do not have debugf() macro ;-)
```

**Junio C Hamano**, 2026-11-06 ([email](https://lore.kernel.org/git/xmqqjymp9r4s.fsf@gitster.g/)):

```text
This one has _(translation) still lurking here.  prio_names[] should
not be translated.

prio_names[] is defined as file-scope static.

    static const char *prio_names[] = {
            N_("head"), N_("lightweight"), N_("annotated"),
    };

In describe_commit(), the length of _(prio_names[]) is measured only
for debugging purposes (which is outside the pre-context of the
above hunk), and they are shown with the fprintf() we see above.

The values in prio_names[] should lose N_() around them, and all _()
around prio_names[] should bbe removed to make this conversion
complete.  Perhaps prio_names[] should be moved to that if (debug)
block, which is the only user of that array.  It may even make sense
to rename prio_names[] to make it clear that it is only used for
debugging output and nothing else.

So, earlier I said this looks ready for 'next', but no, it still
needs a bit more work.
```

