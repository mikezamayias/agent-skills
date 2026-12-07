# Reddit launch

Read this before a Reddit post for an app in step 6 of SKILL.md.
Section 1 is the procedure; sections 2 to 9 are each subreddit's rules as last read, paraphrased, with URL and date; section 10 lists what is unverified; section 11 is the source post.
Rules change often, and r/iosapps and r/macapps both changed theirs several times in 2026, so re-read the live page before every post.
"Read" means the page was opened on that date; "secondary" means only a third-party copy could be read.
The general Reddit points (no site-wide ratio, spam, vote manipulation, fake personas) are in the Communities section of [distribution-channels.md](distribution-channels.md) and are not repeated here.

## Contents

1. Procedure
2. Reddit-wide spam signals and filters
3. r/iosapps
4. r/macapps
5. r/androidapps and r/droidappshowcase
6. r/ClaudeAI
7. r/apple
8. r/SideProject
9. Store links and measurement
10. Unverified
11. Source post: Kahei on r/iosapps

## 1. Procedure

The user writes and submits every post and comment themselves; the agent researches, checks, outlines, times and measures, and never posts, comments, votes or sends modmail.

1. **Facts.** App name, platforms, store links, price amounts, trial terms, any free mode, the date the app went live on each store, ratings count, public GitHub repo and stars, privacy policy, terms and a public identity page.
   Ask the user for their Reddit username, account age, total karma and whether their email is verified, or read them logged out from `reddit.com/user/<name>`.
   List a missing fact as missing; never fill it in.
2. **Live rules.** Re-read each target's rules and pinned mod posts today and record URL and date.
   Reddit answers plain HTTP clients with a 403, so read through a web fetch of `reddit.com/r/<sub>/about/` or `/wiki/index/`, whose page shows the sidebar rules, or ask the user to paste them.
   A subreddit whose rules cannot be read is unverified and gets no post.
3. **Eligibility.** Per target, check karma and account age, app age on the store, the trust or transparency path, saturated category, pricing flair, required format, post approval, the promo frequency window and any "free to try" rule.
   Mark each one main feed, megathread only, not allowed, or unverified, with the deciding rule.
4. **Honest price.** Name the model in the first lines and in the flair.
   For a hard paywall, say so plainly, then state exactly what can be tried for free (sample-data mode, a trial and its length, who is eligible) and the price after.
   Never call a hard-paywall app "free" or "free to try" when the only free path is a trial that starts a subscription, unless the rule or a moderator says that counts; where a subreddit requires "free to try", the user asks the mods by modmail first and keeps the answer.
   Codes go out only as a redemption link anyone can use, never for upvotes, comments or reviews, and never as a code list where a subreddit bans one (section 9 has Apple's current code types).
5. **Outline, not prose.** Give the user an outline and the facts, not paste-ready text, wherever AI-written posts are banned (r/iosapps) and by default elsewhere.
   Do not run `humanizer` to disguise AI text, because those rules are about who wrote it.
   Outline: a plain problem title with the subreddit's platform tag and no hype; "I'm the developer of X" first; the moment the problem bit them in two or three sentences; one real screenshot or short recording with names hidden; the required sections (for example Problem, Comparison with one or two named rivals, Pricing); price amounts and one official store link per platform; transparency links where the trust path needs them; one specific feedback question.
6. **Filter risk.** Verify the email; promote from one account only; build real, unrelated participation in the target subreddit over weeks, not the day before; keep self-promotion a small share of activity; link only official stores, your own site or GitHub, never a shortener; adapt each post and space subreddits out instead of cross-posting the same text.
   After posting, open the post and the profile in a logged-out private window.
   A missing post means a filter: modmail once and do not delete and repost; a missing profile means a possible site-wide flag: appeal at `reddit.com/appeals`.
7. **Timing.** Fixed windows first (r/apple: Sundays only).
   Otherwise pick a slot when the user can reply for three hours, and log it; no source read gives best hours, so any "best time" is a hypothesis.
8. **Comments.** Prepare notes, not replies, for price and why a subscription, what data leaves the device, named rivals, other platforms and refunds.
   The user answers themselves, discloses they are the developer in every comment that mentions the app, thanks criticism, does not argue with downvotes, and never promotes the app in another developer's post.
9. **Measurement, set up before posting.** One App Store campaign link (`ct`) per subreddit where query parameters are allowed; record the post URL, subreddit, local time and timezone, and score and comments at 1 hour, 24 hours and 7 days.
   Export daily first-time downloads, trials and paid starts for 14 days before and 7 after, and run `python3 scripts/reddit_uplift.py daily.csv --launch YYYY-MM-DD` for the baseline, launch-day multiple and cumulative excess.
   Judge a paid app on trials and paid starts, not downloads.

Hand back: the eligibility table with rule, URL and date; the facts with gaps; the price sentence; an outline per eligible subreddit with media and links; posting order and dates with the reason for each slot; comment notes; the measurement setup; and everything unverified.

## 2. Reddit-wide spam signals and filters

- Old self-promotion guidelines (page marked "no longer updated"): about 10% or less of posting should link to your own content; talk in comments beyond your own links; never ask for votes, even off Reddit; never hide your affiliation; no sockpuppets; check `reddit.com/domain/<your-domain>`.
  <https://www.reddit.com/wiki/selfpromotion/> (read 2026-11-23)
- Contributor Quality Score: every account gets one of five tiers from signals including past actions on the account, network and location signals, and account security such as email verification.
  Moderators can filter by it in AutoModerator.
  <https://support.reddithelp.com/hc/en-us/articles/19023371170196-What-is-the-Contributor-Quality-Score> (updated 2026-10-06, read 2026-11-23 via search extract)
- Reputation filter: an optional community setting that filters posts from likely spammers and unestablished accounts into the mod queue, based on the account, not the post text.
  Approved users are not filtered.
  <https://support.reddithelp.com/hc/en-us/articles/27441485903124-Reputation-filter> (updated 2026-10-06, read 2026-11-23 via search extract)
- "Shadowban": Reddit's help centre calls it being flagged for spam or inauthentic activity, when posts, comments, chats and profile do not show as expected.
  Appeal while logged in at the appeals page.
  <https://support.reddithelp.com/hc/en-us/articles/360045309012-My-account-was-flagged-for-spam-or-inauthentic-activity> (updated 2025-08-14, read 2026-11-23)
  The logged-out profile check is a community practice, not an official Reddit procedure (several third-party guides, read 2026-11-23).
- Moderator claims, not Reddit policy: r/macapps mods say AI-assisted comments trigger auto-removals through patterns such as em dashes, and that reposting the same text, an unverified email or multiple accounts also cause removals.
  <https://www.reddit.com/r/macapps/comments/1ryaeex/rmacapps_mods_went_too_far_whats_changing_phase_3/> (posted about March 2026, read 2026-11-23)

## 3. r/iosapps

Source: sidebar rules at <https://www.reddit.com/r/iosapps/wiki/index/> (read 2026-11-23), Phase 3 post <https://www.reddit.com/r/iosapps/comments/1xjj7fz/riosapps_moderation_update_phase_3_clearer_rules/> (about 30 Oct 2026, read 2026-11-23), App Shelf <https://www.reddit.com/r/iosapps/comments/1xjt21o/the_app_shelf_november_2026/> (read 2026-11-23).

- Main feed: account 300+ Reddit karma and 90+ days old, app on the App Store or TestFlight for 30+ days (Phase 3 calls the karma and age "experimental").
  Otherwise use the monthly App Shelf megathread.
- Plus ONE of: 20+ App Store ratings, an established GitHub account, a developer flair (mod discretion, 350+ community karma), or Transparency (privacy policy, terms of service and one public way to identify you).
- Saturated categories (to-dos, calendars, habit, notes, focus timers, budget, water/calorie/fitness, AI chat or wrapper apps, wallpapers, screen-time blockers) need 20+ ratings, GitHub or 50 community karma; Transparency alone is not enough.
- One main-feed promo post per developer every 30 days.
  A post removed only for formatting can be fixed and reposted within 48 hours.
- Always disclose you are the developer, in posts, comments and the megathread.
- Pricing flair (Free, Freemium, Subscription, Lifetime) and a PCP section: Problem, Comparison with 1-2 named competitors, Pricing with amounts and an App Store link.
- No AI-written posts; translation is fine; mods can grant an exception.
- App Store or TestFlight links only; no sideloads or link shorteners; no affiliate, referral or invite links.
- No codes, unlocks or giveaways in exchange for comments, upvotes, reviews or follows; share codes only as a redemption link anyone can use.
- No games.
- Top 3 App Shelf apps each month are invited to the main feed.
- Example of an accepted-format post (another developer, two months old): <https://www.reddit.com/r/iosapps/comments/1wn3kr7/ios_i_got_tired_of_typing_foreign_prices_into/> (read 2026-11-23).

## 4. r/macapps

Source: sidebar at <https://www.reddit.com/r/macapps/about/> (rules 3 to 7 read 2026-11-23); rules 1 and 2 are secondary, from <https://rankhog.com/subreddits/macapps> (checked by them 2026-11-20, read 2026-11-23).

- Rule 1 (secondary): search the sub first; choose pricing flair by what the core app requires, Lifetime over Subscription over Free; Free flair is not allowed if any paid option exists; open source titles start with [OS].
- Rule 2 (secondary): links only to the Mac App Store, your own website or GitHub; no file hosts, shorteners or redirects; no paid affiliate or referral links; plain source tags like `?ref=` are fine.
- One app post per developer per 30 days, counted from the last app post even if removed; updates count.
- Always disclose it is your app in comments; never promote yours in another developer's post; self-promotion in request threads needs 200+ karma and a 60+ day account.
- A second self-promo removal in 90 days means a 60-day promo break.
- Main feed: 200+ Reddit karma, 60+ day account, pricing flair, and labels Problem (one sentence), Comparison (two best rivals, not Apple's, where yours is better and where theirs is), Pricing (amounts and link), Trust (Mac App Store, dev flair, GitHub with 100+ stars or LinkedIn, or a website with notarized app, LinkedIn and privacy policy).
- Saturated categories: Mac App Store or dev flair only, unless top 3 in The App Pile; others go to The App Pile (one entry per developer per month).
- Every post needs the "read the rules" post approval step first: <https://www.reddit.com/r/macapps/comments/1smg62t/how_to_gain_post_approval_in_rmacapps_with_read/> (April 2026, read 2026-11-23 via search extract).
- A Black Friday / Cyber Monday megathread was pinned on 2026-11-23.

## 5. r/androidapps and r/droidappshowcase

- r/androidapps rule 3: no self-promotion, tester requests or app feedback posts; use r/droidappshowcase.
  Only official store links and GitHub; no APK links.
  <https://www.reddit.com/r/androidapps/wiki/index/> (sidebar, read 2026-11-23)
- r/droidappshowcase: one app post per week per account; posting template suggested; direct link from an approved domain; no code lists in comments; account 24+ hours old with 2+ karma and a verified email; testing requests go to r/droidapptesters.
  <https://www.reddit.com/r/droidappshowcase/about/> (read 2026-11-23)

## 6. r/ClaudeAI

Source: <https://www.reddit.com/r/ClaudeAI/about/> (read 2026-11-23); rule 2 secondary from <https://rankhog.com/subreddits/claudeai> (checked 2026-10-29).

- Rule 7: promoting a project or paid service is allowed if you built it with Claude or Claude Code or specifically for Claude; describe what was built, how Claude helped in detail, and what it does; the project must be free to try and say so (paid tiers OK); minimal promotional language; no referral links; no job requests.
  Feed posts need OP karma above 100.
- The mod post introducing rule 7 says a paywall before people can try the project is a no: <https://www.reddit.com/r/ClaudeAI/comments/1qe5wtt/rule_7_is_getting_a_glowup_less_spam_more_how_the/> (2026-01-16, read 2026-11-23 via search extract).
- Rule 4: performance, limits and bug reports go to the megathreads.
  Rule 9: use relevant flair.
  Rule 10: vote manipulation is a permanent ban and bots watch for it.
- Rule 2 (secondary): stay relevant to Claude and Claude Code.

## 7. r/apple

Source: <https://www.reddit.com/r/apple/wiki/rules/> (read 2026-11-23).

- Rule 9: developers may self-promote on Sundays only, as a self-post with information about the app; a bare link is not allowed.
- No more than 10% of posts and comments may be self-promotion, and you must be an active participant: at least 5 posts or comments in r/apple in the past month unrelated to your app, built up over time.
- Immediate ban for abuse: weekly promo posts, accounts dedicated to promotion, or not adding to discussion.
  No megathread; post as a self-post.
- Titles need at least four words; no all-caps or misleading titles.

## 8. r/SideProject

- No readable rules: the about page shows none (read 2026-11-23), and third-party trackers report an empty rules list (<https://www.subredditmarketing.com/subreddits/sideproject> checked 2026-11-07; <https://nicheward.com/communities/r-sideproject> verified 2026-11-12; both read 2026-11-23).
- Secondary only: the submit text asks link posts to use "[Project name] - [Short description]".
- Reddit-wide spam rules still apply.

## 9. Store links and measurement

- App Store campaign links: create in App Store Connect Analytics, Acquisition, Campaigns; `pt` is the account's provider token and stays the same, `ct` names the campaign (up to 30 characters).
  A first-time download within 24 hours of the click is attributed; metrics show only at 5 or more; the Campaigns tab appears only after the app has analytics data.
  <https://developer.apple.com/help/app-store-connect-analytics/acquisition/campaign-links/> (read 2026-11-23)
- Promo and offer codes: from 2026-03-26 App Store Connect no longer creates promo codes for in-app purchases; offer codes cover all in-app purchase types; promo codes still give free downloads of the app.
  <https://developer.apple.com/news/?id=gf6mgrs6> (2025-10-29, read 2026-11-23)

## 10. Unverified

- r/macapps rules 1 and 2 and the list of its saturated categories (secondary or not found).
- r/ClaudeAI rule 2 (secondary), and whether a hard paywall with a 7-day free trial counts as "free to try" under rule 7 (ask the mods).
- r/SideProject submit-text format (secondary).
- Whether r/iosapps would class an AI usage-limits tracker as an "AI chat or wrapper app" (ask the mods).
- Google Play `referrer` UTM attribution (no Google page read).
- Best posting hours for any subreddit (no source read).
- The Kahei r/iosapps post itself (not found; the download numbers are the developer's own LinkedIn claim).

## 11. Source post: Kahei on r/iosapps

- Title: "My app went from 57 App Store downloads to 1,000 in four days after one Reddit post."
- Published: about 2026-11-19 (the page showed "4d" on 2026-11-23)
- Reviewed: 2026-11-23 from full post text (`summarize --extract`) plus the visible public comments

No full copy is stored; the notes paraphrase the source.

### Core claim

One post in r/iosapps took a free-to-try camera currency converter (Kahei, iOS and Android) from 57 lifetime App Store downloads to over 1,000 in four days, about 700 of them on the day of the post.
Nothing in the app changed; more people saw it.

### Method kept / Transferable observations

- The app solved one concrete problem the developer had on a trip, and the post led with that story.
- The pitch was one sentence of what it does ("point the camera at a price, see it in your currency, even offline").
- They posted in a subreddit built for app discovery, not a general one.
- They thanked people who tried it and commented, and asked a specific feedback question.
- Commenters' questions show the real blockers: where to post without being read as obnoxious or downvoted, and how to avoid Reddit's bot or spam flags.

### Case-study numbers, not benchmarks

- 57 downloads before, about 700 on the day, over 1,000 four days later (author's own figures, no screenshot checked).
- The app is free to try; the numbers say nothing about a paid or hard-paywall app.
- The Reddit post itself could not be found on 2026-11-23, so its title, format, timing, score and flair are unknown.

### Limits of source

- No subreddit rules, karma or account age, flair, time of day, media, or first comment are given.
- No conversion beyond downloads (trials, purchases, retention).
- No attribution method; the uplift is inferred from total downloads.
- Nothing on spam filters, despite commenters asking.

### Adaptation choices

- Added a live rule check per subreddit, with sources and read dates, because the source gives none and rules change monthly.
- Added honest pricing for a paid or hard-paywall app, which the free-to-try source did not need.
- Added the rule that the user writes the post themselves, because r/iosapps bans AI-written posts.
- Added spam-filter hygiene from Reddit's own help pages and moderator posts (derived, not claimed by the source).
- Added measurement with App Store campaign links and a daily uplift script, so a claim like the source's can be checked.
- No agent actions on Reddit: the source posted by hand, and this catalog requires human approval for public posts.
- Overlaps deferred to `store-launch-mastermind`, `promise-audit`, `indie-monetization-mindset`, `paywall-transparency`, `launch-watch`.
