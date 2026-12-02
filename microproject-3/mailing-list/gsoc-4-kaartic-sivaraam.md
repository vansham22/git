# gsoc-4 Kaartic Sivaraam

**Search on lore.kernel.org/git:** `(s:GSoC OR s:"Summer of Code") f:kaartic d:2025-01-01..`

**What it is for:** GSoC conversations Kaartic Sivaraam (org admin) took part in: launch, results, call for mentors.

| | |
|---|---|
| Emails | 107 |
| Replies | 95 |
| New messages | 12 |
| Conversations | 13 |
| First email | 2025-01-19 |
| Last email | 2026-11-28 |

"In Git?" means a patch with the same title is in Git's `master` history (checked on 3 December 2026 against history from January 2024). "no" can also mean the patch was accepted under a different title.

If the first email of a conversation is not in this download (only a later reply matched the search), the Author column shows whoever wrote the earliest email that is in the download.


## All conversations

| # | First | Last | Emails | Versions | In Git? | Tests | Subject | Author | Reviewers |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2025-01-19 | 2025-03-21 | 52 | v1 | no |  | [Git in GSoC 2025](https://lore.kernel.org/git/8c8e8797-8de9-4684-94a0-f6c17a592dc5@gmail.com/) | Kaartic Sivaraam | Christian Couder; Ghanshyam Thakkar; Junio C… |
| 2 | 2025-03-31 | 2025-04-07 | 12 | v1 | no |  | [Machine-Readable Repository Information Query Tool](https://lore.kernel.org/git/CA+rGoLfxZHdns=7FwQuYS=JANrR9zDP-dOpV2AxM1hC1Lc9wiw@mail.gmail.com/) | JAYATHEERTH K | Kaartic Sivaraam; Karthik Nayak; Patrick Ste… |
| 3 | 2025-04-05 | 2025-04-07 | 3 | v2 | no |  | [Project Proposal: Refactoring in order to reduce Git's global state](https://lore.kernel.org/git/20250405104124.25272-1-anthonywang03@icloud.com/) | Anthony Wang | Kaartic Sivaraam |
| 4 | 2025-05-11 | 2025-05-11 | 1 | v1 | no |  | [Welcoming our 2025 contributors and thanking our applicants](https://lore.kernel.org/git/A2C60325-F96A-49FC-8910-035BFC209EB5@gmail.com/) | Kaartic Sivaraam |  |
| 5 | 2026-01-16 | 2026-02-23 | 19 | v1 | no |  | [Git project and GSoC 2026](https://lore.kernel.org/git/CAP8UFD11txMWSfMTvDtcBJuuZA5mKffo6XUyR9LWk2d_N0RRtA@mail.gmail.com/) | Christian Couder | Chandra Pratap; Kaartic Sivaraam; Karthik Na… |
| 6 | 2026-02-25 | 2026-02-27 | 5 | v1 | no |  | [builtin/repo: add path.in-worktree field](https://lore.kernel.org/git/05C28DD8-251A-4990-BBB2-26C144CAD982@gmail.com/) | SoutrikDas | Lucas Seiki Oshiro |
| 7 | 2026-02-26 | 2026-03-02 | 3 | v1 | no |  | [builtin/repo: add path.in-worktree field](https://lore.kernel.org/git/xmqqtsv3uoc4.fsf@gitster.g/) | Junio C Hamano | Kaartic Sivaraam; Lucas Seiki Oshiro |
| 8 | 2026-03-01 | 2026-03-04 | 4 | v1 | no |  | [Editing GSoC Project Ideas](https://lore.kernel.org/git/c67066fb-f857-4738-a3a2-53108c57456a@gmail.com/) | Phillip Wood | Christian Couder; Kaartic Sivaraam |
| 9 | 2026-03-05 | 2026-03-11 | 2 | v1 | no |  | [Discussion: git repo structure enhancements](https://lore.kernel.org/git/CAO_P5U2f4MD-URre+4ocC=YQ570hr03pZHDk1jvuSOKx4aLOCA@mail.gmail.com/) | Mansi Singh | Kaartic Sivaraam |
| 10 | 2026-04-10 | 2026-04-10 | 2 | v1 | no |  | [Call for Mentors - Help Us Welcome More Contributors to Git](https://lore.kernel.org/git/7207a7f0-3806-4ff3-a3d2-2cdcc23f913a@gmail.com/) | Kaartic Sivaraam | Christian Couder |
| 11 | 2026-05-03 | 2026-05-03 | 1 | v1 | no |  | [Welcoming our 2026 contributors and thanking our applicants](https://lore.kernel.org/git/CA+ARAto8ZLSu3oFS1QaOqc++Dm+Wb35EqeBo6JUJ5jVG4MZNbg@mail.gmail.com/) | Kaartic Sivaraam |  |
| 12 | 2026-11-09 | 2026-11-28 | 2 | v1 | no |  | [pack-objects: plural-aware thread message](https://lore.kernel.org/git/CAOVdN544jyuLG7XNE8jTBeA90iSBS_NanW-Cfn3XgOqTFgQJEg@mail.gmail.com/) | Manoj | Kaartic Sivaraam |
| 13 | 2026-11-28 | 2026-11-28 | 1 | v1 | no |  | [Introduction and microproject: fetch --filter error message](https://lore.kernel.org/git/a079bc60-c064-40f3-a5f3-2723c9b572ef@gmail.com/) | Kaartic Sivaraam |  |

## Reviewer comments, conversation by conversation

Only the new text of each reply is shown (quoted lines starting with `>` are removed).
Patches show only their commit message. Follow the link to read the full email.

### 2025-01-19: Git in GSoC 2025

- **Author:** Kaartic Sivaraam
- **Emails:** 52 | **Versions:** up to v1 | **In Git's history:** not found
- **Thread:** https://lore.kernel.org/git/8c8e8797-8de9-4684-94a0-f6c17a592dc5@gmail.com/

**Commit message of the first version:**

```text
Hello everyone,

It is that time of year. GSoC Org Applications for 2025 are open now[1].
They are due before Tuesday, February 11 at 1800 UTC. It's good to see
that few contributors have already started working on microprojects this
year :-)

I could help as an Org Admin like previous years. I prefer not to
volunteer as a mentor this time owing to other commitments, though.

There are no noticeable changes to the program this year.

The GSoC contributor application period is March 24 - April 8, so
(co-)mentors and org admins are already welcome to volunteer. As usual,
we also need project ideas to refresh our idea page from last year
```

**Karthik Nayak**, 2025-01-20 ([email](https://lore.kernel.org/git/CAOLa=ZR4PAche0J+Lju3GRcKBDQYEkte9Zn6M10R5p+jXq53cg@mail.gmail.com/)):

```text
Thanks for volunteering again :)

I'd be up for mentoring again this year. I see Patrick has posted some
projects already, I'll reply inline if I come up with something!
```

**Patrick Steinhardt**, 2025-01-20 ([email](https://lore.kernel.org/git/Z432QXJb_TfzNBa2@pks.im/)):

```text
Thanks for your work, as usual!

I'd be happy to mentor this year again. A couple of ideas:

  - Consolidate ref-related functionality into git-refs(1). This would
    mean that we add new subcommands "list", "get", "exists", "write"
    and "optimize" to it so that we have a central place to manage refs
    overall. This would replace git-update-ref(1), git-for-each-ref(1)
    git-show-ref(1) as well as git-pack-ref(1), which would of course
    stay around for the foreseeable future.

  - Refactor "environment.c" such that more of its global state is
    instead stored locally, e.g. as part of `struct repository` or
    `struct repository_settings`.

  - Create a new command to query repository-level information,
    potentially making it machine-readable via for example JSON. This
    would move such information out of git-rev-parse(1), which is a
    somewhat weird home for it. It's something I have been thinking
    about quite a bit, but it wasn't ever discussed to the best of my
    knowledge. So maybe not a good fit.

I'll keep on thinking about potential topics.

Patrick
```

**Christian Couder**, 2025-01-20 ([email](https://lore.kernel.org/git/CAP8UFD3PkyaQBLYPryePk=e54VtsQwjbyvvTsKEBFJnns_jZyg@mail.gmail.com/)):

```text
Hi,

On Sun, Jan 19, 2025 at 11:13 AM Kaartic Sivaraam

Thanks for volunteering as an Org Admin and for this message!

I am happy to mentor and to be Org Admin this year again.

It might be nice if we could refresh our microproject idea list too.
Maybe we could add ideas related to removing the_repository or
compiling with -Wsign-compare?

Yeah, there might also be a GSoC Meetup in Madrid, Spain on Wednesday,
January 29th. People interested should let us know so we can send them
a link to an interest form they would have to complete.

Best,
Christian.
```

**Patrick Steinhardt**, 2025-01-20 ([email](https://lore.kernel.org/git/Z44u7od-mDiKcKVZ@pks.im/)):

```text
Yes, agreed, both of these projects make sense to me.

I was wondering whether it might make sense to also move the list of
microprojects into the Git project itself, e.g. as something like
"Documentation/Projects.txt". This would make it easier for us to update
the list of long-running projects whenever a new project is added and
makes it easier for people to discover it.

It would also help to document consensus in the Git project. The file
would likely not always be 100% accurate, but it'd probably be more so
compared to tracking it out of our tree.

Patrick
```

**shejialuo**, 2025-01-20 ([email](https://lore.kernel.org/git/Z45PL3YEfX1NfM6O@ArchLinux/)):

```text
Thanks for volunteering again just like previous year.

I'd like to mentor for GSoC this year. However, I think I could only
co-mentor with others due to the following two reasons:

1. I am still learning the internal things of Git.
2. I could mentor the student during my off-work hours.

Thanks,
Jialuo
```

**shejialuo**, 2025-01-20 ([email](https://lore.kernel.org/git/Z45R3YvA-ITWI9RS@ArchLinux/)):

```text
I think this is a good project which is not too difficult for a student
to finish. By refactoring "environment.c", we could slowly drop the
global variable "the_repository". I'd like to co-mentor with this idea
if possible.

Thanks,
Jialuo
```

**Junio C Hamano**, 2025-01-21 ([email](https://lore.kernel.org/git/xmqqr04vzyz9.fsf@gitster.g/)):

```text
I am OK with the general idea, with one condition.  Each item in the
list should have clear expiration date that makes it automatically
eligible to be dropped from there.  Another uncurated list of random
things is not what I want to add to and carry in my tree (the other
uncurated list of random things being the set of topic branches that
go stale without hitting 'next').

Thanks.
```

**Oswald Buddenhagen**, 2025-01-21 ([email](https://lore.kernel.org/git/Z4-JQp9uOP8ALT7R@ugly/)):

```text
only optionally, please. the current positional output (each line
corresponds to the respective query command) is much easier to deal with
in shell scripts.

that depends on what level of engagement counts as "discussed".
https://lore.kernel.org/git/ZZbFGTkM8aR7MXQu@tanuki/
```

**Patrick Steinhardt**, 2025-01-27 ([email](https://lore.kernel.org/git/Z5c-jFA9OAT9x5s7@pks.im/)):

```text
Great, thanks a lot!

The biggest omission right now is the reftable backend, but that one I
plan to work on myself in this release cycle.

I'll leave it to Jialuo to decide whether there's anything else in this
context that would make for a good GSoC project, as he's been the
primary driving force here.

I'd rather remove that project. It would be nice to have it, but it
feels too risky for a GSoC project, and we have better ones.

I'd be fine mentoring this project.

Patrick
```

**shejialuo**, 2025-01-27 ([email](https://lore.kernel.org/git/Z5d_XbPfQQBnwgQf@ArchLinux/)):

```text
I am happy to see this. If you plan to work on this in this release
cycle. I won't touch this. I'll review to learn more knowledge about
reftable backend.

One thing I could think about is to clean up "git-fsck(1)" to make the
boundary between the ref checks and object checks clear which means we
need to remove unnecessary checks and reorder the program sequence.
However, I think this is a little risky for a GSoC project. So, I'd like
to implement this later on my own.

Thanks,
Jialuo
```

**Kaartic Sivaraam**, 2025-01-28 ([email](https://lore.kernel.org/git/c39c5424-71d0-4b6d-90b1-a6a70f2ee61b@gmail.com/)):

```text
(Apologies for the delayed re-send. I just noticed that this one
  got dropped by the mailing list. I'll respond to existing replies
  in that thread)

Hi Patrick, Christian, Karthik and Jialuo,

Thank you very much for your interest in volunteering as a mentor!

 > I'd be happy to mentor this year again. A couple of ideas:

Thank you for suggesting these ideas, Patrick! I've incorporated them
into a draft ideas page for now. You can see them here:

https://git.github.io/SoC-2025-Ideas/

Kindly suggest any corrections to the description, project size /
difficulty as necessary. I've mentioned potential mentors based on what
I'm aware of so far.

Patrick, Christian and Karthik, kindly mention the ideas that you're
interested to mentor.

While I have not included them as of yet, I wonder if the following
ideas which we had last year[1] could still be retained this year:

[… cut, see the email for the rest]
```

**Kaartic Sivaraam**, 2025-01-28 ([email](https://lore.kernel.org/git/ca0fcde5-72f7-4245-9536-c3b41bbde8a4@gmail.com/)):

```text
Hi Patrick and Jialuo,

Got it.

Ok. I'll leave it dropped.

Sure. I'll include this one. I've retained Karthik as a co-mentor.
Karthik, let me know in case of any concerns.

 > One thing I could think about is to clean up "git-fsck(1)" to make the
 > boundary between the ref checks and object checks clear which means we
 > need to remove unnecessary checks and reorder the program sequence.
 > However, I think this is a little risky for a GSoC project. So, I'd like
 > to implement this later on my own.

Done. Thank you for your thoughts!
```

**Patrick Steinhardt**, 2025-01-30 ([email](https://lore.kernel.org/git/Z5srHBSPKQlsuH53@pks.im/)):

```text
That'd be fine with me. Ideas don't necessarily have to get removed
immediately, but may get "refreshed" in case they are still accurate.
So personally I'd frame it less like an expiration date and more like
the following:

    Every topic added to the list will need to be checked regularly for
    whether it is still accurate so that we can avoid an ever-growing
    list of stale topics. As such, every topic needs to be accompanied
    by a "best-before" date that indicates when the next check for this
    topic is due.

    It is the responsibility of the owner of the topic to determine
    whether it is still accurate. This check should happen close to the
    noted best-before date and come in the form of a patch that either
    bumps the date in case it _is_ accurate, or alternatively removes
    the topic from the list in case it is _not_ accurate anymore.

    In case the topic owner does not send such a patch, contributors
    other than the owner are encouraged to send a patch that removes the
    topic, putting the owner into Cc.

Well... maybe it _is_ an expiration date. I dunno, I don't mind which
exact term we use for it.

In any case, my proposal would be to add this paragraph or a variant
[… cut, see the email for the rest]
```

**Christian Couder**, 2025-01-30 ([email](https://lore.kernel.org/git/CAP8UFD0s1nOr5EDx0MW=u7grpmywRTpGzx0v_d4PSjmgJ0ZBbQ@mail.gmail.com/)):

```text
Thanks for this. I will use something similar.

I don't mind much either.

Sure.

We could put those two in a section for projects that are a bit larger
than microprojects though. It might help those who have already worked
on a microproject and want to do something a bit more involved.

It happens more and more often that people who want to apply to the
GSoC or Outreachy start getting involved early, which is nice. They
often have time, after their microproject and before working on their
application, to work on something a bit more involved. So it would be
nice if they could easily find something else to work on like those
two ideas and others similar to them.

I agree.

Yeah, I need to prepare a draft for the next Git Rev News edition
first, but I will work on this really soon after.

Thanks.
```

**Kaartic Sivaraam**, 2025-01-30 ([email](https://lore.kernel.org/git/398978b6-6033-428c-993d-feba69334f8a@gmail.com/)):

```text
Hi Christian,

Thank you for your suggestion! I've incorporated the `-Wsign-compare`
idea in the new microprojects page that I've created here:

https://github.com/git/git.github.io/blob/2025-microprojects/SoC-2025-Microprojects.md#ideas-for-microprojects

Kindly check it and let me know your thoughts. Would it be possible for
you to add the 'the_repository' idea to the same? I could do that if you
could elaborate a bit on what we expect out of the microproject.
```

**Kaartic Sivaraam**, 2025-01-30 ([email](https://lore.kernel.org/git/b784f612-4b6b-414a-9742-86611c50c55f@gmail.com/)):

```text
Hi Patrick and Junio,

Understood. We could certainly curate it from time to time. I wonder how
we could set the timeline for a microproject idea, though. Would it make
sense to fix a rough timeline such as 1 year or so and remove any idea
whose age is more than the same?

Also, the current list of ideas could roughly be seen here:

https://github.com/git/git.github.io/blob/2025-microprojects/SoC-2025-Microprojects.md#ideas-for-microprojects

The topics are:

   - Fix Sign Comparison Warnings in Git's Codebase

   - Modernize Test Path Checking in Git's Test Suite

   - Add more builtin patterns for userdiff

   - Replace a run_command*() call by direct calls to C functions

   - Avoid suppressing git's exit code in test scripts

   - Use unsigned integral type for collection of bits.

[… cut, see the email for the rest]
```

**Junio C Hamano**, 2025-01-30 ([email](https://lore.kernel.org/git/xmqqjzaccdpn.fsf@gitster.g/)):

```text
I do not mind either word, either, but I have two small issues to
raise:

 - Is each topic "owned" by some specific person?  Would an owner
   retires from the project, would the leftover bits go away with
   the owner?

 - "relevant" may be a more appropriate adjective than "accurate".
   An item in the list may still accurately expresses somebody's
   wish, but because a better alternative has been implemented in
   the meantime, the feature-wish may no longer relevant.

This one I am not sure if it is even something we want more of; a
careless "-Wsign-compare" squelching often makes the resulting code
worse.

If you add a list of missing types of documents and curate that
list, then it can evolve over time.  Cobol may be on that list
forever, while other minor languages may come and go.

This one, too.
```

**Patrick Steinhardt**, 2025-01-30 ([email](https://lore.kernel.org/git/Z5ta1wJ1NQ1EdLJD@pks.im/)):

```text
The issue I have with these is less about the project size, but more
about them not being clearly defined. There is no easy way to identify
sites that can be adapted, and neither is there a common understanding
in the project that this is even something we want to do. So personally
I'd leave them out of a first iteration so that we only have a set of
"trivial" projects that are commonly accepted, which allows us to focus
on the form of the new document instead of bikeshedding the proposed
projects.

Which doesn't mean that we shouldn't discuss adding these projects at
all. But I'd rather think that should be left for another iteration so
that we can discuss their scope and merit more in depth.

Patrick
```

**Junio C Hamano**, 2025-01-30 ([email](https://lore.kernel.org/git/xmqqr04kaufo.fsf@gitster.g/)):

```text
I obviously meant "When an owner retires", but more importantly, I
should have offered an alternative here, instead of just raising it
as an issue.

How about making the rule a lot simpler?

    The expiration date kicks in _mechanically_, i.e. stale entries
    are unconditionally dropped at the date, based solely on the
    comparison between the timestamp and the wall clock.

People are free to advocate for its continued existence, and when
such an effort achieves a concensus among then-active members of the
community by the stated expiration date, a patch to update the
entry's expiration date may be accepted, thereby prolonging its
shelf life.  Unless such a thing happens before the expiration date
comes, we will mechanically drop the entry.

Of course people _can_ resurrect an expired entry later as a new
one when it seems appropriate.

That makes the decision to expire things from the list easy to make.

This is a tangent, perhaps we should adopt the same "drop
mechanically purely based on timestamp, but allow resuscitation"
rule for topic branches that take forever to hit 'next'.  It would
[… cut, see the email for the rest]
```

**Patrick Steinhardt**, 2025-01-31 ([email](https://lore.kernel.org/git/Z5xWLVFZhjUwcN16@pks.im/)):

```text
Good point. "Owner" to me rather indicates who is the primary contact
for a specific topic. It doesn't mean that nobody else is allowed to
contribute to it, and neither does it say that the person has any kind
of authority over it. So if that person doesn't care about the topic
anymore due to whatever reason it's also fair to change the primary
contact to somebody else.

Agreed.

That's a fair remark indeed. We could add it, but add a warning that
these refactorings are non-trivial?

Patrick
```

**Patrick Steinhardt**, 2025-01-31 ([email](https://lore.kernel.org/git/Z5xW57fsOCNcGViY@pks.im/)):

```text
Works for me. Ideally, as any other topic, the retirement should be sent
to the mailing list as a normal patch series so that people may chime in
on the retirement and state reasons why they don't think that is a good
idea.

Patrick
```

**Junio C Hamano**, 2025-01-31 ([email](https://lore.kernel.org/git/xmqqtt9f9d8a.fsf@gitster.g/)):

```text
That is the complete opposite of the ideal from my point of view.
The whole point of making the list items expire by default is that
the onus is on those who want to have them on list to justify why
these items must remain on the list.  A patch to remove an item that
hasn't had anybody advocating for its retention shouldn't have to be
chimed in to be supported.  There shouldn't even have to be a patch;
that is what I mean by "stale entries expire mechanically by default".

Thanks.
```

**Kaartic Sivaraam**, 2025-02-02 ([email](https://lore.kernel.org/git/cd90cf17-6113-4634-a774-6df707b73e95@gmail.com/)):

```text
Hello Christian, Karthik, Jialuo, Patrick and all,

Gentle reminder that the ideas list needs completion. Specifically, the
following ideas only list Patrick as a potential mentor:

   - Refactoring in order to reduce Git’s global state

   - Machine-Readable Repository Information Query Tool

The following idea mentions Karthik and Patrick as potential
mentors.

   - Implement support for reftables in “dumb” HTTP transport

The following idea mentions Jialuo and Patrick as potential
mentors.

   - Consolidate ref-related functionality into git-refs

It would helpful if you all could chime in to let me know if the
existing allocation is fine and to what other projects you need
to be mentioned as potential mentors.
```

**Karthik Nayak**, 2025-02-03 ([email](https://lore.kernel.org/git/CAOLa=ZT7gOH-eu9gKDRyYJvzSDQ8pmMYqBxXFRdxbNN4iKZWvw@mail.gmail.com/)):

```text
Sorry for the delay here, was OOO for a bit. Thanks for following up :)

I've worked a bit on this and would be happy to mentor or co-mentor
here.

Here too, I'm happy to co-mentor or mentor here.

So I could co-mentor one of these with Patrick, as I can cover when he's
OOO.

I don't have a bunch of knowledge here, so I could co-mentor but not
mentor by myself.

Overall, I should be able to cover a maximum of 2 projects (with at
least one as a co-mentor).

Thanks for putting this together.

Karthik
```

**Junio C Hamano**, 2025-02-03 ([email](https://lore.kernel.org/git/xmqqtt9byxia.fsf@gitster.g/)):

```text
I am starting to have a second thought on this.

Stepping back a bit, if we were to do this, it is very likely that
I'll let the patches (to add or update entries) sit on the mailing
list until the discussion beats the horse to death and then apply
the final version _directly_ on 'master', as such a document is
really not worth spending our usual "cook in 'next' for a week to
shake out problems" mode of operation that eats quite a lot of
braincycles out of the maintainer and to a smaller degree, other
authors that make overlapping contributions.  And this thing, being
a single document, is *DESIGNED* to force all authors to make
overlapping contributions (and an "easy to enter" contributions at
that) that will cause conflicts.

But if we are to have a single document that records a list
discussion consensus *after* the consensus is reached, it does not
really have to be _me_ the maintainer to do the record-keeper.  And
pushing as much busywork as possible out of my plate would be a good
thing to ensure that the project scales.  Even today, we have a lot
more folks who generate patches than those who can process patches
by vetting, polishing, finding problems in, making sure they play
well with other topics, etc.

I wonder if this is better managed as either a separate tree (like
the 'todo' branch that houses "What's cooking" reports among other
[… cut, see the email for the rest]
```

**Patrick Steinhardt**, 2025-02-03 ([email](https://lore.kernel.org/git/Z6CCNrNgatFMbMee@pks.im/)):

```text
Thanks for the reminder!

I'll definitely need a co-mentor as I'll be out of office for two weeks
in May. Otherwise we'll have to drop these two projects if nobody else
wants to mentor them with me.

Overall it would also be nice if I wasn't mentoring in all projects :)
I'm fine with being mentor in one project and co-mentor in another, but
don't think that I'll have the capacity to do more than that.

Patrick
```

**Patrick Steinhardt**, 2025-02-03 ([email](https://lore.kernel.org/git/Z6CDFwtSRNz0OaM_@pks.im/)):

```text
I completely agree, we were simply talking past one another :) Retiring
an item from the list doesn't need any additional reason other than the
expiry date. But people can try to advocate for _keeping_ the item and
extend the expiry date in case they have a good reason.

Patrick
```

**shejialuo**, 2025-02-04 ([email](https://lore.kernel.org/git/Z6F7ntBsp1CSflkL@ArchLinux/)):

```text
Thanks for the reminder.

Although I never code for this, I have reviewed a lot of patches others
work on. So, I think I could co-mentor this.

I am OK wth this.

In conclusion, I could cover two projects as a co-mentor.

Thanks,
Jialuo
```

**Kaartic Sivaraam**, 2025-02-05 ([email](https://lore.kernel.org/git/d5cba1a9-fe51-4f3f-970b-3ef8a7a2e459@gmail.com/)):

```text
Hi Patrick, Karthik, Jialuo and all,

Thank you for your responses! The updated assignment is as
follows:

- Consolidate ref-related functionality into git-refs

   Possible mentors:
   * Patrick Steinhardt
   * Jialuo She

- Refactoring in order to reduce Git's global state

   Possible mentors:
   * Patrick Steinhardt
   * Karthik Nayak
   * Jialuo She

- Machine-Readable Repository Information Query Tool

   Possible mentors:
   * Patrick Steinhardt
   * Karthik Nayak

- Implement support for reftables in "dumb" HTTP transport
[… cut, see the email for the rest]
```

**Kaartic Sivaraam**, 2025-02-05 ([email](https://lore.kernel.org/git/cde4132d-fd6f-4f83-adb4-7ea124b6f09f@gmail.com/)):

```text
Just to cross-check this, isn't the current home for this file,
http://git.github.io, already a separate wiki of sorts? The site's
description literally says something along the same lines:

 > These pages are intended to be edited collaboratively (i.e., it is an
 > alternative to us having a wiki, but one that is edited entirely via
 > Git pushes. The repository could be found on GitHub.

So, do you think if it would be fine to leave it where it currently is?

[[ References ]]

[1]: https://git.github.io/
```

**Christian Couder**, 2025-02-05 ([email](https://lore.kernel.org/git/CAP8UFD0GEmsJDFzVAV1bgBNeD6K3auH4paWEKE6=f0=_E6gifA@mail.gmail.com/)):

```text
Hi Kaartic and all,

On Tue, Feb 4, 2025 at 7:33 PM Kaartic Sivaraam

I have just added myself as a possible mentor. If possible I'd like to
just co-mentor this project and someone else to be the main mentor for
this project.

I have just added myself as a possible mentor. If possible I'd like to
be the main mentor for this project.

Yeah, I hope it will be possible to distribute projects among mentors well.

Thanks for working on this!
```

**Christian Couder**, 2025-02-07 ([email](https://lore.kernel.org/git/CAP8UFD3YPSFT8izveGmNZ0a3YsNiqQt5tm11tHW4Ld0rJj+FwA@mail.gmail.com/)):

```text
Hi Kaartic,

On Fri, Feb 7, 2025 at 8:32 AM Kaartic Sivaraam

Fine for me. Thanks!

Yeah, but we have time to decide on this. It seems to me that we can
still come up with new project ideas and possibly new mentors or
co-mentors until it's time for applicants to send their.application.

Thanks!

Thanks again!
```

**Patrick Steinhardt**, 2025-02-07 ([email](https://lore.kernel.org/git/Z6Xmrfut7jdsVAfg@pks.im/)):

```text
This all looks fine to me.

One thought: From my point of view I'd strongly favor extending
git-refs(1) over reftable support in the dumb HTTP transport. So if I
had two applications, one for each topic, I'd lean towards applications
for the former topic. That might easily cause unfairness in case
students aren't aware of that.

So unless somebody else wants to be main-mentor in that project, I think
we should either drop the HTTP transport tropic, or communicate our
priorities clearly.

Great! Thanks again for handling all of this.

Patrick
```

**Kaartic Sivaraam**, 2025-02-07 ([email](https://lore.kernel.org/git/a2a76725-5778-4b7d-a266-c3a1431316ce@gmail.com/)):

```text
Hi Christian, Karthik, Patrick, Jialuo and all,

 > ...

Thank you for adding yourself as a potential mentor!

With this, it seems to me like we could at the max. accept 3 students

Indeed. From all of your inputs I was able to come to the following
allocation of mentor / co-mentor.

-- 8< --

Consolidate ref-related functionality into git-refs

- Mentor: Patrick
- Co-mentor: Jialuo / Christian

Refactoring in order to reduce Git’s global state

- Mentor: Christian
- Co-mentor: Karthik / Jialuo

Machine-Readable Repository Information Query Tool

[… cut, see the email for the rest]
```

**shejialuo**, 2025-02-08 ([email](https://lore.kernel.org/git/Z6d5hCrTwChJ0PVu@ArchLinux/)):

```text
I am OK with this.

Thanks for working on this.

Jialuo
```

**Karthik Nayak**, 2025-02-10 ([email](https://lore.kernel.org/git/CAOLa=ZQZmq2YYe4iV0UMa+CaKkQh9v+h5oDuxHd0R1AfceLTrA@mail.gmail.com/)):

```text
This looks great to me, thanks for putting it together. Once the
applications start coming in, we can finalize on which combination works
out for us.

Again, thanks for all the work here!
```

**Kaartic Sivaraam**, 2025-02-11 ([email](https://lore.kernel.org/git/fa9ad3c6-3b3c-4f3c-89c6-101ed1b51eb6@gmail.com/)):

```text
Hi Patrick, Christian and all,

That makes sense. I've added a note to convey this clearly. Kindly check
if the change in the following PR looks fine.

   https://github.com/git/git.github.io/pull/750/files

 > Yeah, but we have time to decide on this. It seems to me that we can
 > still come up with new project ideas and possibly new mentors or
 > co-mentors until it's time for applicants to send their.application.

Indeed. More volunteer mentors and ideas are always welcome :-)
```

**Junio C Hamano**, 2025-02-16 ([email](https://lore.kernel.org/git/xmqqikp9zspe.fsf@gitster.g/)):

```text
It is great to see that old timers who have been dormant for a
while, as well as newcomers who have been around for less than a
year, to be running and volunteering these mentoring programs.

Please keep the community thriving with more of both old and new
blood.

Thanks.
```

**Ghanshyam Thakkar**, 2025-02-16 ([email](https://lore.kernel.org/git/D7TVXVKVWRS8.S2BJN32QHZ0O@gmail.com/)):

```text
Hi,

I can co-mentor this summer. The 'Machine-Readable Repository Information
Query Tool' project seems interesting to me, although I'm up for co-mentoring
in other projects as well. Let me know if you need any help with
anything else.

Thanks.
```

**Kaartic Sivaraam**, 2025-02-16 ([email](https://lore.kernel.org/git/59004310-f270-468d-a248-c83c97de4a1f@gmail.com/)):

```text
Hi Ghanshyam,

That's great to hear! Thank you for volunteering. I've added you as
a potential co-mentor for the project that you've mentioned. We
could discuss about the allocation to other projects based on the
applications that we receive. Feel free to let me know if there are
specific projects you wish to co-mentor in.

Also, feel free to share if you have any other ideas that we could have
for this GSoC.
```

**Ghanshyam Thakkar**, 2025-02-17 ([email](https://lore.kernel.org/git/D7UTMXEUFQS8.15HJN6CTDM16S@gmail.com/)):

```text
Sure, I can co-mentor either of the "Consolidate ref-related functionality
into git-refs" or "Refactoring in order to reduce Git’s global state"
projects as well, if needed.

Sure thing!

Thanks.
```

**Patrick Steinhardt**, 2025-02-28 ([email](https://lore.kernel.org/git/Z8FUsPOcg9ht65Bp@pks.im/)):

```text
Yay!

Thanks, I've accepted the docs.

Patrick
```

**Kaartic Sivaraam**, 2025-02-28 ([email](https://lore.kernel.org/git/6C29409D-691B-471F-B08C-83E14D35EE13@gmail.com/)):

```text
Hi Christian, Patrick, Ghanshyam, Karthik, Jialuo and all,

I'm glad to announce that we've successfully been selected as a mentoring organization for GSoC this year[1]!

Christian, Patrick and Karthik,

As you're already members of the organization kindly log in to the GSoC portal to read and accept this year's Program Rules and Org Member agreement. Let me know once that's done. I could then add you to this year's program.

Ghanshyam and Jialuo,

As you're new to the program, I've sent you an invite. You should've got an e-mail about it. Kindly sign up via the same to read an accept the Program Rules and Org Member agreement. Let me know once that's done. I could then add you to this year's program.

Let's look forward towards for a great summer this year! :-)

[[ References ]]

[1]: https://summerofcode.withgoogle.com/programs/2025/organizations/git
```

**Christian Couder**, 2025-02-28 ([email](https://lore.kernel.org/git/CAP8UFD0Tos_3kF+FBfQWiL=69M2bZKcisYCT=5p_Qgt9hv+dJQ@mail.gmail.com/)):

```text
On Fri, Feb 28, 2025 at 4:03 AM Kaartic Sivaraam

Nice! Thanks for your work on this and for reporting it!

Done.

Sure :-)
```

**shejialuo**, 2025-02-28 ([email](https://lore.kernel.org/git/Z8FEaIzK60EDMEFn@ArchLinux/)):

```text
Thanks for working on this.

I have already signed up and accepted the agreement.

Yes, that would be a great journey.

Thanks,
Jialuo
```

**Ghanshyam Thakkar**, 2025-02-28 ([email](https://lore.kernel.org/git/D83ZYCF2FK80.31D5JQKVVP069@gmail.com/)):

```text
Nice!

I'e signed up and accepted the Program Rules and Org Member agreement.
Thanks for managing the process!

Looking forward to it!
```

**Kaartic Sivaraam**, 2025-03-01 ([email](https://lore.kernel.org/git/F59FB3BE-59D7-4233-A75D-F756678ED9E7@gmail.com/)):

```text
Nice. I've added all of you to the 2025 program. You should be able to access this year's program page at:

  https://summerofcode.withgoogle.com/organizations/git/programs/2025/
```

**Karthik Nayak**, 2025-03-03 ([email](https://lore.kernel.org/git/CAOLa=ZSHETyzEyyJvP-VT9CbvrJt_jV65nEyCOzR3YGRgFNkrQ@mail.gmail.com/)):

```text
That's amazing news. I've signed up. Thanks for handling all of this!
```

**Karthik Nayak**, 2025-03-07 ([email](https://lore.kernel.org/git/CAOLa=ZRM3bLcR3s6nE8nXFv32zX8-mL6fSh1vbsVetJcp9KFhw@mail.gmail.com/)):

```text
I wonder if with Ghanshyam also mentoring, if this statement still
holds true

  Note about limit of project selection

  Kindly note that considering the bandwidth of available mentors, the
  Git project would only mentor up to 3 contributors this year.

Maybe we can do 4 projects this year?
```

**Kaartic Sivaraam**, 2025-03-20 ([email](https://lore.kernel.org/git/ffefdd01-ec80-4af4-b011-723ad1260f68@gmail.com/)):

```text
Hi Karthik,

Sorry for the delayed response! I kind of missed to respond unintentionally.

While we do have 5 volunteers for mentoring students this year, we only
have 3 candidates who could play the role of the primary mentor.
Ghanshyam and Jialuo only prefer to co-mentor as far as I could
understand. So, that still gives us a limit of 3 projects doesn't it?

Kindly correct me in case I'm missing anything.
```

**Karthik Nayak**, 2025-03-21 ([email](https://lore.kernel.org/git/CAOLa=ZTsp-N3h5bbquFjEY_XSBV=GqCwDWUDCykBfERbxg8PNg@mail.gmail.com/)):

```text
You're right, I didn't think of that :)
```

### 2025-04-05: Project Proposal: Refactoring in order to reduce Git's global state

- **Author:** Anthony Wang
- **Emails:** 3 | **Versions:** up to v2 | **In Git's history:** not found
- **Thread:** https://lore.kernel.org/git/20250405104124.25272-1-anthonywang03@icloud.com/

**Commit message of the first version:**

```text

Hi all,

I'm interested in working with Git over the summer to "Refactor in Order
to Reduce Git's Global State." My main motivation for choosing this idea
is that improving Git's environment handling will enhance long-term
maintainability and scalability, and allow for multiple-repository
interactions.

This is the first version of my proposal. I would love to
receive feedback on the content or structure, especially on the points
pertaining to the actual implementation of the project and planned work.
I will also discuss my past experience, and speak on why I believe I
will be able to effectively contribute in a sustainable way to this
large undertaking.
```

**Kaartic Sivaraam**, 2025-04-06 ([email](https://lore.kernel.org/git/08ace3a3-1eec-499c-a1f8-350832ed7519@gmail.com/)):

```text
Hi Anthony,

Thank you for your proposal! It seems you're starting a bit late in the
cycle. Anyways, just wanted to send in a gentle reminder that the
proposal submission deadline is April 8 18:00 UTC. So, there's very less
time until the same. You may want to consider submitted your current
proposal and use the option provided in the GSoC website to update the
proposal before the due date (if necessary). This would help avoid a
last minute rush.

Also, a feedback about your proposal. You would need to include the
detail about the microproject you've worked on and the state of the same
in the proposal. This helps us while reviewing the proposals.

Feel free to let me know in case you face any difficulty with submitting
your proposal.
```

### 2025-05-11: Welcoming our 2025 contributors and thanking our applicants

- **Author:** Kaartic Sivaraam
- **Emails:** 1 | **Versions:** up to v1 | **In Git's history:** not found
- **Thread:** https://lore.kernel.org/git/A2C60325-F96A-49FC-8910-035BFC209EB5@gmail.com/

**Commit message of the first version:**

```text
Hello all,

As you may be aware, the results for GSoC 2025 have been officially
announced[1]. We have 3 contributors contributing to Git this year[2].
They are as follows:

  - Ayush Chandekar

    Project: Refactoring in order to reduce Git’s global state
    Mentors: Christian Couder, Ghanshyam Thakkar

  - Lucas Seiki Oshiro

    Project: Machine-Readable Repository Information Query Tool
    Mentors: Karthik Nayak, Patrick Steinhardt
```

### 2026-01-16: Git project and GSoC 2026

- **Author:** Christian Couder
- **Emails:** 19 | **Versions:** up to v1 | **In Git's history:** not found
- **Thread:** https://lore.kernel.org/git/CAP8UFD11txMWSfMTvDtcBJuuZA5mKffo6XUyR9LWk2d_N0RRtA@mail.gmail.com/

**Commit message of the first version:**

```text
Hi everyone,

The application period for mentoring organizations to participate in
GSoC 2026 is from January 19 to February 3. Let's try to anticipate a
bit and decide soon if the Git project wants to participate.

If we want to participate, we need (co-)mentors, org-admins, projects
and micro-projects ideas, and we need to update existing pages or
create new ones on the Git Developer Pages (git.github.io) website (or
on git-scm.org if we want to switch this to it now). Please chime in
if you are interested.

About (co-)mentors and org-admins, Karthik, Justin, Siddharth and me
have already expressed their interest in (co-)mentoring in internal
GitLab discussions. I am willing to be an org-admin too.
```

**Lucas Seiki Oshiro**, 2026-01-18 ([email](https://lore.kernel.org/git/29682837-D2F2-47B7-B1A4-5CED32FCCA49@gmail.com/)):

```text
Hi, Christian!

I've just finished my master's and I still don't know what I'll be
doing in the rest of this year, so I can't guarantee that I'll be
able to be a co-mentor. But I'll be glad to help in the Developer
Pages.

A really good team!

Thanks!
```

**Christian Couder**, 2026-01-19 ([email](https://lore.kernel.org/git/CAP8UFD2LOpmXxF0kjbLO1V4YS3ti8Dqj1w8Pu6-JSz3y=fXWpg@mail.gmail.com/)):

```text
Hi Lucas,

On Mon, Jan 19, 2026 at 1:44 AM Lucas Seiki Oshiro

Thanks, I will add you to the Slack channel.
```

**Christian Couder**, 2026-01-21 ([email](https://lore.kernel.org/git/CAP8UFD12hQCp+=aVkUjDuiTJ6r5BM6RaBkz0oLPbdqzaTjCgxg@mail.gmail.com/)):

```text
Hi Ayush,

On Wed, Jan 21, 2026 at 11:39 AM Ayush Chandekar

Thanks, I will add you to the Slack channel.
```

**Christian Couder**, 2026-01-22 ([email](https://lore.kernel.org/git/CAP8UFD0kEATc6sU4r2pVq9k2X737Tk+_VXrxXx8K=M6=ciL=vQ@mail.gmail.com/)):

```text
Hi Kaartic,

On Thu, Jan 22, 2026 at 6:08 AM Kaartic Sivaraam

Great, thanks! I will add you to the Slack channel.

Yeah, project idea suggestions are very welcome.
```

**Kaartic Sivaraam**, 2026-01-22 ([email](https://lore.kernel.org/git/35E56A79-FD65-4CBF-9A35-BCFB9A169BFA@gmail.com/)):

```text
Hi Christian,

Thank you for initiating the discussion.

Indeed.

I would be glad to help as an org-Admin this year too. I could act as a fallback mentor in case any mentor / co-mentor becomes unavailable during a particular period of the program.

I also Cc-ed Chandra Pratap as they expressed interest to be a co-mentor before.

Wonderful to see that we already have 5 potential mentors! Keep them coming! Also, it would be nice to hear potential idea suggestions too. The more the merrier :-)

Cool!
```

**Chandra Pratap**, 2026-01-22 ([email](https://lore.kernel.org/git/CA+J6zkSo1LuFUdTU8m6z4vANrJ2r88EV6RDDC_0ZW3bWec2v2Q@mail.gmail.com/)):

```text
Hey all!

I'd be glad to help as a co-mentor. I think I'd be able to best help
with project ideas related to reftable or testing, seeing how I worked
on reftable tests in my GSoC project, but please let me know if I can
help with anything else as well!
```

**Kaartic Sivaraam**, 2026-01-29 ([email](https://lore.kernel.org/git/BAD29E01-C358-456F-8E31-058AC0AED0C8@gmail.com/)):

```text
Hi all,

Just a gentle nudge for the project ideas. The deadline to apply for GSoC is Feb 3 18:00 UTC. We need the ideas page ready a couple of days before it at least.

Feel free to chime in to suggest ideas that would be achievable by someone new-ish to the community. If you're doubtful whether an idea would be relevant for GSoC, feel free to share the same and we can discuss it.

The same goes for micro project suggestions. Feel free to share new ones that could be added to the following microprojects page:

<https://git.github.io/SoC-2025-Microprojects/>
```

**Christian Couder**, 2026-01-29 ([email](https://lore.kernel.org/git/CAP8UFD29LtG2dRRB4f6mZAHNGqDmDxUV4ULYw3w3OYg15ZBBYg@mail.gmail.com/)):

```text
Hi,

On Wed, Jan 28, 2026 at 9:28 PM Kaartic Sivaraam

Thanks for the nudge!

Here are ideas I came up with:

1) Continue the current work on removing global variables.

2) Finish, and then maybe improve, some work Eric Ju started a long
time ago on `git cat-file`.

3) Improve git-backfill, or maybe a different command, so it can
remove large local blobs when they are available on a promisor remote
(for clients who want to get back disk space).

4) Implement some kind of fetch order when more than 1 promisor remote
is configured (this order could be passed from servers to clients
through the promisor-remote protocol to make sure the fetches happen
in the optimal order).

5) Make the promisor-remote protocol useful when the server wants to
advertise "better-connected" remotes (not just remotes the server
uses) as Junio suggested some time ago (see
[… cut, see the email for the rest]
```

**Lucas Seiki Oshiro**, 2026-01-29 ([email](https://lore.kernel.org/git/21D9FA76-F382-483E-817F-C3947C939D16@gmail.com/)):

```text
From my side, I have these features in my local backlog:

- remove the dependency on `the_repository`
- use the category as key
- add the path-related values (copied from git-rev-parse "Options for
  Files"):
  - git-dir
  - common-dir
  - toplevel
  - superproject-working-tree
- add more values currently obtained through
`git rev-parse --git-path`:
  - grafts file
  - index file
  - objects directory
  - hooks directory
  - git-prefix
  - other paths that are adjusted by update_common_dir()

I already started to add those path-related values [1], but I think
that the major problem is deciding whether we should use relative or
absolute paths.

I also think that we have room for other information that we retrieve
through commands other than git-rev-parse.
[… cut, see the email for the rest]
```

**Karthik Nayak**, 2026-01-30 ([email](https://lore.kernel.org/git/CAOLa=ZTK-PdJAYfDVPW3qLN+nBCe71Q=E8xohJzbFK=EH8sNkA@mail.gmail.com/)):

```text
Thanks Chris for leading this effort!

I'd be willing to mentor any of the projects listed. I have a little
context in all of these, but that's a good reason to understand more :)

Maybe we can also decide how many projects we are willing to mentor this
year?

Karthik
```

**Christian Couder**, 2026-02-03 ([email](https://lore.kernel.org/git/CAP8UFD0qtn_1VAA1SiAMjGVF7Qv9qC1GdDmsbkK1xvq=SFxTaQ@mail.gmail.com/)):

```text
Hi Lucas and everyone,

On Thu, Jan 29, 2026 at 9:41 PM Lucas Seiki Oshiro

Thanks a lot for this. I have used it in the new SoC-2026-Ideas page I
just added:

https://git.github.io/SoC-2026-Ideas/

It contains the 3 following projects:

1) Refactoring in order to reduce Git's global state

2) Improve the new `git repo` command

3) Complete and extend the `remote-object-info` command for `git cat-file`

I have removed myself from the potential mentors of project 2), where
I used material from your email.

Otherwise everyone who said they were interested in (co-)mentoring
should be listed as a potential mentor of each of these projects. Feel
free to send MRs or just email requests and I will remove you.

We can still add more projects (and potential (co-)mentors) or maybe
[… cut, see the email for the rest]
```

**Christian Couder**, 2026-02-03 ([email](https://lore.kernel.org/git/CAP8UFD3BM1TOK+KUPp-BztCH-vOi8aqjNDN2hXO8bogG_cnWsg@mail.gmail.com/)):

```text
Hi Karthik,

Thanks for being willing to mentor any of the projects. It will likely
help us better manage the different possibilities.

I don't think we need to decide right now. Let's wait until everyone
has stated their preferences. It might happen that other projects get
proposed or that some mentors agree on (co-)mentoring more than one
project.
```

**Christian Couder**, 2026-02-03 ([email](https://lore.kernel.org/git/CAP8UFD07yEVibYL-DwmRj4AQtdbE600LwQDR3Nf5j9FxnQ+mnQ@mail.gmail.com/)):

```text
On Tue, Feb 3, 2026 at 10:37 AM Christian Couder

Lucas, Justin, Siddharth, Ayush and Chandra,

I have also invited you as "Mentor" into the Git org on the GSoC
website. Let me know if you haven't received the invite or if you have
issues with it.

Kaartic, and Karthik,

You should still be Org Admin and Mentor respectively for the Git org
on the GSoC website.

I have removed everyone else, but please let me know if you still want
to participate.
```

**Christian Couder**, 2026-02-03 ([email](https://lore.kernel.org/git/CAP8UFD3Bf9y-sKfFXBXmq54MQ7AAgJ+5B5O0Yak==s2vUUXruw@mail.gmail.com/)):

```text
On Tue, Feb 3, 2026 at 11:08 AM Christian Couder

I have also applied for the Git project as a GSoC 2026 Organization as
the deadline was today at 18:00 UTC.
```

**Christian Couder**, 2026-02-03 ([email](https://lore.kernel.org/git/CAP8UFD15Fkx0t4DYcWjK+WgeZBOzfYNyOePQXGU46Fyf4+pFgA@mail.gmail.com/)):

```text
Hi Chandra,

On Thu, Jan 22, 2026 at 3:43 PM Chandra Pratap

Thanks for volunteering!

We don't have project ideas related to reftable or testing in our idea
list, but we could add some. If you have preferences among the
projects listed there, let us know though.
```

**Chandra Pratap**, 2026-02-03 ([email](https://lore.kernel.org/git/CA+J6zkR0tvv1b7db+jQ_XW4ft3_p07bCJOm96B30VKx1abpF0w@mail.gmail.com/)):

```text
On Tue, 3 Feb 2026 at 16:03, Christian Couder

Among the present ideas, I think I will be best able to help with "Complete
and extend the remote-object-info command for git cat-file". I could help
with the other projects as well but I think my co-mentor(s) would have to
pick up too much slack in that case.

P.S: I did not receive the "mentorship invite" that you talked of earlier.

Thanks,
Chandra.
```

**Christian Couder**, 2026-02-03 ([email](https://lore.kernel.org/git/CAP8UFD0oPL1e1wcy5_q_kmrEv-3YkJHVXutgdFHsZ+hLtb+JvA@mail.gmail.com/)):

```text
On Tue, Feb 3, 2026 at 3:15 PM Chandra Pratap

Fine, I have removed you as a possible mentor for the two other projects then.
```

**Kaartic Sivaraam**, 2026-02-23 ([email](https://lore.kernel.org/git/A01D97A5-48EC-4633-B0BE-8C1541156C2A@gmail.com/)):

```text
Hi everyone,

Just to keep this thread updated. Git has been successfuly accepted as a mentoring organization for 2026. Thank you to Christian for organizing. Also, thank you to our community members who've volunteered to mentor students this year: Karthik Nayak, Justin Tobler, Siddharth Asthana, Chandra Pratap and Ayush Chandekar

Let us look forward towards a good summer of code experience for the new contributors who could potentially become long-term members of the community.
  <https://summerofcode.withgoogle.com/programs/2026/organizations/git>

It's good to see GSoC related contributions in the list already. Similarly, we'll be seeing more candidates participating by sending out their micro-projects. Let's give them a good guidance :-)

That said, we have the ideas listed in our ideas page. Feel free to suggest more ideas if you have any.

  <https://git.github.io/SoC-2026-Ideas>

Volunteer mentors willing to mentor students are always welcome. Let us know if you're interested.
```

### 2026-03-01: Editing GSoC Project Ideas

- **Author:** Phillip Wood
- **Emails:** 4 | **Versions:** up to v1 | **In Git's history:** not found
- **Thread:** https://lore.kernel.org/git/c67066fb-f857-4738-a3a2-53108c57456a@gmail.com/

**Commit message of the first version:**

```text
I'd be very grateful if someone with write access could please update
the description of "Refactoring in order to reduce Git’s global state"
[1] to stop recommending moving settings from `environment.c` into
`struct repository_settings`. That struct was originally added to hold
config settings that were already lazily parsed. We've had a number of
submissions that move eagerly parsed config settings into that struct
where an invalid config setting causes git to start dying in unexpected
places when the lazy parsing fails.

The current wording of the suggested microproject does not mention any
of the subtleties involved which sets students up to fail. A better
suggestion would be for them to look at what Bello Caleb Olamide has
been doing in their Outreach project [2].

I haven't been following Stolee's work [3] on "git conifg list --type"
```

**Christian Couder**, 2026-03-01 ([email](https://lore.kernel.org/git/CAP8UFD2Q7gctwzGOe+rbgdXZSbDbV0dmM-cx4qt_d8nKi88=HA@mail.gmail.com/)):

```text
Hi Phillip,

Yes, we should definitely update the description. Thanks for telling
us about this.

Yeah, I agree. We should suggest that.

I haven't followed Stolee's work either, but I will take a look.
Thanks for the pointer.

In the meantime, if you have concrete suggestions for change you can
submit one or more PRs to the https://github.com/git/git.github.io/
repo.

Thanks again anyway!
```

**Kaartic Sivaraam**, 2026-03-02 ([email](https://lore.kernel.org/git/8bf53293-f2cb-4780-9ece-a77f32f485d7@gmail.com/)):

```text
+Cc Stolee

Hi Phillip,

Indeed. Thank you for the suggestion. We've tried to tweak the
description accordingly. Kindly check and let us know if it still needs
any tweaks:

   https://git.github.io/SoC-2026-Ideas/

I've not yet mentioned stolee's work in the tweak as it is a work in
progress. I'll leave it for a future enhancement in case it is really
worth mentioning the same.

Just to add to this, any patches via mailing-list are also welcome if
that's preferred :-)
```

**Phillip Wood**, 2026-03-04 ([email](https://lore.kernel.org/git/28ebbc8f-4b3c-4d2a-b9f4-046de95923ed@gmail.com/)):

```text
Hi Kaartic

Thanks for updating that, it is certainly much clearer.

That sounds sensible as none of us have actually thought through if it
is useful yet.

Thanks I'll bear that in mind

Phillip
```

### 2026-04-10: Call for Mentors - Help Us Welcome More Contributors to Git

- **Author:** Kaartic Sivaraam
- **Emails:** 2 | **Versions:** up to v1 | **In Git's history:** not found
- **Thread:** https://lore.kernel.org/git/7207a7f0-3806-4ff3-a3d2-2cdcc23f913a@gmail.com/

**Commit message of the first version:**

```text
Hi all,

We have great news and a small challenge — and we need your help.

This year, Git received 19 GSoC proposals, which speaks to the growing
interest in contributing to our project. We have 5 strong project ideas
[1] and are working to select as much candidates as possible (at the
moment we're capped at 3-4). We're constrained not by the quality of
proposals, but by mentor availability. Right now, we have only 6 mentors
(3 primary, 3 co-mentors), and that limits how many promising
contributors we can take on.

That's where you come in.

If you have experience contributing to Git and can spare some time this
```

**Christian Couder**, 2026-04-10 ([email](https://lore.kernel.org/git/CAP8UFD3QhuO8JWpLeQXVQRXRUSb0P1zoXeNvhyf=vsS-EqP1rg@mail.gmail.com/)):

```text
Hi,

On Fri, Apr 10, 2026 at 5:01 AM Kaartic Sivaraam

Yeah, 19 valid proposals from applicants who spend time working on a
micro-project, on a proper proposal that they submitted to the mailing
list and often on a number of patches and reviews.

Yeah, and co-mentoring can be very little work.

Thanks.
```

### 2026-05-03: Welcoming our 2026 contributors and thanking our applicants

- **Author:** Kaartic Sivaraam
- **Emails:** 1 | **Versions:** up to v1 | **In Git's history:** not found
- **Thread:** https://lore.kernel.org/git/CA+ARAto8ZLSu3oFS1QaOqc++Dm+Wb35EqeBo6JUJ5jVG4MZNbg@mail.gmail.com/

**Commit message of the first version:**

```text
Hello all,

As you may be aware, the results for GSoC 2026 have been officially
announced[1]. We have 4 contributors contributing to Git this year[2].
They are as follows (in no particular order):

  - K Jayatheerth

    Project: Improve the new git repo command [3]
    Mentors: Justin Tobler, Lucas Oshiro

  - Pablo Sabater

    Project: Complete and extend the remote-object-info command for
git cat-file [4]
```

### 2026-11-28: Introduction and microproject: fetch --filter error message

- **Author:** Kaartic Sivaraam
- **Emails:** 1 | **Versions:** up to v1 | **In Git's history:** not found
- **Thread:** https://lore.kernel.org/git/a079bc60-c064-40f3-a5f3-2723c9b572ef@gmail.com/

**Kaartic Sivaraam**, 2026-11-28 ([email](https://lore.kernel.org/git/a079bc60-c064-40f3-a5f3-2723c9b572ef@gmail.com/)):

```text
Hi Krishna,

Good. Thank you for you interest in Git!

That is unsure at the moment. That idea is part of current year's
Outreachy proposal. If we pick someone for that project this year, it
would not be present for GSoC 2027. Even if we don't pick someone for
that idea for this Outreachy, there is no guarantee that the idea would
there for GSoC 2027. It depends on the discussion that would happen a
couple of months later.

Generally it is better to follow what the "Note about getting involved
early" section in the General Application guide[1] and work on other things.

[1]: https://git.github.io/General-Application-Information/
```

