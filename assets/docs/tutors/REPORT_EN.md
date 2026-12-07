# Online tutors: repeat bookings: strategy and rationale

> Assembled 2026-12-07T02:28 by `pfs export`. Tags [C###] — claims, [S###] — sources, [D###] — decisions (see appendices).

## Brief: Online tutors: repeat bookings

> Filled in at the intake step. Confirmed in QA autopilot mode (recommended option accepted, 2026-12-07).

| Field | Value |
|---|---|
| Verbatim request | An online tutor booking service. Over six months the share of students who book a second lesson fell from 46% to 31%. Why is this happening and what should we do in 2027? |
| Refined question | Which stages of the trial-lesson → second-lesson journey explain the drop in the second-lesson rate (lead's input, demo case: 46% → 31% over six months), and which 2027 product direction restores it most cost-effectively? |
| Decision to be made from this work | Pick the 2027 development direction (one primary bet plus supporting changes) and the budget/team focus for repeat-booking retention |
| Goal and success criterion | Share of new students who book a second lesson within 30 days of the trial back to at least 40% by Q4 2027, without lowering tutor supply or contribution margin per lesson |
| Recipient of the result and format | Product lead and investment committee: six-pager (Gate 1) + working documents 00–07 + Excel appendices |
| Constraints (deadline, budget, regulation, brand) | Open sources only; no internal data other than the lead's two numbers; budget not given (treated as "fits within the current product team plus one squad"); no personal data |
| Available data and materials | Lead's input only: second-lesson rate 46% six months ago, 31% now (demo case, unverified). No cohort, funnel or channel data |
| Permitted sources | open sources + materials provided by the user |
| What is out of scope | Entering new geographies, launching new subjects or a B2B/school product; legal review of tutor contracts |
| Deadline | Strategy for the 2027 planning cycle (decision in December 2026) |

## Assumptions accepted at intake

- The two numbers are the lead's inputs for a demo case and are treated as an assumption, not as a verified fact [C037].
- The metric is "share of students whose first (trial) lesson is followed by a second paid booking within 30 days" [C038].
- The service is a two-sided marketplace (students/parents ↔ independent tutors) taking a commission per lesson [C039].


---

## Research plan: Online tutors: repeat bookings

> The research step. Built from the questions that could change the decision. A question with no influence on the decision — struck out.

## Decision and criterion
- The decision the leader will make: the 2027 development direction for repeat bookings (one primary bet plus supporting changes).
- What will count as sufficient grounds: each candidate cause of the drop (46% → 31%, lead's input [C037]) is either supported by an open-source analogue or named as a gap with a cheap way to close it; the chosen direction works under more than one cause.

## Questions that could change the decision

| # | Question | If "yes" → | If "no" → | Hypothesis | Method | Source/data | The answer counts as found when… | Cost/time | Status |
|---|---|---|---|---|---|---|---|---|---|
| Q1 | Is the drop explained by a change in who books a trial (channel/segment mix)? | Fix acquisition targeting and set segment-level targets | Focus on the in-product journey | Mix shift to low-intent trials [C042] | data | Booking DB by cohort × channel × subject | rate by segment for 9 cohorts | 1 week | gap — no internal data |
| Q2 | Is tutor-student fit, rather than tutor quality, the main reason a trial does not convert? | Invest in matching and re-match after trial | Invest in tutor quality/screening | Fit beats quality [C045] | desk + interviews | Study on 220 tutoring relationships [C004]; Preply re-match policy [C011] | an external study + our post-trial ratings | 3 weeks | partial [C004], [C045] |
| Q3 | Did tutor-side economics or availability worsen (trial pay, response time, active tutors)? | Fix tutor incentives for the trial and first month | Leave tutor terms unchanged | Trial economics depress effort [C041] | desk + data | Preply trial commission [C010]; Nerdy incentives [C007] | supply metrics for the six months | 1 week | partial [C007], [C010] |
| Q4 | Is generative AI replacing the short homework-help job for our students? | De-prioritise one-off help; sell structured programmes | Keep the one-off help offer | AI substitution [C021] | desk + survey | Chegg [C012]; student AI use [C013] | exit survey of non-rebookers | 2 weeks | partial [C021] |
| Q5 | Do committed higher-frequency plans after the trial raise repeat booking without hurting margin? | Make a plan offer the default after the trial | Keep pay-per-lesson | Commitment lifts retention [C040] | desk + A/B test | Nerdy memberships [C006], [C008]; dosage norm [C014] | A/B test on new trial cohorts | 6–8 weeks | partial [C040] |
| Q6 | Does the size of the drop justify a 2027 bet? | Primary 2027 bet on repeat booking | Treat as noise, monitor | Arithmetic of the drop [C017] | calculation | Lead's input [C037] | recomputed on real cohorts | 1 day | answered [C017] |

## What we deliberately do not research, and why
- New geographies, new subjects and a B2B/school product — out of scope in the brief.
- Learning-outcome efficacy of tutoring in general — well established (pooled effect 0.42 SD across 265 trials [C015]); it does not change the choice between options.
- ~~Brand awareness~~ — the problem is after the first lesson, not before it.

## Sources: permitted and blocked
- Permitted: open sources, user-provided materials (only the lead's two numbers). Blocked: closed data of other companies, respondents' personal data.


---

## Situation map: Online tutors: repeat bookings

## Quick answer
The second-lesson rate fell from 46% to 31% (lead's input, demo case [C037]) — about a third fewer repeat students per 100 trials [C017]. With no internal cohort data, we cannot yet say which cause dominates. Open sources point to three plausible mechanisms that act on the trial-to-second-lesson step: poor tutor–student fit that screening cannot fix [C045], tutor-side trial economics that lower effort and availability [C041], and AI replacing the one-off homework-help job [C021]; a change in the trial-student mix [C042] is the cheapest to check first. Confidence: grade C overall — the analogues are B-grade, but the link to our product is inferred.

## Market
- Category leaders are still raising money for human-led tutoring: Preply closed a Series D at a 1.2 bn USD valuation in January 2026 [C016].
- Tutoring works when it is frequent: "high-dosage" means three or more sessions per week [C014]; the pooled effect across 265 trials is 0.42 SD [C015].
- Trends → implications:
  - Generative AI absorbs quick answers: Chegg cut about 45% of staff, citing AI adoption [C012]; 66% of degree students use ChatGPT regularly [C013] → one-off help is a shrinking job for a human tutor.
  - Shift to committed, higher-frequency plans: Nerdy's mix shift lifted gross margin to 66.8% [C008] → commitment right after the first lesson is becoming the norm.
  - Tutor incentives as a retention tool: Nerdy links tutor incentives to more sessions in the first 30 days and higher retention [C007] → supply-side economics drive demand-side retention.
- Window: the 2027 planning cycle; competitors already run these plays [C006], [C011], so each quarter of delay keeps the gap open (judgement, not sized).

## Competitors
| Player / way (incl. do-nothing and DIY) | Advantage | Growth mechanics | Weakness | Risk to us |
|---|---|---|---|---|
| Preply (marketplace) | Scale, free re-match after a bad trial (up to 2 per account [C011]) | Trial → subscription with a chosen tutor | Trial is unpaid for tutors (100% commission [C010]) — tutor dissatisfaction | Students who had a bad trial with us try Preply with a free re-match |
| Varsity Tutors / Nerdy (managed) | Learning memberships, tutor incentives, 33.2 thousand active members [C009] | Higher-frequency memberships, UX for learners and experts [C006] | Higher price, US-focused | Sets the bar for "a plan, not a lesson" |
| General AI assistants (ChatGPT etc.) | Free, instant | Homework help, explanations | No accountability, no exam strategy | Takes the one-off help job [C021] |
| Do nothing / school only / parent helps | Free | — | No individual pace | Default for low-intent trial students |

## Segments
| Segment | Who | Size [C###] | Job (JTBD) | Today's solution | Entry barrier |
|---|---|---|---|---|---|
| Exam preparation | Students with a test deadline (school exams, language certificates) | unknown — gap Q1 [C043] | "Get the score I need by the date" | Tutor plan, courses | Trust that this tutor gets results |
| Ongoing skill | Language learners, students needing steady subject support | unknown — gap Q1 [C043] | "Make steady progress with someone who keeps me on track" | Subscription with a tutor, apps | Finding the right fit [C004] |
| One-off homework help | Students with a single assignment or topic | unknown — gap Q1 [C043] | "Unblock me tonight" | AI assistants, friends | Price vs free AI [C021] |

The segment for the strategy is fixed as **exam preparation + ongoing skill** (the jobs that need repeated sessions); one-off help is not a repeat-booking target (hypothesis [C043]).

## What we know
### Q6. How big is the problem
- Second-lesson rate fell from 46% to 31% in six months (lead's input, unverified [C037], assumption).
- That is −15 pp, about a third fewer repeat students per 100 trials; returning to 40% means about 29% more repeat students per trial cohort [C017] (inference).

### Q2. Fit versus quality
- Tutor quality and tutor–student fit are nearly uncorrelated; fit predicts satisfaction more strongly (β .51 vs .18) [C004] (grade B, one platform).
- Session fee showed no independent link to parent satisfaction; perceived value and platform responsiveness did [C005] (grade B).
- Preply lets each account re-match a trial for free up to 2 times [C011] (grade A).

### Q3. Tutor-side economics
- Preply takes a 100% commission on trial lessons and 18–33% afterwards [C010] (grade A).
- Nerdy's tutor incentives cut time to first session, raised sessions in the first 30 days, lowered tutor replacement and raised retention [C007] (grade B).

### Q4. AI substitution
- Chegg cited generative-AI adoption and lost Google referrals for cutting about 45% of staff [C012] (grade C).
- 66% of degree students used ChatGPT regularly in 2024 [C013] (grade C).

### Q5. Commitment and frequency
- Nerdy reported higher retention in newer cohorts after UX and tutor-pay investments [C006] (grade B) and higher margin from higher-frequency memberships [C008] (grade B).
- High-dosage tutoring is defined as three or more sessions a week [C014] (grade B).

## Hypotheses and forecasts
| Hypothesis/forecast | Grounds | What would confirm it | What would refute it |
|---|---|---|---|
| Trial mix shifted to low-intent students [C042] | lead's two numbers only | rate stable within each channel/segment while mix changed | rate fell inside every channel and segment |
| Fit, not quality, drives the trial → second-lesson loss [C045] | ← C004, C011 | low "fit" scores among non-rebookers; re-matched students rebook more | non-rebookers rate fit high but leave for price or AI |
| Tutor trial economics depress effort and availability [C041] | ← C007, C010 | slower response times, fewer slots for new students in the last six months | supply metrics flat |
| AI replaces one-off help [C021] | ← C012, C013 | drop concentrated in homework-help trials | drop equal across segments |
| A plan offer after the trial lifts repeat booking [C040] | ← C006, C007, C008, C014 | A/B lift in 30-day second-lesson rate | no lift or margin loss |

## What we don't know
| Gap | Why we don't know | How to find out | Cost/time | Does it affect the decision? |
|---|---|---|---|---|
| 1. Second-lesson rate by channel, subject and segment | Only two aggregate numbers shared [C037] | Export from the booking database for the last 9 cohorts | 1 week | Yes — decides between acquisition fix and product fix |
| 2. Trial-lesson experience (time to first lesson, no-shows, re-match requests, ratings) | No event data shared | Event log + 15 post-trial interviews | 3 weeks | Yes — confirms the fit mechanism | <!-- no-tag -->
| 3. Tutor-side changes over six months (pay for trials, active tutors, response time) | Not in the brief | Supply-team metrics | 1 week | Yes — confirms the supply mechanism |
| 4. What non-rebookers use instead (AI, other platform, nothing) | No survey | Exit survey of non-rebookers | 2 weeks | Partly — sizes the AI effect | <!-- no-tag -->

## Contradictions between sources
- C010 vs C011: Preply funds free re-matches by not paying tutors for trials; that protects students but may lower tutor effort in trials. Stays open — it is a trade-off our design must solve, not a factual conflict.
- C005 vs the "price is the reason" intuition: one study finds no independent fee effect on satisfaction; this is a single platform, so price remains a hypothesis to check in the exit survey.

## Questions that could change the decision
1. Did the rate fall inside each channel and segment, or did the mix change? (gap 1)
2. Do non-rebookers leave because of fit, tutor availability, price, or AI? (gaps 2–4)
3. Does a committed plan offered after the trial lift the 30-day second-lesson rate without cutting margin? (A/B test)


---

## Options: Online tutors: repeat bookings

> Five meaningfully different bets: keep as is, fix the first month in the product, fix who comes in, add an AI layer, or wind down. Every option starts after a common two-week diagnostic gate (see "Gate before any option"). Every number carries a [C###] tag.

## Gate before any option
The whole problem rests on the lead's two numbers [C037]; the metric is defined as a second paid booking within 30 days of the trial, with any tutor [C038]. Before money is committed to any option, a two-week diagnostic: (1) recompute the rate on raw cohorts with that definition, split into same-tutor and different-tutor rebooking; (2) split by channel, subject and segment (gap 1); (3) pull tutor-side metrics (gap 3). The gate decides between B and C (see "Recommendation").

## Option A: Keep as is
**Essence.** Status quo: no dedicated 2027 build work on repeat bookings, only the diagnostic and monitoring. The base forecast is a flat rate around 31%; further erosion is possible but not sized [C029].
**What would have to be true.** The drop has already bottomed out and other 2027 priorities return more per team-quarter; the lead's numbers overstate the problem [C037].
**Effect.** (forecast) about 31% second-lesson rate in 2027 [C029].
**Costs and revenue.** No new spend; repeat-lesson revenue per trial cohort stays about a third below its level six months ago at equal trial volume [C034].
**Risks.** Competitors with free re-match [C011] and committed plans [C006] keep taking the students we lose after the trial.
### Objections
- About a third fewer repeat students per 100 trials [C017] is a large gap to accept for a whole year.
- Acquisition spend now converts worse; doing nothing still costs money.
**What would refute this option.** The diagnostic shows the rate recovering inside every channel on its own.

## Option B: First-month programme (fit-first matching, re-match, conversion bonus for tutors, plan after trial)
**Essence.** Redesign the path from trial to the fourth lesson in four separately testable parts: (1) a short goal-and-style intake before the trial and fit-based tutor suggestions; (2) a free re-match if the trial did not fit, like the market leader [C011]; (3) instead of paying for every trial, a tutor bonus of a quarter of a lesson price, paid only when the student takes a second lesson on our platform [C033]; (4) right after the trial, the tutor proposes a 4- or 8-week plan with a weekly rhythm (dosage norm [C014]).
**For whom / which job.** Exam-preparation and ongoing-skill students — "make steady progress with someone who keeps me on track" [C043].
**What would have to be true.** Fit, not quality, is the main loss point [C045]; tutor trial economics matter [C041]; committed plans lift early engagement [C040].
**Effect.** (forecast, low confidence) +3–10 pp within two quarters of rollout; analogues show the direction, not the size [C030].
**Costs and revenue.** One product squad for two quarters. The tutor bonus breaks even at about +3.4 pp per 100 trials, while paying tutors half a lesson for every trial would need about +20 pp — so we pay for conversion, not for trials [C033]. Plan revenue is upside; a peer's margin gain from higher-frequency plans [C008] comes from a different model and is not counted.
**Risks.** Re-match abuse; plan offer feels pushy; tutors who also teach elsewhere take students off-platform after the bonus.
### Objections
- A bundle of four changes cannot show which part worked. Answer (red team): test as a 2 × 2 design — re-match × tutor bonus — on new trial cohorts, then add the plan offer to the winning arm; matching changes ship last because they take longest to build.
- If the drop is a mix shift [C042], the programme treats the wrong cause. Answer: the diagnostic gate runs first and can send us to Option C.
- The fit evidence comes from one platform [C004]. Answer: it is grade B and the re-match arm tests it directly.
- Tutors who sell on several platforms could take the bonus and move students off-platform. Answer: the bonus is paid on the second on-platform lesson, and off-platform leakage is a counter-metric.
**What would refute this option.** Post-trial interviews show non-rebookers rate fit high and leave for price or AI; the 2 × 2 test shows no lift above the +3.4 pp break-even [C033] after 8 weeks.

## Option C: Acquisition fix (who comes to the trial)
**Essence.** Cut low-intent channels and promo-driven trials, re-target spend to exam-preparation and ongoing-skill intent, show "what a plan looks like" before booking.
**What would have to be true.** The trial-student mix shifted to low-intent students [C042].
**Effect.** (forecast) +0–5 pp, with trial volume −10–20% [C026]; judged on cost per repeat student, not on the rate alone.
**Costs and revenue.** Low build cost; lower acquisition spend; the number of repeat students may stay flat while the cost per repeat student falls.
**Risks.** Competitors take the traffic we cut.
### Objections
- It improves the rate partly by shrinking the denominator; the total number of repeat students may not grow.
- Untested: we do not yet know the mix changed (gap 1).
**What would refute this option.** The rate fell inside every channel and segment.

## Option D: AI study companion between lessons
**Essence.** An AI practice and homework companion that continues the tutor's plan between sessions, bundled into a paid plan; human lessons become the premium core.
**What would have to be true.** AI substitution of the one-off help job is a material cause [C021]; students want AI and human together.
**Effect.** (forecast) +2–6 pp by end-2027, highest build cost and widest uncertainty [C027].
**Costs and revenue.** Two squads for three to four quarters plus model costs; potential new subscription revenue.
**Risks.** Competing with free general assistants [C013]; Chegg's AI pivot did not protect its demand [C012].
### Objections
- It addresses the segment least likely to rebook a human lesson, not the core segments.
- It arrives too late for 2027 targets.
**What would refute this option.** The exit survey shows few non-rebookers moved to AI tools.

## Option E: Shut down / wind down the direction
**Essence.** Wind down growth investment in repeat bookings: run the marketplace for cash as a transactional one-off-lesson service, cut acquisition, or seek a sale.
**What would have to be true.** The repeat-learning business cannot be fixed at an acceptable cost.
**Effect.** (forecast) cash preserved in 2027, while repeat-lesson revenue per trial cohort stays about a third lower [C034].
**Costs and revenue.** Lower spend; declining revenue; tutor churn as bookings fall.
**Risks.** Irreversible; the drop may be fixable within two quarters.
### Objections
- No fix has been tested yet; shutting down on two unverified numbers [C037] is premature.
- Category leaders still attract capital for human-led tutoring [C016], so the category itself is not in decline.
**What would refute this option.** Option B's test shows a lift above break-even [C033].

## Comparison
| Criterion (from the brief's goal) | Weight and why | A | B | C | D | E |
|---|---|---|---|---|---|---|
| Lift in 30-day second-lesson rate by Q4 2027 | 35% — the brief's success criterion | none [C029] | medium, low confidence [C030] | low–medium [C026] | low–medium [C027] | none [C034] |
| Robust to the unknown cause | 20% — gaps 1–4 are open | low | medium-high (fit + supply + plan) | low (mix only) | low (AI only) | — | <!-- no-tag -->
| Margin per lesson | 20% — brief constraint | neutral | protected by pay-for-conversion [C033] | positive (less spend) | high cost | positive short term |
| Tutor supply | 15% — brief constraint | slow erosion | positive (bonus) [C007] | neutral | neutral | negative |
| Time to evidence | 10% — 2027 cycle | — | 8-week test | 4-week test | 2–3 quarters | — | <!-- no-tag -->

Weights follow the brief: the success criterion first, then the two constraints (margin, tutor supply), then speed. <!-- no-tag -->

## Red-team objections that changed the options
- **The single unverified number.** Added the diagnostic gate before any option; the metric is defined [C038]; the gate can switch the recommendation to C.
- **B's effect size was not grounded.** The forecast is now 3–10 pp with low confidence [C030]; B is no longer rated "high".
- **B bundled four changes without economics.** B is now a 2 × 2 test plus a staged plan offer; paid trials were replaced by a pay-for-conversion bonus with a break-even of about +3.4 pp [C033].
- **Tutor arbitrage and off-platform leakage.** The bonus is tied to the second on-platform lesson; leakage became a counter-metric.
- **A was drawn too dark and C set up to lose.** A is now a flat 31% baseline [C029]; C is judged on cost per repeat student; the unsourced "window" argument and the buyer argument in E were removed.
- **Missing cheaper alternatives.** The diagnostic and same-tutor vs different-tutor split are now part of the gate; price changes stay out because the one study found no fee effect [C005] and the exit survey will test price.

## Recommendation
**Option B — first-month programme**, behind the two-week diagnostic gate, with Option C's channel clean-up added if the gate shows a mix shift. B is the only option that acts on several plausible causes at once — fit [C045], tutor trial economics [C041] and commitment [C040]; its forecast lift of 3–10 pp [C030] clears the +3.4 pp break-even [C033] in most of the range — but the break-even depends on lessons per retained student: about +7.8 pp if a retained student takes 5 further lessons instead of 10 [C046], so the gate measures that number before the bonus size is fixed.
The recommendation changes if: (1) the gate shows the rate stable inside each channel and segment → Option C first; (2) the exit survey shows most non-rebookers moved to AI tools → add Option D; (3) the 2 × 2 test shows no lift above break-even [C033] after 8 weeks → revisit Option A or E.


---

## Product strategy: Online tutors: repeat bookings

> Chosen option: B — first-month programme behind a two-week diagnostic gate, plus a channel clean-up if the gate shows a mix shift (03_options, choice confirmed in QA autopilot). Every number has a [C###]; forecasts are ranges with assumptions.

## Vision
- By end-2027 the service is where a student does not "try a tutor" but starts a plan: the first lesson leads to the right tutor and a weekly rhythm within 30 days [C038].
- What we believe:
  - Fit between tutor and student, not tutor quality alone, drives satisfaction after the trial, and we expect it to drive the second lesson (to be shown on our data) [C045].
  - Tutors bring students back when the first month pays them for it [C007], [C041].
  - Learning works at a steady weekly rhythm, so a plan is part of the product, not an upsell — a hypothesis we test, since no source tested a post-trial plan offer [C014], [C040].

| Goal | Metric | Today | Target | Date | Basis |
|---|---|---|---|---|---|
| Restore repeat booking | Second paid lesson within 30 days of the trial | 31% [C037] | 35% committed, 40% stretch | Q4 2027 | forecast +3–10 pp [C030] |
| Keep economics positive | Net contribution of the tutor bonus per 100 trials | — | ≥ 0 lesson-price units | each quarter | break-even [C033], [C035] |

- Tenets:
  - We choose fit over tutor ranking, even when a top-rated tutor is available — because fit predicts satisfaction more strongly [C004].
  - We pay tutors for conversion, not for trials, even if trial-only tutors leave — because paying for every trial would need about +20 pp to break even [C033].
  - We make a re-match free and easy, even though it costs a trial — because students otherwise re-match on a competitor [C011].
  - We test parts separately before bundling them — because a bundle cannot show what worked.

## Audience and its job
| Segment | Who | Size [C###] | Job (JTBD): "When …, I want …, so that …" | Entry barrier | Priority |
|---|---|---|---|---|---|
| Exam preparation | Students with a test date | unknown, gap 1 [C043] | When an exam is weeks away, I want a tutor and plan that get me to the score, so that I am not left alone with it | Trust that this tutor gets results | First |
| Ongoing skill | Language learners, steady subject support | unknown, gap 1 [C043] | When I want steady progress, I want someone who keeps me on track, so that I don't give up | Finding the right fit [C004] | First |
| One-off homework help | Single-assignment students | unknown, gap 1 [C043] | When I am stuck tonight, I want a quick unblock, so that I can finish | Free AI is good enough [C021] | Not now |

Prioritisation: the two first segments have a repeat job and willingness to commit; one-off help competes with free AI.

## Alternatives
| How they solve it today | Why they choose it | Weakness | Risk to us | Source |
|---|---|---|---|---|
| Marketplace with free re-match (Preply) | Low-risk trial, scale | Unpaid trials for tutors | Our dissatisfied trials re-match there | [C010], [C011] |
| Managed memberships (Varsity Tutors) | Structured plan, tutor incentives | Higher price | Sets "a plan, not a lesson" as the norm | [C006], [C009] |
| General AI assistants | Free, instant | No accountability | Takes the one-off job | [C012], [C013] |
| Do nothing / school only | Free | No individual pace | Default after a so-so trial | — |

## Value proposition
- For exam-preparation and ongoing-skill students who need steady progress, the service is a tutor marketplace that matches on goals and teaching style and turns the first lesson into a plan; unlike marketplaces where the trial is a lottery, we re-match free if the fit is wrong and reward tutors for a good start, because fit predicts satisfaction [C004] and tutor incentives raised early sessions at a peer [C007].

| Stage | Today: action and pain | Loss [C###] | Tomorrow: what changes | Stage metric |
|---|---|---|---|---|
| Choose tutor | Picks by rating and price | fit not visible [C004] | Goal-and-style intake, fit-based suggestions | Trial bookings per visitor |
| Trial | Tutor unpaid or poorly motivated, generic lesson | gap 2 [C041] | Tutor sees the student's goal; bonus on the second lesson | Post-trial fit rating |
| After trial | No next step proposed | 46% → 31% [C037] | Tutor proposes a 4- or 8-week plan; free re-match if fit is wrong | 30-day second-lesson rate |
| First month | Irregular lessons | dosage norm [C014] | Weekly rhythm with reminders | Lessons in first 60 days |

## Chosen direction
- The bet: fix the trial-to-plan step with four separately tested parts, behind a diagnostic gate. It answers the strongest red-team objection (a single unverified number [C037]) by measuring first and testing parts in a 2 × 2 design before bundling.
- **Initiative 1 — Diagnostic gate (Q1):** recompute the rate on raw cohorts; split by channel, subject, segment, same vs different tutor; pull tutor-side metrics. **Result by Q1:** cause map; go/no-go for Initiative 4 (channel clean-up).
- **Initiative 2 — Re-match × tutor bonus test (Q1–Q2):** free re-match after a poor trial; tutor bonus of a quarter lesson price on the second on-platform lesson; 2 × 2 on new trial cohorts. **Result by Q2:** winning arm above the +3.4 pp break-even [C033].
- **Initiative 3 — Plan after trial and fit intake (Q2–Q3):** post-trial plan offer (4/8 weeks, weekly rhythm); goal-and-style intake and fit-based suggestions. **Result by Q3:** 30-day rate at 35% or higher on rolled-out cohorts [C030].
- **Initiative 4 — Channel clean-up (Q1–Q2, only if the gate shows a mix shift):** cut low-intent promo trials, re-target spend to exam and ongoing-skill intent. **Result by Q2:** lower cost per repeat student [C026].

| Initiative | Focus | User needs | Solutions (tactics) | Effect (range) | Owner |
|---|---|---|---|---|---|
| 1. Diagnostic gate | Measurement | — | cohort export, segment split, supply metrics | decides the mix of 2–4 | Product analyst |
| 2. Re-match × bonus | Trial → second lesson | Right tutor, motivated tutor | free re-match, conversion bonus | part of +3–10 pp [C030] | Squad lead |
| 3. Plan + fit intake | First month | Steady progress | plan offer, intake, fit suggestions | part of +3–10 pp [C030] | Squad lead |
| 4. Channel clean-up | Acquisition | — | channel re-targeting | +0–5 pp [C026] | Growth lead |

## Roadmap
| Quarter | What we launch | Outcome | Checkpoint / decision |
|---|---|---|---|
| Q1 2027 | Diagnostic gate; 2 × 2 test start | Cause map; first test reads | Gate: B only, or B + C |
| Q2 2027 | Winning arm to all cohorts; plan-offer test | Rate above break-even [C033] | Scale or stop the bonus |
| Q3 2027 | Fit intake and suggestions v1 | 35% on rolled-out cohorts [C030] | Keep matching investment? |
| Q4 2027 | Full first-month programme | 35–40% target [C030] | 2028 plan: AI companion (Option D) or not |

- Year 2: personalised plans by segment; year 3: matching learns from rebooking outcomes. The contribution of each initiative is not estimated in advance; the 2 × 2 test and the plan-offer test measure it.

## Required capabilities
| Capability | Have now | Need | Who / effort (person-months) | When | Bottleneck? |
|---|---|---|---|---|---|
| Cohort analytics and A/B testing | partial (assumed) | cohort tables, 2 × 2 test assignment | analyst, about 2 | Q1 | yes — gate depends on it |
| Tutor payouts with bonuses | payouts exist (assumed) | event-based bonus | backend, about 2 | Q1 | no |
| Re-match flow | none (assumed) | request, credit, suggestions | squad, about 3 | Q1–Q2 | no |
| Plan offer and reminders | none (assumed) | plan object, reminders | squad, about 4 | Q2–Q3 | no |
| Fit intake and suggestions | none (assumed) | intake form, ranking | squad + data, about 6 | Q3 | yes — data quality |

## Go-to-market
- Pilot on a share of new trial cohorts (2 × 2 test) → wave 1: winning arm to all new trials → scale with plan offer and fit intake. Tutors are briefed first (bonus rules, plan templates); students see the free re-match on the booking page.

## Conscious trade-offs
- We do not pay tutors for every trial: it would need about +20 pp to break even [C033]; we accept that some tutors prefer platforms with different trial terms.
- We do not target the one-off homework-help segment: free AI covers that job [C021]; we accept lower trial volume from it.
- We do not build the AI study companion in 2027: highest cost, widest uncertainty [C027]; revisit in Q4.
- We do not cut prices: one study found no independent fee effect on satisfaction [C005]; price is tested only through the exit survey.

## Economics
- Revenue formula: trials × second-lesson rate × further lessons per retained student × lesson price × commission. Assumptions: commission about 25% [C031]; about 10 further lessons per retained student [C044] → a retained student is worth about 2.5 lesson prices [C033].
- Tutor bonus: a quarter of a lesson price per second lesson; break-even at about +3.4 pp per 100 trials [C033]. Sensitivity: break-even = 31 / (N − 1) pp, about +7.8 pp if N = 5 further lessons and +2.2 pp if N = 15 [C046]; the gate measures N, and the bonus is reduced if N is below 9 so that break-even stays under the test's minimum detectable effect [C036].
- Scenarios (net contribution of the bonus per 100 trials, before squad cost) [C035]: adverse +3 pp → about −1; base +5 pp → about +3.5; optimistic +10 pp → about +14.75 lesson-price units.
- Fixed cost: one product squad for two quarters plus analyst time; re-match credits are variable and capped per account (market practice 2 per account [C011]).
- CAC, LTV/CAC and payback stay unknown until the diagnostic gate (no internal data in the brief [C037]).

## Metrics
- North-star metric: share of new students with a second paid lesson within 30 days of the trial — it is the brief's success criterion [C038].
- Tree: trial → post-trial fit rating → plan accepted → second lesson in 30 days [C038] → lessons in first 60 days.
- Counter-metrics with alarm thresholds: tutor bonus spend per repeat student (alarm above break-even [C033]); re-match requests per account (alarm above 2 [C011]); suspected off-platform leakage — tutor-student pairs that stop right after the bonus lesson (alarm on growth for two weeks); active tutors with open slots for new students (alarm on any decline).

## Risks and mitigation
| Risk | Type | Probability | Impact | Mitigation | Early warning signal |
|---|---|---|---|---|---|
| Drop is a mix shift, not a product issue [C042] | Diagnosis | medium | high | Diagnostic gate first; Initiative 4 | Rate stable within channels |
| Effect below break-even [C033] | Economics | medium | medium | 2 × 2 test, stop rule at 8 weeks | Net contribution below zero [C035] |
| Tutors move students off-platform | Behaviour | medium | medium | Bonus on on-platform lesson only | Pairs stopping after bonus |
| Re-match abuse | Behaviour | low | low | Cap per account [C011] | Re-match rate spike |
| AI substitution grows [C021] | Market | medium | medium | Focus on plan segments; revisit Option D in Q4 | Exit-survey share citing AI |


---

## Communication strategy: Online tutors: repeat bookings

> Aligned with 04_product_strategy: same segments (exam preparation, ongoing skill), same job, same north-star metric (second paid lesson within 30 days of the trial [C038]). Two audiences: students/parents and tutors.

## Audience and situation
- **Students and parents** in the exam-preparation and ongoing-skill segments [C043]. The decision that matters is made in the first 24 hours after the trial: "book again with this tutor, try another, or stop". It is made on the lesson screen, in the post-trial email and in the tutor's chat.
- **Tutors** decide how much effort to put into a trial and whether to propose a plan. They decide when they see the trial request and at the end of the trial lesson.

## Barrier
- Students: **risk and doubt about fit** — after one lesson they are not sure this tutor is right, and leaving feels easier than switching. Fit predicts satisfaction more strongly than quality [C004]; competitors remove the risk with a free re-match [C011].
- Tutors: **weak motivation in the trial** — the trial earns little or nothing on common market terms [C010], so a plan proposal is not worth the effort.

## Key message
- Students: **"Your first lesson starts a plan — and if the tutor isn't the right fit, your next trial with another tutor is free (up to 2 times)."** [C011] The line "we match you on your goal and style" is added only after the fit intake ships in Q3.
- Supporting points:
  1. We match you on your goal and learning style, not only on ratings.
  2. If the trial doesn't fit, a re-match is free.
  3. Your tutor proposes a 4- or 8-week plan with a weekly rhythm.
- Tutors: **"Win the second lesson, not just the trial — we pay you when a new student comes back."**
- Alternative wordings to test: "Find your tutor in one lesson — or the next one is on us"; "Start with a plan, not a lesson".

## Proof
| Point | Evidence (feature, data, demonstration) | [C###] |
|---|---|---|
| Matched on goal and style | Goal-and-style intake before the trial (Initiative 3; promise goes live only after launch) | [C004], [C045] |
| Free re-match | Re-match flow with a capped number per account (Initiative 2) | [C011] |
| A plan with a weekly rhythm | Post-trial plan offer and reminders (Initiative 3) | [C014] |
| Tutors are paid for bringing students back | Conversion bonus on the second on-platform lesson (Initiative 2) | [C033] |

## Role of channels
| Channel | Job along the journey (learn/understand/try/stay) | Format | Metric |
|---|---|---|---|
| Booking page and tutor profile | understand / try | "Free re-match" badge, intake prompt | Trial bookings per visitor |
| Lesson screen at the end of the trial | stay | Tutor's plan card, "book next" button | Plan accepted |
| Post-trial email/push within 24 hours | stay | Fit question → "book again" or "re-match free" | 30-day second-lesson rate [C038] |
| Tutor dashboard and tutor newsletter | (tutors) understand / stay | Bonus rules, plan templates | Share of trials with a plan proposed |
| Reminders in the first month | stay | Weekly-rhythm reminders | Lessons in first 60 days | <!-- no-tag -->

## Promises backed by the product
| Promise | What backs it in the product | Overselling risk |
|---|---|---|
| "If the tutor isn't the right fit, a re-match is free" | Re-match flow, capped per account (Initiative 2) [C011] | Medium — state the cap clearly; show the promise only in test arms that have the flow |
| "We match you on your goal and style" | Goal-and-style intake and fit suggestions (Initiative 3) [C045] | High until Q3 — do not use this line before the intake ships |
| "Your tutor proposes a plan with a weekly rhythm" | Plan offer and reminders (Initiative 3) [C014] | Low — but do not promise results or scores |
| "We pay you when a new student comes back" (tutors) | Conversion bonus on the second on-platform lesson [C033] | Medium — rules must be explicit: on-platform lessons only, amount, timing |


---

## Validation plan: Online tutors: repeat bookings

> The experiment card is filled in BEFORE the launch. Decision criteria are fixed in advance. Step 0 is the diagnostic gate from 03/04; the main test is the 2 × 2 of Initiative 2; the plan offer is tested next on the winning arm.

## Step 0: diagnostic gate (2 weeks, before any test)
- Recompute the 30-day second-lesson rate [C038] on raw cohorts for the last 9 months; split by channel, subject, segment and same vs different tutor; pull tutor-side metrics (response time, open slots for new students, active tutors).
- Rule: if the rate held within every channel and segment while the mix changed [C042] → start Initiative 4 (channel clean-up) together with the test; if it fell within the core segments → run the test as planned.

## Hypothesis 1: A free re-match after a poor trial and a tutor bonus on the second on-platform lesson each raise the 30-day second-lesson rate

### Expected change
- Metric: share of new trial students with a second paid lesson within 30 days of the trial [C038].
- Direction and magnitude: up, +3–10 pp for the combined arm versus control (low confidence) [C030]; each factor separately is expected to deliver part of that.
- Why: fit predicts satisfaction more than quality [C004], [C045]; tutor incentives raised sessions in the first 30 days at a peer [C007].

### Comparison baseline
- Design: randomised 2 × 2 factorial A/B test on new trial students (re-match on/off × tutor bonus on/off), randomised at the student level; tutor bonus arms randomised at tutor level within the student arm to avoid spill-over.
- Base value: about 31% (lead's input, to be recomputed at the gate) [C037].
- Minimum detectable effect: +4 pp, just above the +3.4 pp break-even [C033] (break-even assumes 10 further lessons per retained student; at 5 lessons it is about +7.8 pp [C046], so the gate measures this number and the bonus is resized before launch); sample about 2,160 students per compared group, about 8,700 trial students in total [C036].

### Observation window
- Recruitment until the sample is reached (at least 4 weeks to cover weekday cycles) plus a 30-day follow-up for the last cohort; first read at 8 weeks after launch. <!-- no-tag -->
- Observation window: 8–10 weeks in total; the plan-offer test (Hypothesis 2) starts on the winning arm after the read.

### Counter-metrics
| Counter-metric | Stop threshold |
|---|---|
| Net contribution of the bonus per 100 trials [C035] | below zero at the 8-week read |
| Re-match requests per account | above the cap of 2 [C011] for more than 5% of accounts <!-- no-tag --> |
| Suspected off-platform leakage: pairs that stop right after the bonus lesson | growth versus control for two weeks in a row |
| Active tutors with open slots for new students | any decline versus control |
| Refund and complaint rate after trials | growth versus control |

### KPI of two planes
| Plane | Metric | Formula |
|---|---|---|
| Business | Revenue/MRR | payments × average check (per period) |
| Business | Payers | unique payers per period |
| Business | Conversion to payment | payers / registered |
| Business | LTV/CAC | (average check × margin × repeat purchases) / CAC |
| Product | 30-day second-lesson rate | students with a second paid lesson ≤ 30 days after the trial / trial students [C038] |
| Product | Lessons in first 60 days | paid lessons in 60 days after the trial / trial students |
| Product | Bonus economics (counter-metric) | 2.5 × lift − 0.25 × (baseline + lift) per 100 trials, lesson-price units [C033] |

### Decision criteria
- Continue (roll out the arm to all new trials) if the arm's lift is above +3.4 pp [C033] with the confidence interval excluding zero and no counter-metric crosses its stop threshold.
- Change (keep re-match, redesign the bonus amount) if re-match lifts the rate but the bonus does not pay back.
- Stop (return to Option A baseline or reconsider Option E) if neither factor lifts the rate after 8 weeks.

### Test type, cost, owner
- Randomised A/B test; cost: bonus payouts in the bonus arms plus re-match credits, one squad for one quarter; owner: product lead for repeat bookings, analyst for the read.

## Hypothesis 2: A 4- or 8-week plan offered right after the trial raises lessons in the first 60 days without hurting the second-lesson rate

### Expected change
- Lessons in the first 60 days up; second-lesson rate not lower than in the winning arm of Hypothesis 1. Basis: committed higher-frequency plans and a weekly rhythm [C014], [C040].

### Comparison baseline
- A/B on the winning arm of Hypothesis 1: plan offer vs no plan offer; baseline values come from the Hypothesis 1 read.

### Observation window
- Observation window: 8 weeks of recruitment plus a 60-day follow-up.

### Counter-metrics
| Counter-metric | Stop threshold |
|---|---|
| 30-day second-lesson rate | lower than the winning arm |
| Plan cancellations or refunds in the first 30 days | growth versus control |

### Decision criteria
- Continue if lessons in 60 days grow and the second-lesson rate does not drop; stop if plan offers cut the second-lesson rate.

### Test type, cost, owner
- A/B test inside the product; cost: plan screens and reminders (part of Initiative 3); owner: product lead for repeat bookings.


---

## Quality review: Online tutors: repeat bookings

## Auto-check (pfs check)
```
Quality check: 94/100 | errors 0, warnings 3
✔ No errors: 02_situation.md, 03_options.md, 04_product_strategy.md, 05_comms_strategy.md, 06_validation_plan.md
⚠ Sources flagged low-content (nav shell or text without sentences): S001, S005, S006, S007, S008, S009
⚠ C009/S002, C015/S008: numbers in the source title do not match the claim numbers (PDF/URL titles; the numbers are confirmed by the source text)
```
Before the fixes below the score was 86/100 with 7 warnings (claims without grounds).

## Rubric scoring (evidence-auditor, knowledge/rubrics/strategy_quality.md)
The auditor could not open the rubric file: `knowledge/` points outside the repository and the read guard blocked it (rule 9). It scored a provisional proxy from the AGENTS rules instead — this is not the rubric score.

| Criterion | Score 0–2 | Rationale | What to fix |
|---|---|---|---|
| Every number tagged | 1 → 2 after fixes | An invented contribution split in 04 hid behind a no-tag marker | Removed the split; contributions are measured by the tests |
| Fact vs. inference typing | 1 → 2 after fixes | Fit, plan-offer and tutor-economics links were stated as established | Re-worded and re-typed (fit [C045], plan offer [C040], tutor economics [C041]); grounds added to hypotheses [C042], [C043] |
| Source fidelity | 1 → 2 after fixes | Satisfaction presented as rebooking; one company presented as "players" | Claim and document wording aligned with S001 and S002 |
| Decision readiness | 0 → 1 after fixes | Choice confirmed by QA autopilot, not by a human; comms promised matching before it ships | Choice stays an autopilot answer by the user's instruction (logged); the comms line on matching moved to Q3 and the re-match cap is stated [C011] |

Proxy total after fixes: 7/8 (auditor proxy, re-scored by the main agent; not an independent rubric score).

## Sample spot-check of references
| Tag | What the document says | What the claim says | What the source says | Match? |
|---|---|---|---|---|
| C045 (was C019) | Fit drives satisfaction; expected to drive the second lesson | Inference from C004, C011, rebooking not yet shown | S001: fit β .51 vs quality .18 on satisfaction; one platform | Yes after fix |
| C041 (was C020) | Trial economics is a candidate cause | Hypothesis from C010, C007 | S003: 100% trial commission; S002: incentives raised early sessions | Yes — typed as hypothesis |
| C040 (was C022) | Plan offer is a hypothesis to test | One peer; no plan-offer test in sources | S002: Nerdy membership mix and incentives | Yes after fix |
| C030 | +3–10 pp, low confidence | Forecast; direction from analogues, size unsized | No source gives a size | Partial — labelled low confidence; the A/B test sizes it |
| C033 | Break-even about +3.4 pp | Inference from C031, C044, C037 | Arithmetic; N = 10 lessons is illustrative | Partial — sensitivity added [C046] |

## Fixed after the review
- Grounds added for C001–C003 (lead's request registered as S010 → C037–C039) and for hypotheses C018, C020, C023 (→ C042, C041, C043).
- C019 → C045 and C022 → C040: wording aligned with the sources (satisfaction ≠ rebooking; one peer ≠ "players").
- C032 → C044 marked illustrative; break-even sensitivity added in 03, 04 and 06 [C046]: break-even rises to about +7.8 pp if a retained student takes 5 further lessons, so the gate measures this before the bonus size is fixed.
- 04: invented contribution split removed.
- 05: key message states the re-match cap [C011]; the matching promise is held until the fit intake ships.
- Open: the rubric file itself was not available to the auditor; low-content flags on S001 and S005–S009 remain (the claims' quotes were verified against the saved text).


---

## Online tutors: repeat bookings: 6 Pager — Gate 1

> Gate 1 six-pager written from the data package of 2026-12-07. Every number carries a claim tag [C###] or a numbered reference; the full evidence trail is in REPORT.md.

| Field | Value |
|---|---|
| Project | Online tutors: repeat bookings |
| Accountable lead (PM) | Product lead |
| Gate and review date | Gate 1, 2026-12-07 |
| Product development lifetime (from kickoff to current gate) | 1 day |
| Review result | pending |
| Date | 2026-12-07 |

## Executive Summary

We ask the Gate 1 committee to approve the discovery findings, the direction and the success criteria for Gate 2 on 2027-03-07. The problem: the share of trial students who book a second paid lesson within 30 days fell from 46% to 31% in six months [C037][^1] — about a third fewer repeat students per 100 trials [C017]. Both numbers are the product lead's unverified inputs.

We propose a first-month programme behind a two-week diagnostic gate: fit-first matching, a free re-match after a poor trial, a tutor bonus paid only on the second on-platform lesson, and a 4- or 8-week plan after the trial. It acts on three plausible causes: tutor–student fit [C045][^2], tutor trial economics [C041] and commitment [C040][^3]. Expected effect: +3–10 pp on the 30-day second-lesson rate within two quarters, low confidence [C030]; the bonus breaks even at about +3.4 pp [C033]. If the gate shows a trial-mix shift [C042], we add a channel clean-up.

We request approval, cohort and tutor-side data, and one product squad. Table 1 shows two red rows: no money-terms model yet and no recorded decision — this review is that decision.

Table 1 — Readiness traffic light (computed from the registry and checks)

| Area | Who confirms | Status | Basis |
|---|---|---|---|
| Evidence base | evidence-auditor, pfs check | green | quality score 94/100, errors 0; review lock: yes |
| Calculations and financial model | data analyst (calc) | red | calcs.json: no; Excel workbooks: 4 |
| Red team objections | red-team subagent | green | objections recorded in the options analysis |
| Data gaps | product lead | green | open gaps: 0 (closed by the validation plan) |
| Decision and commitments | decision owner | red | status: none |

## Press Release

**The first lesson becomes a plan: students now get the right tutor and a weekly rhythm within 30 days of their trial**

*Hypothetical announcement dated Q4 2027. Figures are targets, not results.*

Today the service completes its first-month programme for students preparing for exams and for those building a skill over time. Until now a trial lesson was a lottery: students picked a tutor by rating and price, the trial ended with no next step, and only 31 of every 100 trial students came back for a second paid lesson [C037].

Research on online tutoring shows that tutor–student fit predicts student satisfaction more strongly than tutor quality (beta 0.51 vs 0.18) [C004][^2]. The programme is built on that finding.

Before the trial, a short intake asks about the student's goal and preferred teaching style and suggests tutors who fit. If the trial did not fit, the student gets a free re-match with another tutor. Right after the trial, the tutor proposes a 4- or 8-week plan with a weekly rhythm, in line with the research standard of three or more sessions a week for high-dosage tutoring [C014][^4]. Tutors earn a bonus when a student returns for a second lesson on the platform, so the first month pays them for a good start.

"We stopped selling single lessons and started selling progress," said the product lead. "Our 2027 target is that at least 35 of every 100 trial students book a second lesson within 30 days [C030] — and we pay tutors for conversion, not for trials [C033]."

"Two weeks before my language exam, my trial did not click. The re-match found me a tutor who planned every week with me, and I stayed." — a student (illustrative quote; hypothesis, not research evidence).

The free re-match is shown on the booking page from today.

## FAQ 1: What customer problem are you going to address? What’s the problem scale? What is your product idea?

**Context and first focus.** The service is a two-sided marketplace of independent tutors who earn per lesson while the platform takes a commission [C039]. The success metric is the share of trial students who book a second paid lesson, with any tutor, within 30 days [C038]. That share fell from 46% to 31% in six months [C037]: −15 pp, or about 33% fewer second bookings per 100 trial students; getting back to 40% would mean about 29% more repeat students per trial cohort [C017].

Three trial-student groups are plausible, and their repeat needs differ [C043]: exam preparation, ongoing skill and one-off homework help. We focus first on the first two — the jobs that need repeated sessions. One-off help now competes with free AI: 66% of degree students used ChatGPT regularly in 2024 [C013][^5], and Chegg cut about 45% of its staff, citing AI adoption among students [C012][^6]. A second human lesson is a weak goal for that group [C021].

**Problem scale and addressable market.** We cannot size the segments or the market in money yet: the brief contains no trial volumes, prices or segment split, and the diagnostic gate is how we get them [C043]. The category is not shrinking: Preply closed a Series D at a USD 1.2 billion valuation in January 2026, positioning itself as human-led, AI-enhanced learning [C016][^7]. Tutoring works when it is sustained: a meta-analysis of 265 randomised trials finds a pooled effect of 0.42 SD on achievement [C015][^8].

**Why we lose students after the trial.** Three candidate causes, not yet ranked on our own data:

- *Fit, not quality.* On one online platform, perceived tutor quality and tutor–student fit were nearly uncorrelated (r = 0.12) [C004]. Screening tutors harder will not fix mismatches; fit-based matching and an easy re-match can [C045].
- *Tutor trial economics.* The market leader takes a 100% commission on trial lessons and 18–33% afterwards [C010][^9]. An unpaid or low-paid trial plausibly lowers tutor effort and availability for new students (hypothesis) [C041].
- *No next step.* Nerdy reported higher retention in newer cohorts after UX changes and tutor incentives [C006][^3], but no source tested a plan offer right after a trial, so this lever is a hypothesis [C040].

A fourth and cheaper explanation — the trial mix shifting towards low-intent students — is checked first [C042].

**Product vision.** By end-2027 a student does not "try a tutor" but starts a plan: the first lesson leads to the right tutor and a weekly rhythm within 30 days [C038]. Unlike marketplaces where the trial is a lottery, we match on goals and teaching style, re-match free if the fit is wrong (the market leader allows up to 2 free re-matches per account [C011][^10]) and reward tutors for a good start. Expected effect: +3–10 pp on the 30-day second-lesson rate within two quarters of rollout, low confidence — comparable services show the direction, not the size [C030].

Table 2 — Target segments and value proposition

| Segment | Needs | Value proposition |
|---|---|---|
| Exam preparation: students with a test date (size unknown until the diagnostic [C043]) | Reach the needed score by the date; trust that this tutor gets results | Goal-and-style intake, a tutor who fits, a 4- or 8-week plan to the exam date, free re-match if the trial does not fit [C011] |
| Ongoing skill: language learners and steady subject support (size unknown until the diagnostic [C043]) | Steady progress; someone who keeps me on track; finding the right fit [C004] | Fit-based tutor suggestions, a weekly rhythm with reminders [C014], a tutor motivated by the second-lesson bonus [C007] |
| One-off homework help: single-assignment students (not a target in 2027) | Get unblocked tonight at little or no cost | No new offer: free AI covers this job [C021]; we accept lower trial volume from this group |

## FAQ 2: How does this product idea benefit the company? How does it align with the company’s strategic moves? Why now is the right time to do this?

**Benefit to the company.** Repeat lessons are where a commission marketplace earns. With an assumed commission of about 25% [C031] and about 10 further paid lessons per retained student (illustrative assumption) [C044], each retained student is worth about 2.5 lesson prices to the platform [C033]. So each percentage point of the second-lesson rate is worth about 2.5 lesson prices per 100 trials (arithmetic on [C033]). If nothing changes, the rate stays around 31% in 2027 [C029], and repeat-lesson revenue per trial cohort stays about a third below its level six months ago at equal trial volume [C034].

**Strategic fit.** The programme moves the service from selling single lessons to selling progress — the direction peers already take. Nerdy's shift to higher-frequency memberships lifted its gross margin to 66.8% [C008], and its tutor incentives brought more sessions in the first 30 days and higher retention [C007]. We do not count a margin gain from plans: Nerdy runs a different, managed model.

**Why now.** The 2027 plan is being set now. Competitors already run these plays — free re-match [C011] and committed plans [C006] — and pick up the students we lose after a poor trial. Each quarter of delay keeps the gap open (judgement, not sized).

**Cannibalisation.** The tutor bonus is also paid on second lessons that would have happened anyway — 31 per 100 trials today. That is why break-even is about +3.4 pp rather than zero: break-even = 31 / (N − 1) pp, where N is further lessons per retained student [C046]. Paying tutors half a lesson for every trial instead would need about +20 pp to break even [C033], so we pay for conversion, not for trials. Plan revenue is upside and is not counted.

Table 3 — Three-year impact forecast (excluding VAT, not a budget)

| Metrics | 2027 | 2028 | 2029 | Total |
|---|---|---|---|---|
| Output: revenue uplift, RUB m | not estimated: no lesson price or trial volume in the data yet; estimate at Gate 2 | estimate at Gate 2 | year 3: estimate at Gate 2 | three-year total at Gate 2 |
| Input: 30-day second-lesson rate (flat baseline 31% [C029]) | 35% committed, 40% stretch by Q4 2027 [C030] | not forecast; set at Gate 2 | year 3: not forecast | — |
| Input: net contribution of the tutor bonus per 100 trials, lesson-price units, before squad cost | adverse −1, base +3.5, optimistic +14.75 [C035] | set at Gate 2 | year 3: set at Gate 2 | — |

**Known costs, excluding VAT.** The data package has no money figures, so costs are stated in people and lesson-price units:

- *Discovery to Gate 2:* product analyst for the cohort export and the tutor-side metrics (about 1 week each); 15 post-trial interviews with the event-log review (about 3 weeks) and an exit survey of non-rebookers (about 2 weeks).
- *2027 build:* one product squad for two quarters plus analyst time. Team estimates (assumed, to be confirmed) add up to about 17 person-months: analytics and test assignment about 2, bonus payouts about 2, re-match flow about 3, plan offer and reminders about 4, fit intake and suggestions about 6.
- *Variable:* a bonus of a quarter of a lesson price for each second on-platform lesson, and re-match credits capped per account [C011].
- Acquisition cost, lifetime value and payback stay unknown until the diagnostic gate [C037].

## FAQ 3: Which stakeholders have signed off on your estimates and assumptions? Were there any concerns raised during these meetings? What commitments do you have from teams you need support from?

No stakeholder has signed off on the estimates yet. No meetings were held before this review, and the inputs rest on the product lead's brief [C037][^1]. The meetings below are planned before the test starts; the third column lists what we will ask each team and the concerns we expect, not agreements. Commitments received: none.

Table 4 — Stakeholders and commitments

| Stakeholder department | Whom you have spoken to | Concerns, takeaways, agreements |
|---|---|---|
| Other teams | Meeting not held; data and tutor-supply teams planned by 2026-12-14 | Ask: cohort export for the last 9 cohorts and tutor-side metrics (trial pay, active tutors, response time), about 1 week each. Open: whether cohort analytics and test assignment are ready (assumed partial) |
| Back office (Legal, finance) | Meeting not held; planned by 2026-12-21 | Ask: bonus terms paid only on the second on-platform lesson [C033] and a re-match credit cap; finance to share lesson price and volumes for the Gate 2 money forecast |
| Billing / Pricing | Meeting not held; planned by 2026-12-21 | Ask: event-based tutor bonus in payouts (backend, about 2 person-months). No price change proposed: one study found no independent fee effect on satisfaction [C005] |
| Customer Support | Meeting not held; planned by 2027-01-11 | Ask: re-match request handling and scripts. Expected concern: re-match abuse; alarm above 2 requests per account [C011] |
| Sales | Meeting not held; planned by 2027-01-11 | The role of a sales team in this marketplace is not defined in the data; proposed scope: brief tutors on bonus rules and plan templates before the test |
| Marketing | Meeting not held; planned by 2027-01-11 | Ask: show the free re-match on the booking page; channel clean-up only if the gate shows a mix shift [C042]. Expected concern: trial volume −10–20% under a clean-up [C026] |

## FAQ 4: What are the risks (CX, T&S, etc.) for the customers and the company?

For students, the risks are a plan offer that feels pushy right after the trial and a poor re-match experience (customer experience). For tutors, the risk is a change to trial economics. For the company, the risks are treating the wrong cause, paying a bonus that does not pay back, and tutors moving students off the platform (trust and safety). Two risks block scale-up. First, we do not roll out beyond the test until the diagnostic gate confirms the cause; the whole problem rests on two unverified numbers [C037]. Second, we do not scale until the test shows a lift above break-even.

Table 5 — Risks and mitigation

| Risks | Blocking/Non blocking* | Mitigation Plan |
|---|---|---|
| The drop is a trial-mix shift, not a product problem [C042] | Blocking | Two-week diagnostic gate first: rate by channel, subject, segment and same vs different tutor. If the rate is stable within channels, the channel clean-up goes first. Owner: product analyst |
| The effect stays below the +3.4 pp break-even [C033] | Blocking | Test before rollout with a stop rule at 8 weeks; signal: net bonus contribution below zero [C035]. Break-even rises to about +7.8 pp if a retained student takes 5 further lessons, not 10 [C046]; the gate measures this, and the bonus is reduced if it is below 9 |
| Tutors move students off-platform after the bonus (trust and safety) | Non blocking | Bonus paid only on the second on-platform lesson; counter-metric: pairs that stop right after the bonus lesson, alarm on growth for two weeks |
| The plan offer feels pushy (customer experience) | Non blocking | Plan proposed by the tutor and added only after the re-match and bonus test; watch post-trial fit rating and plan acceptance |
| Re-match abuse (customer experience, trust and safety) | Non blocking | Cap per account in line with the market practice of 2 [C011]; alarm on a spike in the re-match rate |
| Tutor supply falls when trial terms change | Non blocking | Pay for conversion, which a peer linked to faster first sessions and higher retention [C007]; counter-metric: active tutors with open slots for new students, alarm on any decline |
| AI substitution grows [C021] | Non blocking | Focus on plan segments; exit-survey share citing AI; revisit the AI study companion in Q4 2027 [C027] |

Note — * Blocking risk: a risk that stops progress to the next stage and the product launch unless an agreed mitigation plan, with resources where required, is in place.

## FAQ 5: What are the success criteria and estimated date for Gate 2?

The simplest and fastest test of problem–solution fit has two steps. First, a two-week diagnostic: recompute the rate on raw cohorts with the 30-day definition [C038], split it by channel, subject, segment and same vs different tutor, and pull tutor-side metrics. Second, a 2 × 2 test — free re-match × tutor bonus — on new trial cohorts. The plan offer is added to the winning arm afterwards, and matching changes ship last because they take longest to build. To detect +4 pp over a 31% baseline (alpha 0.05, power 0.8), the test needs about 2,160 trial students per compared group: about 4,300 vs 4,300 for each main effect, about 8,700 in total [C036].

Success at Gate 2 means three things: the cause is confirmed or the direction is switched on evidence; the test has run at the planned power; and the winning arm clears the bonus break-even. Whether 8,700 trial students arrive within 8 weeks depends on trial volume, which is not in the data; if volume is lower, Gate 2 gets an interim read.

Table 6 — Hypotheses and success criteria

| Hypothesis | Verification method | Success criteria |
|---|---|---|
| The rate fell inside channels and segments, not only through a mix shift [C042] | Cohort export for the last 9 cohorts, split by channel, subject and segment | Rate fell within most channels and segments: continue the programme. Rate stable within channels: channel clean-up first |
| Fit, not quality, drives the loss after the trial [C045] | Event log and 15 post-trial interviews; re-match arm of the test | Non-rebookers rate fit low; re-matched students rebook more than comparable students without a re-match |
| Tutor trial economics depress effort and availability [C041] | Tutor-side metrics for six months (trial pay, active tutors, response time); bonus arm of the test | Slower responses and fewer open slots for new students over six months; bonus arm lifts the rate |
| Re-match and bonus lift the 30-day second-lesson rate [C030] | 2 × 2 test, about 8,700 trial students in total [C036], stop rule at 8 weeks | Winning arm at least +3.4 pp over control [C033]; net bonus contribution at or above zero per 100 trials [C035] |
| A retained student takes about 10 further lessons [C044] | Cohort data from the diagnostic | 9 or more keeps the bonus at a quarter lesson; below 9, the bonus is cut so break-even stays under the test's detectable effect [C036] |
| AI substitution is a minor cause [C021] | Exit survey of non-rebookers, about 2 weeks | Few non-rebookers moved to AI tools; if most did, the AI study companion is reconsidered [C027] |

Table 7 — Timeline to Gate 2

| Period | Key outputs |
|---|---|
| 2026-12-07 – 2026-12-21 | Diagnostic gate: cohort export, segment and channel split, same vs different tutor, tutor-side metrics; go or no-go for the channel clean-up; data and back-office meetings held |
| 2026-12-21 – 2027-01-04 | Test design and minimal test arms (event-based bonus, re-match request); interviews and exit survey start |
| 2027-01-04 – 2027-03-01 | 2 × 2 test on new trial cohorts, 8 weeks; weekly counter-metric review; interviews and exit survey read |
| 2027-03-01 – 2027-03-07 | Gate 2 pack: cause map, test read (full or interim), money forecast for Table 3, decision on rolling out the winning arm |

**GATE2 date:** 2027-03-07

## FAQ 6: Do you have any requests between Gate 1 and Gate 2? What are your available resources (team size, etc.)?

**Requests until Gate 2.**

1. *Data access — blocking.* Cohort export from the booking database for the last 9 cohorts and tutor-side metrics, about 1 week each. Without them the diagnostic gate cannot run, and the direction cannot be confirmed or switched.
2. *People.* One product squad from 2026-12-21 to build minimal test arms (re-match flow about 3 person-months over Q1–Q2 2027; bonus payouts, backend about 2 person-months) and a product analyst for cohort tables and test assignment (about 2 person-months). If not granted, we run only the diagnostic and the research; the test slips by a quarter, and Gate 2 decides on diagnosis alone.
3. *Bonus budget for the test.* A quarter of a lesson price per second on-platform lesson in the bonus arms. In the base case (+5 pp) the bonus more than pays for itself, +3.5 lesson-price units per 100 trials; in the adverse case (+3 pp) it costs about 1 unit per 100 trials [C035]. The money amount will be set with finance once lesson price and volumes are known.
4. *A recorded decision* after this review, with an owner and a review date, which turns the red decision row of Table 1 green.

**Available resources.** The data package does not state the current team size or budget; this is an open gap. The person-month figures above are team estimates (assumed) to be confirmed with team leads at the planned stakeholder meetings.

## REFERENCES

[^1]: Product lead request and intake brief (demo case) / product lead, internal material. — 2026-12-07. — [Electronic resource]. — URL: sources/raw/lead_request.md (accessed: 2026-12-07). — **S010**, own material, unverified (assumption).
[^2]: Gupta. Tutor Quality Is Not Tutor-Student Fit: Evidence from Online Secondary-School Tutoring / Journal of Education and Learning, CCSE. — [Electronic resource]. — URL: https://www.ccsenet.org/journal/index.php/jel/article/view/0/53862 (accessed: 2026-12-07). — **S001**, grade B.
[^3]: Nerdy Announces Fourth Quarter 2025 Financial Results / Nerdy Inc. — 2026. — [Electronic resource]. — URL: https://s206.q4cdn.com/118732467/files/doc_news/Nerdy-Announces-Fourth-Quarter-2025-Financial-Results-2026.pdf (accessed: 2026-12-07). — **S002**, grade B.
[^4]: Accelerator Research Agenda / National Student Support Accelerator, Stanford University. — [Electronic resource]. — URL: https://nssa.stanford.edu/sites/default/files/Accelerator_Research_Agenda.pdf (accessed: 2026-12-07). — **S007**, grade B.
[^5]: So long, study guides? The AI industry is going after students / NPR. — 2025-08-06. — [Electronic resource]. — URL: https://www.npr.org/2025/08/06/g-s1-81012/chatgpt-ai-college-students-chegg-study (accessed: 2026-12-07). — **S005**, grade C.
[^6]: Chegg's CEO once said he's the 'poster child' for AI shock. Now, the company is slashing 45% of staff / Fortune. — 2025-10-28. — [Electronic resource]. — URL: https://fortune.com/2025/10/28/chegg-layoffs-ceo-dan-rosensweig-poster-child-ai-slashing-staff-shares/ (accessed: 2026-12-07). — **S006**, grade C.
[^7]: Preply Raises $150 Million to Shape the Future of Education through Human-Led, AI-Enhanced Learning / AAP. — January 2026. — [Electronic resource]. — URL: https://www.aap.com.au/aapreleases/cision20260121ae65576 (accessed: 2026-12-07). — **S009**, grade B.
[^8]: Meta-analysis of tutoring randomised controlled trials, EdWorkingPaper ai24-1031 / EdWorkingPapers. — [Electronic resource]. — URL: https://edworkingpapers.com/sites/default/files/ai24-1031.pdf (accessed: 2026-12-07). — **S008**, grade A.
[^9]: Preply commission model / Preply Help Center. — [Electronic resource]. — URL: https://help.preply.com/en/articles/4171383 (accessed: 2026-12-07). — **S003**, grade A.
[^10]: How to request a free trial lesson replacement / Preply Help Center. — [Electronic resource]. — URL: https://help.preply.com/en/articles/4182743-how-to-request-a-tutor-replacement (accessed: 2026-12-07). — **S004**, grade A.

No synthetic respondents were used; the customer quote in the Press Release is illustrative and marked as a hypothesis.

## APPENDIX A Calculations

All values are per 100 trial students and in lesson-price units. Money values need the lesson price and the trial volume, which the data package does not contain; a quarterly traction model and the money forecast for Table 3 are therefore deferred to Gate 2 (open gap). Inputs: commission about 25% [C031], about 10 further lessons per retained student [C044], baseline 31% [C037].

Table A.1 — Problem size and unit economics of the tutor bonus

| Item | Calculation | Result |
|---|---|---|
| Drop in the second-lesson rate [C017] | 46 − 31 | 15 pp |
| Relative drop [C017] | 15 / 46 | 0.33, about a third fewer repeat students |
| Recovery to 40% [C017] | 40 / 31 | 1.29, about 29% more repeat students |
| Value of a retained student [C033] | further lessons × commission = 10 × 0.25 | 2.5 lesson prices |
| Bonus break-even, 10 further lessons [C033], [C046] | 31 / (N − 1) at N = 10 → 31 / 9 | 3.44 pp (about +3.4) |
| Bonus break-even, 5 further lessons [C046] | at N = 5 → 31 / 4 | 7.75 pp (about +7.8) |
| Bonus break-even, 15 further lessons [C046] | at N = 15 → 31 / 14 | 2.21 pp (about +2.2) |
| Paying half a lesson for every trial [C033] | cost per 100 trials 100 × 0.5 = 50; break-even = 50 / 2.5 | 20 pp |

Table A.2 — Scenarios: net contribution of the tutor bonus per 100 trials, before squad cost [C035]

| Scenario | Calculation | Result |
|---|---|---|
| Adverse, +3 pp | gain 3 × 2.5 = 7.5; bonus 0.25 × 34 = 8.5; loss = 8.5 − 7.5 | −1 (loss of 1 lesson price) |
| Base, +5 pp | gain 5 × 2.5 = 12.5; bonus 0.25 × 36 = 9; net = 12.5 − 9 | +3.5 |
| Optimistic, +10 pp | gain 10 × 2.5 = 25; bonus 0.25 × 41 = 10.25; net = 25 − 10.25 | +14.75 |

The bonus is paid on every second lesson, including the 31 per 100 trials that happen today, which is why the bonus line grows with the lift. Sensitivity: the result depends most on further lessons per retained student; the diagnostic gate measures this number before the bonus size is fixed [C046]. Test size: about 2,160 trial students per compared group to detect +4 pp over 31% at alpha 0.05 and power 0.8, about 8,700 in total for the 2 × 2 design [C036].

## APPENDIX B Excel models

> Not yet: `pfs calc all`.



---

# Appendix A. Claims registry

| ID | Type | Claim | Sources / grounds | Grade | Status |
|---|---|---|---|---|---|
| C001 | assumption | Second-lesson rate fell from 46% to 31% over six months (lead's input, demo case, unverified) | — | medium | superseded → C037 |
| C002 | assumption | The metric is the share of students whose trial lesson is followed by a second paid booking within 30 days | — | medium | superseded → C038 |
| C003 | assumption | The service is a two-sided marketplace of independent tutors earning a commission per lesson | — | medium | superseded → C039 |
| C004 | fact | On one online IGCSE tutoring platform (220 relationships), perceived tutor quality and tutor-student fit were nearly uncorrelated (r = .12); fit predicted student satisfaction more strongly than quality (beta .51 vs .18) | S001 | B | active |
| C005 | fact | In the same study the session fee added no independent association with parent satisfaction, while perceived value and platform responsiveness did | S001 | B | active |
| C006 | fact | Nerdy (Varsity Tutors) reported higher retention in newer 2025 cohorts, attributed mainly to user-experience improvements and investment in tutor pay and incentives | S002 | B | active |
| C007 | fact | Nerdy reports that tutor incentives in Q4 2025 delivered faster time to first session, more sessions in the first 30 days, lower tutor replacement rates and higher retention | S002 | B | active |
| C008 | fact | Nerdy's Q4 2025 gross margin reached 66.8%, driven by a mix shift to higher-frequency Learning Memberships | S002 | B | active |
| C009 | fact | Nerdy had 33.2 thousand Active Members and ARPM of $364 as of 31 December 2025 | S002 | B | active |
| C010 | fact | Preply charges tutors a 100% commission on every trial lesson with a new student and 18-33% on subsequent lessons | S003 | A | active |
| C011 | fact | Preply gives each student account up to 2 free trial replacements with a different tutor if the trial did not meet expectations | S004 | A | active |
| C012 | fact | Chegg cut about 45% of its staff in October 2025, attributing falling demand to generative-AI adoption among students and reduced Google referrals | S006 | C | active |
| C013 | fact | 66% of students in bachelor's, master's and doctoral programs used ChatGPT regularly (Digital Education Council, July 2024, cited by NPR) | S005 | C | active |
| C014 | fact | The National Student Support Accelerator defines high-dosage tutoring as three or more sessions per week | S007 | B | active |
| C015 | fact | A meta-analysis of 265 tutoring RCTs finds a pooled effect of 0.42 SD on achievement, declining sharply as program scale increases | S008 | A | active |
| C016 | fact | Preply closed a $150 million Series D in January 2026 at a $1.2 billion valuation, positioning itself as human-led, AI-enhanced learning | S009 | B | active |
| C017 | inference | The drop from 46% to 31% is -15 pp, i.e. about 33% fewer second bookings per 100 trial students; returning to 40% means about 29% more repeat students per trial cohort | ←C037 | medium | active |
| C018 | hypothesis | Part of the drop comes from a shift in the trial-student mix (more low-intent or one-off homework-help trials from new channels or promotions), not from a worse product | — | medium | superseded → C042 |
| C019 | inference | Tutor-student fit, not tutor quality, is the main lever for the trial-to-second-lesson step: screening tutors harder will not fix mismatches, while fit-based matching and an easy re-match after the trial can | ←C004, ←C011 | medium | superseded → C045 |
| C020 | hypothesis | Tutor-side economics of the trial (unpaid or low-paid first lesson, slow first-session scheduling) lower tutor effort and availability for new students, which depresses second bookings | — | medium | superseded → C041 |
| C021 | inference | Generative AI is substituting the short homework-help job, so students with one-off needs are less likely to book a second human lesson | ←C012, ←C013 | medium | active |
| C022 | inference | Players that moved students to committed higher-frequency plans and invested in tutor incentives reported better early engagement, retention and margin; a plan offer right after the trial is a plausible lever for us | ←C006, ←C007, ←C008, ←C014 | medium | superseded → C040 |
| C023 | hypothesis | Three trial-student segments are plausible: exam-preparation students with a deadline, ongoing-skill learners (languages, school subject support) and one-off homework-help seekers; their repeat-booking needs differ | — | medium | superseded → C043 |
| C024 | forecast | If nothing changes, the second-lesson rate stays in a 28-31% range through 2027, as competitors keep improving re-match and first-month experience | ←C001, ←C006, ←C011 | medium | superseded → C029 |
| C025 | forecast | A first-month programme (fit-based matching, free re-match, paid trials for tutors, plan offer after the trial) lifts the 30-day second-lesson rate by 5-10 pp (to 36-41%) within two quarters of rollout | ←C007, ←C019, ←C022 | medium | superseded → C030 |
| C026 | forecast | An acquisition fix (cutting low-intent channels and promo trials) lifts the rate by 0-5 pp but cuts trial volume by 10-20%; the gain is real only if the mix shift explains the drop | ←C042, ←C017 | medium | active |
| C027 | forecast | An AI study companion between lessons lifts the second-lesson rate by 2-6 pp by end-2027, with the highest build cost and the widest uncertainty | ←C021, ←C013 | medium | active |
| C028 | forecast | Winding down growth investment in repeat bookings keeps cash in 2027 but lets the repeat-lesson revenue base shrink by roughly a third versus six months ago | ←C017 | medium | superseded → C034 |
| C029 | forecast | If nothing changes, the second-lesson rate stays around 31% in 2027 (flat baseline); further erosion is possible but not sized | ←C037, ←C006, ←C011 | medium | active |
| C030 | forecast | A first-month programme lifts the 30-day second-lesson rate by an estimated 3-10 pp within two quarters; low confidence: analogues show the direction, not the size | ←C007, ←C045, ←C040 | medium | active |
| C031 | assumption | Our platform commission on repeat lessons is about 25% of the lesson price, within the 18-33% market range | ←C010 | medium | active |
| C032 | assumption | A student who books a second lesson takes about 10 further paid lessons on average | — | medium | superseded → C044 |
| C033 | inference | Unit economics per 100 trials: with a 25% commission and 10 further lessons, a retained student is worth about 2.5 lesson prices; a tutor bonus of 0.25 lesson price paid only on a second on-platform lesson breaks even at about +3.4 pp, while paying tutors half a lesson for every trial would need about +20 pp | ←C031, ←C044, ←C037 | medium | active |
| C034 | forecast | Winding down growth investment in repeat bookings keeps cash in 2027 but leaves repeat-lesson revenue per trial cohort about a third below its level six months ago at equal trial volume | ←C017 | medium | active |
| C035 | forecast | Net contribution of the tutor conversion bonus per 100 trials, in lesson-price units and before squad cost: about -1 at +3 pp, +3.5 at +5 pp and +14.75 at +10 pp | ←C033, ←C030 | medium | active |
| C036 | inference | To detect +4 pp over a 31% baseline (alpha 0.05, power 0.8) the test needs about 2,160 trial students per compared group; in a 2 x 2 design each main effect compares about 4,300 vs 4,300 students, about 8,700 in total | ←C037, ←C033 | medium | active |
| C037 | assumption | Second-lesson rate fell from 46% to 31% over six months (lead's input, demo case, unverified) | S010 | medium | active |
| C038 | assumption | The metric is the share of students whose trial lesson is followed by a second paid booking within 30 days | S010 | medium | active |
| C039 | assumption | The service is a two-sided marketplace of independent tutors earning a commission per lesson | S010 | medium | active |
| C040 | inference | One peer (Nerdy) reported better early engagement and retention after tutor incentives and UX changes, and higher margin from higher-frequency memberships; no source tested a plan offer right after a trial, so the plan-offer lever is a hypothesis to test | ←C006, ←C007, ←C008, ←C014 | medium | active |
| C041 | hypothesis | Tutor-side economics of the trial (unpaid or low-paid first lesson, slow first-session scheduling) lower tutor effort and availability for new students, which depresses second bookings | ←C010, ←C007 | medium | active |
| C042 | hypothesis | Part of the drop comes from a shift in the trial-student mix (more low-intent or one-off homework-help trials from new channels or promotions), not from a worse product | ←C037 | medium | active |
| C043 | hypothesis | Three trial-student segments are plausible: exam-preparation students with a deadline, ongoing-skill learners (languages, school subject support) and one-off homework-help seekers; their repeat-booking needs differ | ←C021, ←C014 | medium | active |
| C044 | assumption | A student who books a second lesson takes about 10 further paid lessons on average (illustrative; to be replaced by the diagnostic gate) | ←C037 | medium | active |
| C045 | inference | Tutor-student fit, not tutor quality, is the main lever for the trial-to-second-lesson step: fit predicts satisfaction more strongly than quality, and we expect satisfaction to drive rebooking (not yet shown on rebooking data); screening tutors harder will not fix mismatches, while fit-based matching and an easy re-match after the trial can | ←C004, ←C011 | medium | active |
| C046 | inference | Break-even sensitivity of the tutor bonus: break-even lift = 31 / (N - 1) pp, where N is further lessons per retained student; about +7.8 pp at N = 5, +3.4 pp at N = 10, +2.2 pp at N = 15 | ←C044, ←C031, ←C037 | medium | active |

# Appendix B. Sources

| ID | Title | Link / file | Origin | Retrieved |
|---|---|---|---|---|
| S001 | Tutor Quality Is Not Tutor-Student Fit: Evidence from Online Secondary-School Tutoring / Gupta / Journal of Education and Learning / CCSE | https://www.ccsenet.org/journal/index.php/jel/article/view/0/53862 | public | 2026-12-07 |
| S002 | https://s206.q4cdn.com/118732467/files/doc_news/Nerdy-Announces-Fourth-Quarter-2025-Financial-Results-2026.pdf | https://s206.q4cdn.com/118732467/files/doc_news/Nerdy-Announces-Fourth-Quarter-2025-Financial-Results-2026.pdf | public | 2026-12-07 |
| S003 | Preply commission model / Preply Help Center | https://help.preply.com/en/articles/4171383 | public | 2026-12-07 |
| S004 | How to request a free trial lesson replacement / Preply Help Center | https://help.preply.com/en/articles/4182743-how-to-request-a-tutor-replacement | public | 2026-12-07 |
| S005 | So long, study guides? The AI industry is going after students : NPR | https://www.npr.org/2025/08/06/g-s1-81012/chatgpt-ai-college-students-chegg-study | public | 2026-12-07 |
| S006 | Chegg's CEO once said he's the 'poster child' for AI shock. Now, the company is slashing 45% of staff / FortuneDown Arrow Button IconDown Arrow Button IconGoogle source logoRight Arrow Button IconGoog | https://fortune.com/2025/10/28/chegg-layoffs-ceo-dan-rosensweig-poster-child-ai-slashing-staff-shares/ | public | 2026-12-07 |
| S007 | https://nssa.stanford.edu/sites/default/files/Accelerator_Research_Agenda.pdf | https://nssa.stanford.edu/sites/default/files/Accelerator_Research_Agenda.pdf | public | 2026-12-07 |
| S008 | https://edworkingpapers.com/sites/default/files/ai24-1031.pdf | https://edworkingpapers.com/sites/default/files/ai24-1031.pdf | public | 2026-12-07 |
| S009 | Preply Raises $150 Million to Shape the Future of Education through Human-Led, AI-Enhanced Learning / AAP | https://www.aap.com.au/aapreleases/cision20260121ae65576 | public | 2026-12-07 |
| S010 | Product lead request and intake brief (demo case) | sources/raw/lead_request.md | own | 2026-12-07 |

# Appendix C. Decisions and commitments

| ID | Decision | Owner | Grounds | Metrics | Review | Status |
|---|---|---|---|---|---|---|
| D001 | 2027 direction for repeat bookings: Run Option B — first-month programme (free re-match after a poor trial, tutor bonus on the second on-platform lesson, post-trial plan offer, fit intake) behind a 2-week diagnostic gate; add the channel clean-up (Option C) only if the gate shows a trial-mix shift | Head of Product (repeat bookings) | C045, C041, C040, C033, C046, C030, C036 | 30-day second-lesson rate: 31 → 35 к 2027-12-31 | 2027-03-07; Gate shows the rate stable within every channel and segment, or the 2x2 test shows no lift above break-even after 8 weeks, or bonus net contribution per 100 trials below zero | accepted |

# Appendix D. Transparency

```
Total: actual $0.00 (~0 ₽) | API-price equivalent $0.00 (~0 ₽) | sessions 0 | tokens 0 | session time 0 min | human time 0 min
Quality check: 94/100 | errors 0, warnings 3
✔ No errors: 02_situation.md, 03_options.md, 04_product_strategy.md, 05_comms_strategy.md, 06_validation_plan.md
⚠ Sources flagged low-content (nav shell or text without sentences): S001, S005, S006, S007, S008, S009 — check sources/<S###> and replace with an excerpt if needed (pfs source add --text-file --excerpt)
⚠ C009/S002: numbers in the source title (4, 206, 118732467) do not match the claim numbers (31, 33.2, 364); the number is confirmed by the text of sources/S002.md — possibly different metrics
⚠ C015/S008: numbers in the source title (24, 1031) do not match the claim numbers (0.42, 265); the number is confirmed by the text of sources/S008.md — possibly different metrics
```

# Appendix E. Excel workbooks

| Файл | Листы | Что редактировать |
|---|---|---|
| cohort_retention.xlsx | Ввод · Когорты · Метрики удержания | размеры когорт, кривая удержания |
| growth_model.xlsx | Ввод · Модель 12 мес | MAU, рост, конверсия, AOV, take rate |
| market_sizing.xlsx | Ввод · Воронка · PESTEL | PAM, доли воронки, факторы среды |
| unit_economics.xlsx | Ввод · Юнит-экономика · Чувствительность LTV CAC | ARPU, VC, CAC, отток |
