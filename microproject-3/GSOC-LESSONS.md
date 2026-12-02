# GSoC lessons for the Git project

**Written:** 3 December 2026, for GSoC 2027
**Sources:**
- 954 GSoC-related emails from the Git mailing list (January 2025 to November 2026)
- Git's official application guide (`General-Application-Information`, as of 1 December 2026)
- The GSoC 2026 ideas page
- Git's commit history

Every quote links to the original email. The per-search reports are in
[`mailing-list/`](mailing-list/) (files starting with `gsoc-`).

---

## Contents

1. [The numbers: how hard is it?](#1-the-numbers-how-hard-is-it)
2. [Who got selected, and what they had done](#2-who-got-selected-and-what-they-had-done)
3. [The yearly timeline](#3-the-yearly-timeline)
4. [The official requirements](#4-the-official-requirements)
5. [The AI rules (very important)](#5-the-ai-rules-very-important)
6. [What a proposal must contain](#6-what-a-proposal-must-contain)
7. [What mentors said about proposals](#7-what-mentors-said-about-proposals)
8. [Mistakes seen in proposals](#8-mistakes-seen-in-proposals)
9. [Early introductions: what to do now](#9-early-introductions-what-to-do-now)
10. [What kind of projects Git offers](#10-what-kind-of-projects-git-offers)
11. [What the summer looks like if selected](#11-what-the-summer-looks-like-if-selected)
12. [My plan for GSoC 2027](#12-my-plan-for-gsoc-2027)
13. [Proposal checklist](#13-proposal-checklist)

---

## 1. The numbers: how hard is it?

| Year | Proposals received | Spam / AI-generated | Valid proposals | Project ideas | Mentors | **Selected** |
|---|---|---|---|---|---|---|
| 2025 | 79 | **71** | about 8 | 4 | — | **3** |
| 2026 | — | — | **19** | 5–6 | 6 (3 main + 3 co-mentors) | **4** |

Sources:
- 2025: Christian Couder, 15 Apr 2025
  ([email](https://lore.kernel.org/git/CAP8UFD37_qsTjM97GK2EOWHteqoUKdwxjKS-SU629H2LnbTTtA@mail.gmail.com/)):
  > "This year 71 out of 79 proposals we received for the GSoC 2025 were
  > spammy and very often AI generated."
- 2026: Kaartic Sivaraam, 10 Apr 2026
  ([email](https://lore.kernel.org/git/7207a7f0-3806-4ff3-a3d2-2cdcc23f913a@gmail.com/)):
  > "This year, Git received 19 GSoC proposals … We're constrained not by
  > the quality of proposals, but by mentor availability. Right now, we
  > have only 6 mentors."

  and Christian Couder's reply
  ([email](https://lore.kernel.org/git/CAP8UFD3QhuO8JWpLeQXVQRXRUSb0P1zoXeNvhyf=vsS-EqP1rg@mail.gmail.com/)):
  > "Yeah, 19 valid proposals from applicants who spend time working on a
  > micro-project, on a proper proposal that they submitted to the mailing
  > list and often on a number of patches and reviews."

The official guide says:
> "These days we usually accept between around 1 to 3 GSoC contributors."

**What this means:**
- Only a few places (3–4), so the competition is real.
- **Most proposals are rejected straight away for being AI spam.** An honest,
  hand-written proposal from someone the mentors have seen on the list is
  already ahead of most.
- The real competition is the roughly 20 serious applicants who did a
  microproject, sent patches and posted their proposal on the list.

---

## 2. Who got selected, and what they had done

From the "Welcoming our contributors" emails
([2025](https://lore.kernel.org/git/A2C60325-F96A-49FC-8910-035BFC209EB5@gmail.com/),
[2026](https://lore.kernel.org/git/CA+ARAto8ZLSu3oFS1QaOqc++Dm+Wb35EqeBo6JUJ5jVG4MZNbg@mail.gmail.com/)),
checked against Git's history:

| Year | Selected contributor | Project | Commits in Git **before** selection | First commit | Proposal versions on the list |
|---|---|---|---|---|---|
| 2025 | Ayush Chandekar | Reduce Git's global state | 1 | Feb 2025 (a **pipe-fix microproject**: t6423) | 3 |
| 2025 | Lucas Seiki Oshiro | Repository information query tool | 3 | Feb 2025 | 3 |
| 2025 | Meet Soni | Consolidate ref commands into `git refs` | 12 | Dec 2024 | 1–2 |
| 2026 | K Jayatheerth | Improve the new `git repo` command | **15** | May 2025 | 4 (**also applied in 2025, not selected**) |
| 2026 | Pablo Sabater | Complete `remote-object-info` for `git cat-file` | 8 | **Mar 2026** | 4 |
| 2026 | Siddharth Shrimali | Disk space recovery for partial clones | 11 | **Mar 2026** (pipe-fix microproject: t3700) | 1 |
| 2026 | Tian Yuchen | Reduce Git's global state | 8 | Jan 2026 (t1005 microproject) | **7** |

### Patterns

1. **Everyone had patches accepted into Git before selection** (1 to 15).
2. **The microproject was usually their first patch,** and two winners did
   the **same pipe-fix microproject as mine**.
3. **Most did more than the microproject:** 2026 winners had 8–15 commits each.
4. **Starting late can still work if you're very active:** Pablo and
   Siddharth started in March 2026 and made 8–11 commits in about 6 weeks.
5. **Not being selected once isn't the end:** K Jayatheerth applied in
   2025, wasn't selected, kept contributing (15 commits), and was selected in 2026.
6. **They revised their proposal on the list,** up to 7 versions.
7. **Being selected can lead to mentoring:** in 2026, three former GSoC
   contributors (Ayush, Lucas, Chandra) became mentors.

---

## 3. The yearly timeline

From the 2025 and 2026 emails. **GSoC 2027 dates aren't announced yet**;
they will probably be similar.

| When | What happens | 2025 | 2026 |
|---|---|---|---|
| Dec – Jan | Early applicants introduce themselves and start microprojects | ✔ | ✔ (introductions from 23 Dec 2025) |
| January | Google opens applications for **organisations**. Git starts planning | 19 Jan ([email](https://lore.kernel.org/git/8c8e8797-8de9-4684-94a0-f6c17a592dc5@gmail.com/)) | 16 Jan ([email](https://lore.kernel.org/git/CAP8UFD11txMWSfMTvDtcBJuuZA5mKffo6XUyR9LWk2d_N0RRtA@mail.gmail.com/)) |
| Jan – Feb | Organisation application period | until 11 Feb | 19 Jan – 3 Feb |
| Feb – Mar | Git's ideas page for the year is published and edited | | Edited in early March |
| **Late Feb – Mar** | **Applicants post draft proposals on the list and revise them** | 23 Mar – 8 Apr | 22 Feb – 30 Mar |
| **Deadline** | Final proposal submitted on the GSoC website | **8 Apr, 18:00 UTC** | **31 Mar, 18:00 UTC** |
| Late Apr – May | Results announced | 11 May | ~30 Apr (Git email 3 May) |
| May | Community bonding: get to know mentors, plan | ✔ | ✔ |
| Jun – Aug/Sep | Coding period, with weekly blog posts on the list | ✔ | ✔ (until 2 Sep) |

> "The last month should be enough to discuss your application. Before
> that, please work on other things." (official guide)

> "Sorry but we won't likely have time to review your proposal and other
> proposals before the end of the application period today at 18:00 UTC."
> — Christian Couder, 31 Mar 2026
> ([email](https://lore.kernel.org/git/CAP8UFD3xsMc+irB0Aiit3rMqHeSqodeKpSRRvjOKFGF-vvmx-Q@mail.gmail.com/))

**Don't wait until the last days.** Proposals sent at the end get no review.

---

## 4. The official requirements

From `General-Application-Information`. Applicants **must**:

| # | Requirement | Details |
|---|---|---|
| 1 | **Complete a microproject** | Only one. Quality, not quantity |
| 2 | **Write a detailed application** | "A typical application takes several pages." Include a presentation of yourself, and the design and timeline |
| 3 | **Post drafts on the mailing list** "long before the deadline" | "It is also expected that you will send several versions of your draft, responding to comments on the list." |
| 4 | **Link to your microproject discussion** | And its status: commit IDs if merged, or the branch name and status in "What's cooking" |
| 5 | Read the **GSoC Contributor Guide** | https://google.github.io/gsocguides/student/writing-a-proposal |
| 6 | Say which **project size** you prefer | 90, 175 or 350 hours |
| 7 | **Don't start the main project before selection** | "We want to discuss your ideas for the project through your application, not through patches." |

**Appreciated but not required:**
- **Reviewing other people's patches** on the list
- Contributions to other open-source projects, mentoring, community work

**Git prefers refactoring projects** over new features, because they can
be merged step by step.

---

## 5. The AI rules (very important)

Git added these rules in April 2025, after receiving 71 spam proposals.
Summary of the official guide:

| Rule | In their words |
|---|---|
| Legal | Patches must be signed off under the DCO, and "we cannot accept much AI generated code or documentation in general" |
| Check everything | "triple check everything", "build and test changes", "doubt anything [you] don't fully understand" |
| No AI output as-is | "It's unacceptable to send us something that is obvious AI slop, or that sounds overly formal or bloated … We want to interact with and mentor humans, not AIs." |
| Commit messages | "It's unacceptable to have an AI generate a commit message where it just describes what the code in the commit does, instead of the purpose of the change" |
| Consequence | "We won't consider candidates doing that." AI-generated applications "will be dropped" |
| Permanent record | "They also leave evidence on our mailing list archive of their bad behavior." |
| **Allowed** | Asking AI to **explain** things and guide you step by step; asking it to check for mistakes or style problems before you send |

**How this applies to me:** I use Claude to **learn and to check**. I
write my own patches, commit messages, emails and proposal, and I must
be able to explain every line. Reviewers have publicly pointed out
AI-looking patches (for example, stray blank lines in July 2026).

---

## 6. What a proposal must contain

Structure taken from selected 2026 proposals (Siddharth Shrimali, Tian
Yuchen, K Jayatheerth), plus mentor feedback:

| Section | What to write | Mentor advice |
|---|---|---|
| **1. About me** | Name, contact, time zone, studies, experience | Mention contributions to **other** projects too, with one sentence each (Christian) |
| **2. Synopsis / abstract** | 3–5 sentences: the problem and the plan | "This part is likely more relevant in the 'Synopsis' section up top … assume the reader doesn't know anything about the project" (Chandra Pratap) |
| **3. The problem** | Why it matters; the current state | **Summarise earlier work and discussions, with links** (Christian; Karthik) |
| **4. My contributions to Git** | Every patch: title, link, **status** | For merged patches give the commit ID or merge commit, and be precise (Christian). Split into Status / Description / Comments (Chandra) |
| **5. Microproject** | What it was, link, what I learned from the review | "include the detail about the microproject you've worked on and the state of the same" (Kaartic) |
| **6. Technical approach** | How I'll solve it, at the level of design | Show you understand the problem; "you don't have to provide all the nitty-gritty details" (Patrick) |
| **7. Deliverables** | The concrete things that will be merged | Each commit self-contained with tests and docs (Karthik) |
| **8. Timeline** | Week by week, in **small batches** that can each be merged | "Define smaller, self-contained batches of work that you can try to land individually" (Patrick) |
| **9. Availability** | Hours per week, exams, holidays | |
| **10. Blogging** | Weekly blog on the list | Selected contributors do this |
| **11. After GSoC** | How I'll stay involved | Git values people who stay, review and later mentor |
| **12. Why this project / why me** | Motivation | |

**Format:**
- Send the proposal **as plain text in the email body** on the list, not as an
  attachment or a link only:
  > "It would be great if you could send the proposal as plain text in an
  > email. This would allow people to access it more readily and provide
  > inline feedback." — Patrick Steinhardt, 26 Mar 2025
  > ([email](https://lore.kernel.org/git/Z-PKQNd2yI0ZaoIv@pks.im/))
- Subject: `[GSoC] Proposal: <project name>`, then `[GSoC v2] Proposal: …`
- **Send new versions as replies in the same thread:**
  > "I would recommend in-lining new versions in the same thread, it makes
  > it easier to review and also to note what comments were left in
  > previous versions." — Karthik Nayak, 8 Apr 2025
  > ([email](https://lore.kernel.org/git/CAOLa=ZQSnwSPw1U_-2YZzjK5z_jUEB3vGy=So5e+gpOa87Ei=w@mail.gmail.com/))
- Also upload it to the GSoC website **early**, and update it there before the deadline.

---

## 7. What mentors said about proposals

### 7.1 Scope: don't promise too much
> "I think that might be overly ambitious :) After all we're talking about
> ~3500 occurrences, and it won't be feasible to replace them all in the
> couple of months … I would recommend to properly scope _which_ variables
> you want to replace."
> — Patrick Steinhardt, 3 Apr 2025
> ([email](https://lore.kernel.org/git/Z-5b6INZXiXbEuU2@pks.im/))

> "I agree, most often students underestimate the time needed for
> iterating and getting reviews on the mailing list. Having smaller well
> defined [goals helps]."
> — Karthik Nayak, 16 Mar 2026
> ([email](https://lore.kernel.org/git/CAOLa=ZRpRv61Z7bkch53LJjsvZV2T3S+yRKOxYdK6U=oKW10YA@mail.gmail.com/))

### 7.2 Timeline: small batches, not one big "coding period"
> "The problem I see is that you only have one large 'Coding Period'. What
> we would like to see though is that you define smaller, self-contained
> batches of work that you can try to land individually, as well as an
> estimation around how long each of these batches will take you to both
> develop and land in Git itself."
> — Patrick Steinhardt, 4 Apr 2025
> ([email](https://lore.kernel.org/git/Z--kCrCnl3Zw4YG7@pks.im/))

### 7.3 Show you understand the problem, without designing everything
> "The intent is that we want to double check that the candidate has
> indeed invested a bit of time to understand the problem space and what
> is being asked of them. So you don't have to provide all the
> nitty-gritty details …"
> — Patrick Steinhardt, 2 Apr 2025
> ([email](https://lore.kernel.org/git/Z-zvGzD-mdwmaYrX@pks.im/))

> "I'd just define these additional subcommands as stretch goals and then it's fine."
> — Patrick Steinhardt, 3 Apr 2025
> ([email](https://lore.kernel.org/git/Z-5itjoHBV-dEPwU@pks.im/))

### 7.4 Read and summarise earlier work
> "I think you might want to summarize what has already been done for
> this project, especially the recent work by Olamide Bello."
> — Christian Couder, 9 Mar 2026
> ([email](https://lore.kernel.org/git/CAP8UFD391QPtk3Mtt5z17ivdVMk9EEWZuKhVtt7X9Twm7WTpRg@mail.gmail.com/))

### 7.5 Be precise about your contributions
> "For the patches that are merged to master, it could help if you could
> give the object ID of the merge commit that merged your commits into
> master, or alternatively the object ID of all your commits."
> — Christian Couder, 14 Mar 2026
> ([email](https://lore.kernel.org/git/CAP8UFD1=Ow6NNFKK6y5csmneVaS0J+e5z9pGjFmaVoJ2g1OPFg@mail.gmail.com/))

But the maintainer reminded everyone what matters most:
> "The success criteria of microproject being that the candidate has
> learned to effectively communicate what they did and interact with
> others on the list … Whether the resulting commit is in my tree or not
> is of much lesser importance than what we can see in the exchange in
> the discussion thread."
> — Junio C Hamano, 21 Mar 2026
> ([email](https://lore.kernel.org/git/xmqq5x6pb0st.fsf@gitster.g/))

### 7.6 Clear writing, no padding
> "Assume the reader doesn't know anything about the project or the
> problem it tackles beforehand."
> — Chandra Pratap, 14 Mar 2026
> ([email](https://lore.kernel.org/git/CA+J6zkROsbkr6mWQrEhnswtb4sOh+UMO+bt3P-5XDiAjhtcsMg@mail.gmail.com/))

> "Duplicating details just for the sake of a 'fuller' proposal waters
> down the impact of the rest of your work. There isn't a word count
> requirement after all :)"
> — Chandra Pratap, 15 Mar 2026
> ([email](https://lore.kernel.org/git/CA+J6zkSE1ek2einA=CimH0TNoR8Ou_-acp88hhtC5qV09-Xu5w@mail.gmail.com/))

Mentors also point out spelling mistakes and long sentences (Christian,
Mar 2026). Proofread.

### 7.7 Technical understanding is checked
Mentors test whether your approach is technically right. One applicant's
plan was corrected in detail by Phillip Wood (27 Feb 2026,
[email](https://lore.kernel.org/git/1d43d1d0-bf6b-4806-834e-89f545fab766@gmail.com/)),
and Junio thanked him "for a dose of sanity". **Understand the code you
write about.**

### 7.8 Several people applying for the same project is normal
> "There's only a finite number of projects and a larger number of
> students, so some of the projects will have multiple applicants. In the
> end we will pick the student who seems to be the best match based on
> both the proposal, the microproject and any other interactions with the
> community."
> — Patrick Steinhardt, 4 Apr 2025
> ([email](https://lore.kernel.org/git/Z--ivMYyD63JkTyH@pks.im/))

### 7.9 No microproject, no chance
> "One of the expectations for prospective applications for the GSoC is
> that they take up one of the microprojects listed."
> — Karthik Nayak, 4 Apr 2025, to an applicant who sent only a proposal
> ([email](https://lore.kernel.org/git/CAOLa=ZRmwSmFB1vTQ1+usMqbF0RHGF_QtboaLas6h-ZzKh34mA@mail.gmail.com/))

---

## 8. Mistakes seen in proposals

| Mistake | What mentors said |
|---|---|
| Proposal as an attachment or link only | Send it as plain text in the email (Patrick) |
| No microproject | Required (Karthik) |
| Microproject not described in the proposal | Include it and its status (Kaartic) |
| Wrong or vague patch status ("Merge Commit" for a normal commit) | Give exact commit IDs (Christian) |
| Too ambitious: promising to finish a multi-year effort | Scope it down (Patrick) |
| One big "coding period" | Small, mergeable batches with time estimates (Patrick) |
| Ignoring earlier work on the topic | Summarise it with links (Christian) |
| A "grab bag" of unrelated features | Keep a clear purpose (Patrick) |
| Padding to look longer | No word count requirement (Chandra) |
| New versions in new threads | Reply in the same thread (Karthik) |
| Starting late | Kaartic, 6 Apr 2025: "It seems you're starting a bit late in the cycle" ([email](https://lore.kernel.org/git/08ace3a3-1eec-499c-a1f8-350832ed7519@gmail.com/)) |
| Submitting on the last day | No time for review (Christian) |
| AI-generated text | Dropped (official guide) |

---

## 9. Early introductions: what to do now

Several applicants introduced themselves in **December 2025 and January
2026**. Mentors welcomed them and pointed them to two pages:

> "Thanks for your interest in Git and welcome to the community! You might
> be interested in the following pages if you haven't read them already:
> https://git.github.io/Hacking-Git/
> https://git.github.io/General-Microproject-Information/"
> — Christian Couder, 27 Dec 2025
> ([email](https://lore.kernel.org/git/CAP8UFD06kTxrzdVA-uRpAkGGA6itWuKu+6RH5YPWPmFFU=A4=g@mail.gmail.com/))

The latest advice to an early GSoC 2027 applicant (28 Nov 2026):

> "Generally it is better to follow what the 'Note about getting involved
> early' section in the General Application guide and work on other things."
> — Kaartic Sivaraam
> ([email](https://lore.kernel.org/git/a079bc60-c064-40f3-a5f3-2723c9b572ef@gmail.com/))

That section says:
- Start **several months early**: setting up email, learning the process
  and getting reviews takes time.
- "The more we can see that you invest in learning and participating in
  Git's development, the more we can be confident that you are motivated
  and will likely stay in the community."
- But **don't send a proposal more than about a month before the
  deadline**, because the project ideas can still change. Until then,
  **work on other things**: patches, reviews.
- Project ideas can change. Kaartic said the 2026 Outreachy ideas may or
  may not return for GSoC 2027.

**An introduction email can be short:** who you are, why Git, and which
microproject you're working on. Use `[GSoC]` in the subject.

---

## 10. What kind of projects Git offers

The 2026 ideas (from `SoC-2026-Ideas.md`):

| Project | Size | Difficulty | Languages |
|---|---|---|---|
| Refactoring to reduce Git's global state | 90 / 175 / 350 h | Medium | C, shell |
| Improve the new `git repo` command | 90 / 175 / 350 h | Medium | C, shell |
| Improve disk space recovery for partial clones | 175 / 350 h | Medium–Hard | C, shell |
| Implement promisor remote fetch ordering | 175 / 350 h | Medium–Hard | C, shell |
| Enhance the promisor-remote protocol | 175 / 350 h | Hard | C, shell |
| Complete `remote-object-info` for `git cat-file` | 90 / 175 / 350 h | Medium | C, shell |

**Every project needed C and shell.** "Reduce Git's global state" has
been offered every year since 2025 and was selected both years. The
2027 list isn't published yet; it usually appears around February.

> "We are also more than happy to receive proposals for other ideas
> related to Git." (2026 ideas page)

---

## 11. What the summer looks like if selected

- **Weekly blog posts on the list**, for example `[GSoC] [Blog] week 1: …`
  (K Jayatheerth, 4 Jun 2026,
  [email](https://lore.kernel.org/git/CA+rGoLee083Whzi3b9CP3Hxrq_cz58enN67ZQq5r0koczKeU1A@mail.gmail.com/)),
  ending with a final submission post (Siddharth Shrimali, 2 Sep 2026,
  [email](https://lore.kernel.org/git/CAGWgyh-rK=_SGHwVHMMGOgbsAEpondXK74xtym3VekAYzmHT9Q@mail.gmail.com/)).
  Examples are in [mailing-list/gsoc-6-weekly-blogs.md](mailing-list/gsoc-6-weekly-blogs.md).
- **Patch series go through many versions.** In 2026, the `git repo`
  series reached **v8** and the partial-clone series went from RFC to **v5**.
- **The same review rules apply** as for the microproject, so the
  microproject is real practice for the summer.
- Mentors meet contributors regularly. The GitLab Git team ran Slack
  channels for mentors and contributors in 2025 and 2026.

---

## 12. My plan for GSoC 2027

Based on everything above. Today is 3 December 2026.

| When | What I'll do | Why |
|---|---|---|
| **Dec 2026** | Send the **t6407 microproject**. Respond to every review. Introduce myself on the list (`[GSoC]`). Read `Hacking-Git` | Winners started with a microproject. Early introductions get mentor attention |
| **Dec 2026 – Feb 2027** | **Learn C basics** (variables, functions, pointers, structs) and read Git's C code around my patches | Every 2026 project needed C. I'm a beginner |
| **Jan – Feb 2027** | Send 2–5 more small patches (other test cleanups, typo or doc fixes, small bugs) | 2026 winners had 8–15 commits |
| **Jan – Feb 2027** | **Review** other applicants' patches when I understand them | Officially "appreciated", and it shows engagement |
| **Feb 2027** | When the 2027 ideas page appears: choose **one** project (prefer refactoring), read earlier work and discussions about it | Mentors ask for a summary of earlier work |
| **Early Mar 2027** | Post **proposal v1** as plain text on the list | About a month before the deadline: early enough for several review rounds, not too early |
| **Mar 2027** | Revise it: v2, v3…, as replies in the same thread | Winners sent 3–7 versions |
| **About 1 week before the deadline** | Upload the final proposal to the GSoC website | Don't wait for the last day |
| **Always** | Write everything myself; use AI only to learn and check | Git's AI rules |

**Even if I'm not selected:** keep contributing and apply again. K Jayatheerth did exactly this.

---

## 13. Proposal checklist

**Before writing**
- [ ] Microproject sent, reviewed, and (ideally) accepted
- [ ] A few more patches sent
- [ ] Project chosen; earlier patches and discussions about it read
- [ ] The GSoC Contributor Guide read

**Content**
- [ ] A synopsis a newcomer can understand
- [ ] Problem and earlier work summarised, with lore links
- [ ] Every contribution listed: title, link, exact status / commit ID
- [ ] Microproject described: what I did, what reviewers said, what I learned
- [ ] Technical approach that shows I understand the code
- [ ] Small batches with time estimates; stretch goals separate
- [ ] Availability (hours/week, exams), project size, blogging plan
- [ ] Post-GSoC plans

**Form**
- [ ] Written by me, plain and clear, no padding, proofread
- [ ] Sent as plain text in the email body, `[GSoC]` in the subject
- [ ] New versions as replies in the same thread
- [ ] Uploaded to the GSoC website early
