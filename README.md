# Airbnb growth skills

Ten of Airbnb's early growth plays (2007 to 2014), rebuilt as skills an AI assistant can run on your product today. Each one is checked against primary sources, says what the popular version of the story gets wrong, and ends in a concrete deliverable.

A skill is a folder containing a `SKILL.md` (instructions the AI loads when the task matches), plus reference files and scripts it uses while working.

## The skills

| Skill | Use it when | What the AI produces | Bundled tool |
|---|---|---|---|
| `airbnb-growth-playbook` | You have an open growth question | A diagnosis and the one play to run | |
| `platform-piggyback` | You need distribution and the people you lack already gather on a bigger platform | Venue map, the platform rules that apply (quoted), a compliant bridge design, build spec with events | Bridge patterns for all five bridge types; supplier-outreach rules |
| `supply-quality-concierge` | Conversion varies widely across user-made listings, profiles or pages | The attribute holding conversion back, a matched-pair pilot, an honest read-out, payback | `concierge_pilot.py` |
| `unscalable-sprint` | Some users, flat growth, unclear why | The cluster to sit with, the "excuse" that gets you in the room, invitations, session guide, 30-day calendar, scoreboard | Session guide |
| `demand-spike-launch` | Planning a launch or a new market | Scored list of demand spikes, how fragile the pick is, supply target, dated countdown, plan for the drop afterwards | `spike_score.py` |
| `story-ladder-pr` | You want press with no budget or contacts | The story to join, the checkable number, a verified reporter list, individual pitches, tier sequence | Pitch kit |
| `referral-loop-engineer` | Adding or fixing a referral programme | Funnel forecasts, incremental unit economics, reward ceiling, invite copy, event spec, test roadmap | `referral_model.py` |
| `experiment-guardrails` | Planning or reading an A/B test | Sample size and dated plan, or a read-out that checks split health, peeking and broken segments | `sample_size.py`, `analyze_experiment.py` |
| `trust-stack-audit` | Users stall where they must commit money, data or access | Trust ledger of every leap and the fear behind it, cold-start fix, ranked tests, drafted copy | Review-design and cold-start references |
| `eleven-star-journey` | The product works and nobody talks about it, or customers leave before first value | Storyboard of the journey, backlog mapped to frames, 11-star ladders, a hand-delivered test | Frame prompts, worked ladder |
| `market-tipping-launch` | Marketplace or local product across several markets | Your own tipping threshold (tested, with a range), per-market status, where to concentrate, whether to open more | `market_tipping.py` |

## Install

**Claude (desktop or web).** In `dist/` there is one `.skill` file per skill. Upload them where you manage skills in Claude's settings.

**Claude Code.** Copy the skill folders into `~/.claude/skills/` (available everywhere) or into `.claude/skills/` inside a project.

**Other agents.** Any agent that supports the open Agent Skills format (a folder with a `SKILL.md`) can load these folders as they are. Check your tool's documentation for where skills live.

**Any chat assistant.** Paste the contents of a `SKILL.md` into the conversation or into a project's instructions, and attach the files from that skill's `references/`, `scripts/` and `assets/` folders. Then describe your problem.

The scripts need Python 3.8 or later and nothing else. Run any of them with `--help`. Each skill's `assets/` folder has example input files showing the expected format.

## Try it

After installing, say something like:

- "Growth has been flat for two months and I don't know why. Where do I start?"
- "Here's the export from our pricing-page test. Can we call it?"
- "Our referral page gets no use. Fix it." (paste whatever numbers you have)
- "We're opening three new cities next quarter. Should we?"
- "38% of trials drop at the step where they connect their bank account."

## What is different about these

- **Sourced.** Every "what Airbnb did" section comes from founder talks, Airbnb's own engineering posts, or published research, with links at the bottom of each skill.
- **Honest about the legend.** Airbnb's "2.5x more bookings from professional photos" came from a self-selected group; an independent study put the effect near 9%. The "300% lift" from referrals was against the old referral programme, not the company. The "300 listings, 100 reviewed" number is an unpublished rule of thumb. Each skill says so and designs around it.
- **Compliant.** The original Craigslist integration and the cold emailing broke platform rules. The skill teaches the mechanism through routes that platforms allow and refuses the ones they do not.
- **They compute.** Six scripts do the arithmetic that usually gets skipped: sample size and run length, sample-ratio mismatch, peeking, broken-segment detection, incremental referral economics, a matched-pair pilot read-out, spike scoring with a fragility check, and a market's tipping threshold from its own history.
- **They say no.** The scripts are built to refuse a conclusion the data does not support: no threshold in noisy history, no winner from a test with a broken split, no "it works" from three pairs.

## How they were tested

Each of the ten skills was handed to an independent AI agent with a realistic request from a company unlike Airbnb (a B2B bank-connection product, a meal-kit subscription, a personal-trainer marketplace, a used-camera marketplace, a payroll tool, an API monitor, and others). The agent followed the skill, then reported where it was vague, generic, wrong or stuck. Every script was checked against hand calculations and run against malformed input: empty files, missing columns, text in number fields, zeros, negatives, pure noise. The skills and scripts here are the versions revised after those reports.

That is a test of whether an AI can follow them and whether the arithmetic is right. It is not evidence that the plays will work for your product. That is what the pilots and tests inside each skill are for.

## Limits

- The history is as accurate as public sources allow. Where sources conflict or a claim rests on one person's recollection, the skill says so.
- Nothing here is legal advice. Outreach, referral messages, guarantees, identity verification and use of other platforms all have rules that vary by country and platform. The skills flag where to check.
- Share-link formats and platform policies change. The skills tell the AI to confirm them against current documentation before anything is built.
- The scripts handle the specific analyses described. They are planning and reading aids, not a replacement for an experimentation platform or an analyst.

## Licence

Free to use, adapt and share. No affiliation with or endorsement by Airbnb.
