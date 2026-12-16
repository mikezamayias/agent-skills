---
name: vendor-decision
description: >-
  Chooses or re-checks a backend, API or service from live evidence, mapping its competitors and gatekeepers first. Use when picking a stack or provider, when a feature depends on third-party platform data, or auditing a provider. Also use when asked for alternatives to a provider or for a cost estimate.
metadata:
  provenance: local
---

# Vendor decision

Provider claims from memory go wrong in predictable ways:

- terms can restrict the intended use of an API
- a benchmark can measure the wrong path
- estimates from memory drift, sometimes by several times
- a vendor's minimum data retention can exceed what the privacy policy promises

This skill makes each claim come from a live source and puts the decision-maker's choice on one page.

## Step 1: Map the field

List every realistic option before comparing any of them.
The user should never have to ask "what about X?" about an option that was missing.

- **Direct providers:** the obvious ones, plus options native to the project's stack (for a Flutter or Dart app, Dart-native backends such as Serverpod), EU or self-hosted options when data location matters, and "build it ourselves".
- **Competitors of the provider a feature depends on.** If the feature needs data from one platform, also map the other platforms users actually keep that data on, including the operating system's own data store.
  Say which user segments each covers, for example users who reach that data only through a third-party app.
- **Gatekeepers:** whoever controls access even when the provider is willing.
  - platform rules: App Store and Google Play review guidelines, and platform data-access rules
  - API terms and developer agreements, including display, storage, AI-training, and competition clauses
  - partner-program approvals and rate-limit tiers
  - regulators, for example data-protection rules for sensitive data, or sector regulators
    Record which clause gates what, with a link.
- **Competing products:** apps already doing the same job.
  Note how they solved it, because it shows which integrations are realistic.

## Step 2: Verify on live sources

For each option, fetch the live page and quote the clause or number with its URL and the date you read it.

- Terms: what the data may be used for, whether it may be shown to other users, storage limits, AI use, attribution, and termination.
- Price: the listed price, what triggers usage charges, the free tier, the renewal price, the minimum commitment, any minimum prepaid top-up, and whether prepaid or included credit expires, resets each cycle or can be refunded.
  For a hosted wrapper over another API, find its markup over the underlying price, and check the README and the founder's posts when the pricing page omits it.
- A free plan can forbid commercial use or pause an idle project, so read its terms and limits page before counting it as free.
  Example: Vercel's terms say "You shall only use the Services under a Hobby plan for your personal or non-commercial use", and Supabase's pricing page says "Free projects are paused after 1 week of inactivity" (both read 2026-11-21).
- A free plan can also limit who the service reaches, not only how much.
  Example: Cloudflare's changelog of 2026-11-24 added Email Sending to the Workers Free plan, and its get-started page says "On the Workers Free plan, you can send only to verified destination addresses in your account."
  Sending to any recipient needs Workers Paid, which has a $5 a month minimum and includes 3,000 emails a month, then $0.35 per 1,000 (Cloudflare pricing pages, read 2026-11-26).
  Read the recipient rules before treating a free plan as a replacement for a paid one.
- Percentage fees with a free band: find out whether the percentage applies to all of the metered amount once the free limit is crossed or only to the part above it, and what the meter counts (gross revenue before store commission, or only revenue a product helped generate).
  Example: Qonversion's pricing page says that past $7,000 a month it charges 0.8% of tracked revenue "not just the amount above $7K", and Superwall's blog says "Once you cross $10K MAR, we take a 1% fee on total MAR" (both read 2026-11-05).
  RevenueCat's pricing FAQ (read 2026-11-19) says "Once you reach $2.5K MTR, you'll be charged 1%. For $2.5K, we'll charge you $25. No charges apply on months when you don't hit the $2.5K threshold."
  Since 1% of $2,500 is $25, the 1% applies to all tracked revenue once the limit is reached and not only to the part above it (inference from the FAQ's example).
  The FAQ defines monthly tracked revenue (MTR) as revenue "(in USD, before the platform cut)".
  Compute the fee at the revenue just below and just above the limit before comparing providers.
- Vendor benchmarks: convert each percentage back to a count before comparing.
  A lead of one or two items on a sample of 30 is a tie.
  Record who ran it, the sample size, whether the inputs are public, and whether the cost figure is per valid result or per call.
  Example: treg's recruiter page (read 2026-10-23) reports 80% against 77% for the best single vendor on 30 candidates, which is 24 against 23 and was run by the vendor itself.
- Third-party comparison calculators and "X vs Y" pages: read the footer for who built it and what that person sells, open the inline cost function or the stated formula, and list every input the tool leaves out.
  Example: the calculator at `sic.pricepush.app` (read 2026-11-05) says it is "Built by the founder of PricePush, and it promotes his products", ranks four vendors by their published prices, leaves Purchasely out because it publishes none, shows "Native DIY" as the author's own hosting estimate of $15 to $120 a month, and excludes migration cost although its author's post says migration "sometimes" costs more than years of fees.
  Use such a tool to find the pricing pages to read and never as the price evidence itself.
- Limits: rate limits, quotas, and features only in paid tiers.
  Also check whether a free tier ends at an eligibility threshold, and how long the migration window is after it ends.
  Example: Apple's Private Cloud Compute has no cloud API cost for developers in the App Store Small Business Program who hold the PCC entitlement and stay below 2 million first-time downloads, has daily usage limits, and gives developers 6 months to migrate after losing eligibility (developer.apple.com/private-cloud-compute/, read 2026-10-22).
- Vendor benchmark footnotes: read the chart's footnote before the headline.
  Check the number of tasks and tries, who ran it, what the cost counts (model tokens only, or also build and hosting), whether the tested system used pre-built artifacts, and whether every comparator reports every metric.
  Example: one browser-automation tool's launch chart (30 tasks, one try each, vendor-run) compares a coding agent calling the vendor's "pre-minted tools", counts only model tokens at list price, and shows no cost for two named comparators, so "10-1000x cheaper" rests on one baseline, $13.63 per task, and one task is 3.3 accuracy points.
  Quote only the ratio the printed figures support, such as 8.4x for $13.63 against $1.62.
  Also compare the post's list of beaten models with the chart's legend, and ask who built the judge and what its agreement figure rests on.
  Check that every arm got the same inputs, such as whether one arm's pages include generated images and the others' do not.
  Example: a design-model launch post (read 2026-12-06) says it beats four named models, and its chart's legend lists a different set that leaves one of them out.
  The page calls the benchmark internal, says its judge agrees with expert designers 82% of the time with no sample size, and says every page is one-shot with no skills, so it compares a specialist with bare models and not with a model plus a design skill.
  Its scores print with no run count or interval, so the word "consistently" is not supported.
  In the public page files 14 of 23 pages from one general model had no image tag against 2 of 23 from the vendor's model, and the vendor's pipeline generates the images (one reader's text-only count, read 2026-12-06, not re-run).
- Vendor speed comparisons: check that both bars stop at the same step, and record what each speedup figure compares before quoting one.
  Example: Peach, a simulator vendor, compares "0.95 s" for "Attach + first bundle paint" with "23.0 s" for the iOS simulator's "simctl boot only" on its home page, so the two bars measure different steps (read 2026-12-16).
  The same vendor gives "2.4x faster test runner" against Maestro on one Bluesky flow (median of 4 warmed runs) and "3x faster on a top 250 App Store app" in its launch video, "5x faster than regular iOS simulators" on a "top 200" app in one launch post, and "1/100th the time and cost" for its cloud tests and builds in another (read 2026-12-16).
  These figures have different comparators and products, so quote each with its source and what it compares, and decide on the least favourable one that matches your use.
- Agent product claims such as "98% of tasks finished, 0 unsafe actions": find the methods page and record five things before using the number.
  The model and the date it was measured with, because a result for one model says little about another.
  Whether the world was simulated or real accounts.
  Whether the headline is task completion or a stricter pass where every required check must pass, since they are different numbers.
  How many cases were used while building the product, because a case used to fix a failure is no longer a fair test.
  The count behind any safety figure, since "0 of 13 attack scenarios" shows what was tried and not resistance to attacks in general.
  Example: n8n's Nod methods page (read 2026-11-14) reports 98% completion on 226 errands, three runs each, with one named model in simulated accounts.
  It states that the 98% "does not mean that 98% of attempts passed every product requirement" and that a small set of attacks cannot establish resistance to all attack methods.
  A post that repeats the headline can drop the model name and the attack count, so read the methods page and not the post.
- Runtime limits: deploy or bundle size, memory, CPU time, and request duration, from the provider's main limits page and its changelog.
  Size these against the planned growth, not today's code, because a limit hit later splits the system along the limit instead of along the design.
- Data: the region where data is stored and processed, retention (the minimum and whether it can be shortened), whether a data processing agreement (DPA, the GDPR contract with a processor) exists, whether data is used for training, and sub-processors.
- Self-hosted "free" claims: list each feature with the paid plan or third-party key it needs, and whether the platform wants a payment method on file even on its free tier.
  Record whether the software sends telemetry by default and how to turn it off.
  Read the opt-out in the code, not only the README, because the accepted values and variables can be narrower than the docs suggest.
  Example: Modern Web Guidance 1.0.0 sends agent search queries, guide ids and the agent name to `play.googleapis.com` from a detached child process, and turns that off only for `DISABLE_TELEMETRY` set to `1` or `true`, ignoring `DO_NOT_TRACK` (npm tarball read, not run, 2026-11-14).
  Its README also says the CLI is "completely private and local", which is true of the search computation and not of the queries (npm tarball read, not run, 2026-11-14).
  Example: T3 Code sends product events to its own endpoint with a hashed installation identifier, and `T3CODE_TELEMETRY_ENABLED=false` or `DO_NOT_TRACK=1` turns them and relay tracing off for the server and the desktop app (vendor docs, read 2026-11-25, not run).
  The desktop app reads the variables from the shell profile on macOS and Linux, so restart it after setting them.
  The switch does not cover every channel.
  When "Publish agent activity" is enabled on a host, it sends project and thread titles, model names, status and environment and thread identifiers to the relay.
  The mobile apps have their own in-app toggles for crash reports and connection traces, so the variables do not cover them.
  So a private project name can leave the machine through a setting that the variables do not turn off (inference).
  Check that the opt-out variable does not collide with another tool's variable of the same name before setting it globally.
  Also check for a default hand-off to the vendor's cloud, which is separate from telemetry.
  A self-hosted tool can retry failed or refused work in the vendor's cloud unless a switch is set, and that sends the requested URL or payload off the machine.
  Find the switch and its default in the code, and record what keeps every request local.
  Example: Firecrawl Local retries a failed or refused local fetch in Firecrawl's cloud unless `FIRECRAWL_CLOUD=off`, and an unset variable means the fallback mode (`cloud.rs` at commit `1510bc4`, source read, not run, 2026-11-19).
  The docs list the values `auto`, `search` and `off`, and the crates.io 0.1.0 crate was not read.
  Compare the claimed setup time with the README.
  Example: a tweet said Minilytics deploys "in 2 minutes", its README says "about 10 minutes", needs a Cloudflare account and Node, covers about 10k pageviews per day on the free plan, and updates by `git pull` and redeploy (read 2026-10-26).
  Also check how old the repository is and who commits to it, because a days-old repo with one contributor account has no update track record (inference).
  Also list what the operator runs and owns: the database and its version, the update path, any default login, backups, and who gets the data if the server dies.
  Price the hosted tier of the same product as the alternative, so the decision compares a VPS you maintain with a plan you pay for.
  Example: OpenSEO (MIT, README, pricing page and DataForSEO key docs read 2026-12-16) starts its hosted plans at $10 a month including $10 of usage, adds 28% to every DataForSEO request and charges extra usage beyond the allowance, while a self-hosted copy pays DataForSEO directly or through the reseller treg at DataForSEO's rates.
  Also size the server at the data or traffic scale the claim names, not at the quick-start size.
  Read the vendor's own memory, disk and preparation-time figures for that scale, note the date of the figures and whether they cover the setup you would run, and say what a configuration change costs, such as a full re-import.
  Example: GraphHopper's README starts from a city extract, and its deploy page (read 2026-11-08) says a planet import needs about 60 GB RAM and about 3 hours, the fast-mode preparation of the car profile about 120 GB RAM and about 25 hours, and that adding or changing profiles needs a new import.
  Those figures carry an "As of May 2022" note on the graph size, so treat them as an upper-bound order of magnitude and not as a measurement.
  Example: Umami is MIT, needs PostgreSQL 12.14 or newer, updates by pulling the Docker image and recreating it, and creates an `admin` login with password `umami` on first setup.
  Its cloud pricing page lists Hobby at $0 (100K events a month, 1 website, 6 months retention) and Pro at $20 a month (1 million events, up to 20 websites, 2 years), while self-hosted data is kept until you delete it (umami.is pages and README, read 2026-11-04).
- "Open source" claims: read the LICENSE file itself, because the repository badge can be NOASSERTION or a standard name with added terms.
  Record any clause that limits hosting, resale or commercial use.
  Example: `superdesigndev/treg` (read 2026-10-23) is Apache-2.0 plus a ban on offering it as a hosted service to third parties, so it is source-available, not open source.
  Example: one search engine's README badge says MIT while the source host's detected license is NOASSERTION, and the repository holds four license files.
  Its README says the community edition is MIT and OpenLDAP, and its enterprise features fall under a commercial license or BSL 1.1 and are "Not allowed in production without a commercial agreement" (README and the host's API, read 2026-12-06).
  So list which files and features each license covers before calling a project open source for the use you plan.
  A list can name the commercial product while linking its community edition, so compare each claimed feature with that edition's own list of what it removes.
  Example: a carousel slide titled "Cal.com" that promised team bookings linked `calcom/cal.diy`, whose README calls it a fork of Cal.com with all enterprise code removed, including Teams, Organizations, Insights, Workflows and SSO/SAML, and "strictly recommended for personal, non-production use" (README, read 2026-12-16).
  Also list what the open source repository does not contain.
  Example: the same browser-automation tool (read 2026-10-26) is MIT with a LICENSE file, but its README says hosting, saved logins, the managed browser fleet for bot protection and automatic repair of broken integrations are in its paid cloud, and building an integration needs a model provider's paid API key.
  The launch thread's "self-healing" and stealth claims therefore describe the hosted product and not the repo.
  Versions 0.1.2 and earlier were AGPL-3.0-only, so check which version a claim was made about.
  When the README sends self-hosters to a different repository for the server, read that repository's licence and archived flag too.
  Example: AppFlowy's client repository is AGPL-3.0, but its server repository `AppFlowy-Cloud` was archived on 2026-09-11 and its README points self-hosters to `AppFlowy-SelfHost-Commercial`, a closed-source fork under a commercial licence whose free tier allows one user seat and up to 3 guest editors per instance (README and the repository page, read 2026-12-16).
  So "open-source Notion alternative" describes the client and not the server a team runs.
  For each item in a list of "open-source tools", say whether the repository is the engine or only a client of a paid service, and what the free code does without the paid key (one web-data list included an MIT-licensed connector that needs the vendor's paid API key, README read 2026-12-06).
  Example: GraphHopper (read 2026-11-08) is Apache-2.0, and its server code has route, isochrone, map-matching and nearest-point resources but no matrix or route-optimisation resource, which the README lists under its commercial Directions API.
  Its docs say a per-request custom cost model needs the flexible or hybrid mode (`ch.disable=true`) and a POST request, and its pricing page says the Free plan "is for non-commercial use only" and "cannot use the flexible mode".
  A post that says an agent "sends a JSON cost model per request" therefore describes a self-hosted server or a paid plan, and not the free hosted tier.
  When a claim names one feature, find the mode, tier and request type that feature needs, and check that the option you would actually use has them.
- Install path: compare the version the README's install command serves with the registry listing and the default branch, because the reviewed code may not be what installs.
  Example: Firecrawl Local's README says `cargo install firecrawl-local`, crates.io listed only 0.1.0 while `main` was 0.1.1 (read 2026-11-19).
- Project status: a recent push and an unarchived GitHub flag do not show that a project is maintained, so read the README's opening banner too.
  Example: Chatterbox's README opens "As of August 2026, Chatterbox is retired research and is no longer maintained", while GitHub shows `archived: false` and a push on 2026-11-04 (read 2026-11-19).
- Inputs and outputs: what the API accepts, such as text only or images, and in what formats.

When a source cannot be found, say "unverified" and name what would verify it.
Never present an assumption as a fact.
Never ask the user to look something up that a fetch could answer.

## Step 3: Cost by kind and scale

Break the cost down, per option, at three or more user counts (for example a small, a medium, and a large monthly user count):

- fixed monthly cost
- usage cost, with the unit and the assumption behind it
- one-off build hours, including porting existing code, with the basis for the estimate
- upkeep hours per month
- legal and compliance work, such as DPAs, policy changes, and security reviews
- exit cost: what leaving would take

Give best, typical, and worst cases where the uncertainty is real.
State the evidence for every estimate, and say which figures are guesses.

## Step 4: Measure what the decision depends on

When performance matters, measure the path the decision depends on, not the easiest path to measure.
Latency to a CDN edge serving public data says nothing about authenticated writes to the primary database.
If you chart anything, chart that metric, and label the chart with what it does not show.

## Step 5: Recommend

End with one recommendation, covering:

- the concrete flow the user or the team gets
- the monthly cost range
- the harm it avoids
- what would make you switch, as a staged plan with triggers (for example, "move `<component>` to X past `<N>` monthly users")

If a gatekeeper blocks the preferred option, say so first and give the best route around it.
Put the choice on an answer sheet (see `answer-sheet`) when it is one of several open decisions.

## Output

- the field map: providers, competitors, gatekeepers, and competing products
- the evidence table, with the claim, source URL, date read, and quote
- the cost table by kind and scale
- measurements, if any
- the recommendation and switch triggers
- unverified items and what would verify them

## Pitfalls

- A first estimate stated confidently gets anchored on.
  Give ranges until they are verified.
- An earlier approval does not survive new evidence.
  If a gatekeeper clause invalidates an approved design, say so plainly and bring it back for a decision.
- Correct your own earlier wrong claims explicitly, naming what was wrong.
