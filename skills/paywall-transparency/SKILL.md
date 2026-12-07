---
name: paywall-transparency
description: >-
  Codifies the transparency-wins pattern, where explicit pre-paywall screens raise trial-to-paid conversion. Use when designing or auditing in-app paywalls, trial flows, or subscription onboarding.
allowed-tools:
  - Read
  - Edit
  - Grep
metadata:
  docs-verified: "2026-09-28"
---

# Paywall Transparency

## Principle

Founders fear that reminding users about charge dates causes cancellations.
Opposite is true - users who want to cancel will cancel regardless. Users
who trust you convert at much higher rates.

## When to invoke

- New paywall or trial flow.
- A/B testing trial-start or trial-end variants.
- Conversion-rate drop in subscription apps.

## The 2 screens

1. **"Here's exactly what you get"** - concrete feature list with checkmarks,
   ≤7 items, plain language.
2. **"Here's exactly when you'll be charged"** - trial timeline: today free
   → reminder 2 days before charge → charge with localized price.

## Implementation checklist

- [ ] Trial-start screen lists features in plain language.
- [ ] Charge timeline visible BEFORE the App Store / web checkout modal.
- [ ] The charge row of the trial timeline names the amount and the date ("$79.99 a year, on Apr 23"), and matches the trial line under the button (see the one-screen item below).
      An annotated teardown video (X post, 2026-11-13, screens undated, single source) marks two live paywalls as failing this.
      One timeline row says only "you'll be charged the subscription amount" with the price elsewhere on the plan card, and one trial button has no price line under it.
      Check your own timeline with the plan card hidden, since a user may read only the timeline.
      Apple's Auto-renewable Subscriptions page already requires the "Full renewal price, shown clearly and prominently" (see the anti-patterns below), so this is a layout check and not a new rule.
- [ ] Reminder push/email scheduled 48h before charge.
- [ ] If the paywall offers a "remind me before renewal" switch, its default and the notification permission state must match the promise.
      One teardown video (X post, 2026-11-13, single source) shows a live paywall whose reminder switch is off by default, with a line saying notifications are off in Settings, and recommends it on by default.
      A switch that is off means no reminder is scheduled, so the timeline's reminder row is then not true for most users.
      Default it on only if you can deliver it: ask for notification permission before the paywall, and keep a reminder email as the fallback when permission is denied (inference).
      A reminder that is a push also needs the opt-in consent language from the push rule in [Paywall conversion flow](../paywall-conversion-flow/SKILL.md) (Guideline 4.5.4, read 2026-10-25), because a renewal reminder is a service message but a promotion in the same push is not (inference, not an Apple statement).
- [ ] A win-back offer states the price after the offer ends, the billing period and the renewal date.
      A retention message shown at cancellation names no price, discount or free period in its header or body (Apple's examples are "$9.99", "50% off" and "one month free"), and App Review rejects it if it does.
      Put the discount or free period in the retention offer that Apple shows to eligible subscribers (App Store Connect Help, read 2026-11-21).
- [ ] On a one-screen paywall, the trial line under the plan states the length, the charge with its period and the reminder ("7 days, then €29.99 a year. We remind you 2 days before."), and the reminder is actually scheduled.
- [ ] If the user picks the reminder lead time, ask on a screen before the paywall, and the paywall timeline shows the chosen day.
      Seen in one gym app recording (X post, 2026-10-23), with no notification prompt shown and no effect on conversion or cancellations reported.
- [ ] Settings → "Manage subscription" deep-link is one tap.
- [ ] The account or settings page states the current plan, when it ends, whether it renews and who bills it.
      One planner (walked on a device, 2026-10-30) shows the trial's end date followed by "then renews", and "Your trial is billed through Apple. Manage or cancel it in Apple Subscriptions." with a one-tap button, and during free days granted outside the store it says "There's nothing to pay, and nothing can charge you at the end."
- [ ] Localized prices per storefront.

## Anti-patterns

- Hiding price until last screen.
- "Free trial" without showing duration.
- Charge happens silently with no pre-notice.
- Bait-and-switch pricing, meaning a price or trial shown on the paywall that differs from what checkout charges.
  Apple Developer Program License Agreement (ADPLA) Section 3.2 bans "bait-and-switch pricing", and the Developer Code of Conduct in Guideline 5.6 bans tricking users into unwanted purchases or raising prices "in a tricky manner".
  Neither text names paywalls, so applying them here is a reading of the rules.
  Guideline 5.6 says the developer account will be terminated for conduct that breaks the Code.
- A crossed-out reference price or a "SAVE x%" badge whose comparison the screen does not state.
  Apple's subscriptions page says a savings figure compared with weekly or monthly plans should be "displayed in a subordinate position and size" to the billed amount, and Guideline 2.3.1(a) lists "promoting a false price" as grounds for removal (Apple pages, read 2026-10-25).
  Example from one X thread (single report): "SAVE 88%" on a $39.99 yearly plan beside a $6.99 weekly plan.
  The weekly price over 52 weeks is $363.48 and the true saving is 89.0%, while 88% matches a 48-week year, so the badge uses an unstated period (arithmetic).
  A reply shows a lifetime plan at $39.99 with a struck-through $363.48, which is 52 weeks of the weekly plan, a price no plan on that screen charges as a single amount.
  Two paywalls from one author (X article, 2026-04-18, screens read) compute the struck-through yearly price as the weekly price times 365 divided by 7, which is 52.14 weeks.
  $5.99 gives $312.34 with "SAVE 90%" (true saving 90.4%) and $6.99 gives $364.48 with "SAVE 89%" (true saving 89.0%).
  The badge is then honest for a 365 day year, but no plan charges the struck price and the screen does not say what it compares with.
  Use 365/7 and not 52 weeks when you check such a badge, because 52 weeks gives $311.48 and $363.48 and a 1 dollar mismatch (arithmetic).
  State the comparison in words next to the figure, and compute it from the real billing period.
  One X article's mock paywall (2026-07-14, a made-up app) shows a yearly plan as a struck "$69.99", then "$34.99 per year", with "$1.35 /week" in the large figure.
  The billed $34.99 over 52 weeks is $0.67, and $1.35 is the struck $69.99 over 52 weeks (arithmetic from the image).
  The mock divides by 52, while the 365/7 rule above gives $1.34 and $0.67, so try both periods when you trace a breakdown back to its source.
  So the weekly figure describes a price that no plan on the screen charges, and it is twice the real weekly cost of the plan.
  Recompute every per-week or per-month breakdown from the billed amount and the real billing period, and check that no breakdown, badge or saving figure was derived from a struck-through price.
- A free trial switch on the paywall that changes which plan is selected.
  Superwall's post of 2026-06-03 says Apple does not allow "free trial toggles on paywalls" because a switch can silently swap the selected product (secondary source, which says it is not an official guideline and cites no Apple text).
  The App Review Guidelines text read on 2026-11-06 does not contain the word "toggle", but the last part of the page, which includes 5.6, was not read, so the absence is not proven.
  One reply on an X thread reports a paywall with a "Free trial enabled" switch being rejected (single report).
  Attach the trial to a plan card and name the price that follows it on the card and under the button, and do not add a switch.
  If the switch stays, describe the pair in the review notes and compare the rejection risk with the test value (inference).
- A low introductory price shown much larger on screen than the renewal price, on a plan that renews weekly.
  Apple's Guideline 5.6.4 names "excessive refund requests" among the signs of poor quality and says poor quality "may be a factor" in judging conduct under the Developer Code of Conduct, with no threshold (Apple guidelines, read 2026-10-24).
  It does not name intro offers, so reading it as a rule against this pattern is an inference.
  One reply in an X thread (single report) says Apple counts refund spikes against an account, which is stronger than the text.
  Guidelines 3.1.2, 5.6 and 5.6.4 set no size rule for an intro price against the renewal price.
  Apple's Auto-renewable Subscriptions page does require the "Full renewal price, shown clearly and prominently" on the sign-up screen.
  It also says "the amount that will be billed must be the most prominent pricing element in the layout" and that a breakdown price or a savings figure should be "displayed in a subordinate position and size" to the annual price (Apple page, read 2026-10-25).
  For a pay as you go intro offer the amount billed at purchase is the intro price, so the page does not settle the relative size of the two numbers (inference).
  A layout that makes the intro price the largest number and the renewal price small and grey rests only on the "Full renewal price, shown clearly and prominently" requirement, and a reviewer can read it either way (inference).
  One reply in an X thread (single report, 2026-10-24) predicts a flag for this exact layout, and another reports rejections "for way less" (single report).
  Keep the renewal price as legible as the introductory price and track refund rate per plan.
  A per-day or per-week breakdown computed from a discounted first term describes a price paid once, so compute it for the renewal as well.
  When the two differ, show the renewal figure in the same size and place as the intro breakdown (inference), while the billed amount stays the most prominent price.
  One web checkout showed "$1.19 a day" for a $107 first 90-day order and renewed at $130, about $1.44 a day (arithmetic on a video of one web checkout posted 2026-11-25, the live page showed other prices that day, no store rule claimed).
- A vendor's list of 101 paywall tests (Helium, X article, 2026-08-17) advises showing the yearly plan as a monthly price while writing the full annual price "the same size or larger", and keeping the price "one of the smallest components" on the page (items 60 and 64, unsourced).
  Apple's Auto-renewable Subscriptions page says the billed amount must be the most prominent pricing element and a breakdown price should be subordinate in position and size (read 2026-11-03), so "the same size" and "one of the smallest components" do not follow Apple's text.
  The article's own screenshot of a large "$9.58 / month" above a small "$114.99 per year, billed annually" shows the layout Apple's text discourages, and no outcome is shown for it.
  Show the per-month figure smaller than the billed annual price, and do not copy a competitor's paywall layout as proof that it passes review.

Do not treat another developer's "it passed review" as proof that a paywall is allowed.
One reply describes reviewers as inconsistent (X reply, 2026-10-24, single report), and a thread of 12 replies showed no Apple message or screenshot approving the layout in question.
One author's X article (2026-07-14, never edited) teaches a layout with a large per-week figure for the yearly plan beside a smaller billed yearly amount.
In that article's replies (2026-08-27 and 2026-09-04) the author says it "used to be accepted" and is "not approved any more", and five other developers report rejections or warnings for the same layout (single reports, no Apple message shown).
The author re-shared the article on 2026-11-09 with no correction.
A tutorial that shows a layout passing review is dated by the day it passed, so check the date of the approval and read Apple's text above, and do not take a still-circulating article as a current approval.
Apple's Guideline 5.6 says "repeated manipulative or misleading behavior" will lead to removal from the Apple Developer Program, so a passed review does not clear the layout (Apple guidelines, read 2026-10-25).
Judge a paywall against the Apple text in this file, and record the review outcome as one datapoint.

## Sources

- Steve P. Young, LinkedIn post: <https://www.linkedin.com/feed/update/urn:li:activity:7368447689010634755/>
- Emil Nilimaa, LinkedIn post: <https://www.linkedin.com/feed/update/urn:li:activity:7437905259609624576/>
- Apple App Review Guideline 3.1.2 (subscriptions and subscription information): <https://developer.apple.com/app-store/review/guidelines/#subscriptions>
- Apple Developer Code of Conduct (Guideline 5.6): <https://developer.apple.com/app-store/review/guidelines/#code-of-conduct>
- Apple Developer Program License Agreement, Section 3.2: <https://developer.apple.com/support/terms/apple-developer-program-license-agreement/>
- Google Play subscriptions policy (free trial disclosure and cancellation): <https://support.google.com/googleplay/android-developer/answer/9900533>
