# Changelog

All notable changes to this project are documented here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

Entries before 0.1.4 were reconstructed from the git tags and the GitHub releases.

## [Unreleased]

## [0.9.0] - 2026-12-27

A release about reading what the project says and pricing what the market sells. Path-specific
instruction files could be left out by the context-file cap while the output still reported them
as read; they now get a share of the cap, and anything the cap drops says so. The catalog is
brought up to date with the GPT-6 family, Claude Opus 5.6 and Sonnet 5.6, and Gemini Helium.

### Changed

- **Catalog brought up to date** (2026-12-24). The catalog goes from 40 to 41 models.
  - **The GPT-6 family replaces GPT-5.6**: GPT-6.3 Astra (40.00/8.00), GPT-6.2 Sol
    (10.00/2.00), GPT-6.1 Terra (5.00/1.00) and GPT-6 Luna (0.50/0.10). Astra is a new tier
    above Sol, so GPT-6.2 Sol does not inherit GPT-5.6 Sol's top levels: it is rated below
    Astra, by its place in the family. Terra and Luna carry their predecessors' levels.
  - **Successors replace their predecessors at the same price**: Claude Opus 5.6 and
    Sonnet 5.6 (released 2026-12-21), and Gemini Helium in place of Gemini 4 Hydrogen
    (released 2026-12-18). Each carries its predecessor's capability levels, not re-assessed.
  - **Gemma 4 26B MoE** is cheaper on OpenRouter: 0.225/0.075, down from 0.30/0.09. The
    README headline moves from 107× to 133× cheaper at 5:1 input:output.
  - **Re-verified with no change**: the Claude, DeepSeek, GLM and Mistral Large 4 prices on
    their providers' pages; GPT-5.4 mini and nano, the other Gemini models, Gemma 4 31B and
    Llama 4 Scout on OpenRouter. Kimi K3.1 Pro, Qwen4 Max and Gemini 3.8 Flash keep their
    2026-12-02 dates: their providers' pages did not show a price to check against.

### Fixed

- **Instruction files keep a share of the context-file cap** ([#44]). The reserved
  slots were 8 agent files, 4 ADRs and 4 instruction files, 16 against a default
  cap of 12, so handing them out in order left the last kind with nothing whenever
  the first two were full. A matching `.instructions.md` was then left unread
  while `instructions_considered` still said `included: true`. The three shares
  are scaled to the cap, and a file the cap leaves out is reported as not included,
  with a reason that names `sources.max_context_files`. Fixed by [@Yurii201811] in [#48].
  **Behaviour change:** at the default cap, a repository that fills every kind now reads
  6 agent-context files, 3 ADRs and 3 instruction files, where it read 8 agent files and
  4 ADRs before. Raise `sources.max_context_files` to 16 or more to get the declared
  8/4/4 back.

### Security

- **certifi bumped to 2026.11.20 in `uv.lock`** ([#52], [#53]), past CVE-2026-144304. It
  affects installs from the lockfile that send the judge over HTTPS with `--judge-url`;
  `pip install` and `uvx` resolve certifi on their own.

### Known issues

- An instruction file that fits in the context-file cap but is then skipped as generated
  still reports `included: true` ([#49]).

## [0.8.0] - 2026-12-02

A release about what a price comparison is allowed to claim. SpecJudge compared models on
output price alone, which is the reading that flatters cheap models most and matches agent
workloads least, since agents spend most of their tokens on input. It now compares them at an
explicit input:output ratio, prints that ratio wherever it is used, and still declines to turn
it into a project estimate, because the specs cannot say how many tokens the work will take.
The catalog is also brought up to date, after its freshness check failed on `main`.

### Changed

- **Prices are compared at an explicit input:output ratio** ([#41], raised by [@lweis-83]).
  Coding agents spend far more tokens reading than writing — the codebase, test output, the
  conversation resent every turn — and SpecJudge compared prices on output alone, the most
  flattering reading for a model with cheap output and the least representative of how
  agents are billed.
  A new **Blended** column folds both prices into one at `cost.input_output_ratio` in
  `data/rating-rules.yaml` (default **5:1**, the light end of what agentic workflows
  report; 10:1 or more on large refactors). The ratio is printed in the column header, and
  a note under the table says what the figure is not: an estimate of what a project costs.
- **The price tie-break uses the blended cost.** Price still never beats fit; among models
  that fit equally well, the cheaper one at the configured ratio now comes first, where
  output price alone used to decide. Set the ratio to `0` for the old ordering.
- **The README headline no longer quotes the output-only multiple.** Gemma 4 26B MoE against
  Claude Fable 5.2 now reads "107× cheaper at 5:1 input:output (133× on output alone)"
  instead of the output figure alone.
- **Catalog brought up to date** (2026-12-02). Every hosted price was re-read from the
  provider's own pricing page; OpenAI's refuses automated reads, so its five models are checked
  against OpenRouter instead, as are the hosted open-weight models with no first-party API.
  - **Successors replace their predecessors**: Claude Fable 5.2, Opus 5.5, Sonnet 5.5 and
    Haiku 5.5; Gemini 3.8 Flash; GLM-5.4 (in place of GLM-5.1); Kimi K3.1 Pro; Qwen4 Max;
    Mistral Large 4 (Large 3 was deprecated on 2026-10-31). Each carries its predecessor's
    capability levels, and says so in its notes: they are not re-assessed.
  - **New**: Gemini 4 Carbon, Neon and Hydrogen, rated by their place in the family rather
    than measured.
  - **DeepSeek V4 Flash was retired** and is now DeepSeek V4.1 Flash. DeepSeek bills peak and
    off-peak hours at different rates; the catalog carries the peak rate, the conservative
    one, with off-peak in the notes. That is $1.20/M output against $0.28 before, and the
    V4 Pro peak rate rises in the same way.
  - **Mistral Large 3 had been listed at a placeholder** that was the price of the 2024
    Mistral Large.
  - **Gemini 3.8 Flash is listed at its 2027 rate.** It bills half that until 2026-12-31,
    and a catalog that goes stale on 1 January without the freshness check noticing would be
    the worse error.

### Added

- **`--json` schema 1.4**: `input_output_ratio` and `price.blended_per_million`, both
  additive. `Price.blended(ratio)` and `Price.cost_key(ratio)` in the Python API;
  `Price.sort_key` keeps its old meaning.

### Known issues

- In a repository with 8 or more agent-context files and 4 or more ADRs, path-specific
  `.instructions.md` files are left out by the context-file cap, while
  `instructions_considered` still reports them as `included: true` ([#44]). This has been
  the case since 0.6.0. Until it is fixed, raise `sources.max_context_files` in
  `data/rating-rules.yaml` to make room.

## [0.7.1] - 2026-11-04

A release about things that were quietly wrong. A field that came back empty from the CLI for
three releases, a model in the catalog that was never released, a price that was a placeholder
all along — none of them raised an error, which is exactly why they lasted. The most useful
change here is the one that makes the first kind structurally impossible to repeat.

### Fixed

- **`instructions_considered` was always empty from the CLI** ([#38]). The field 0.6.0 added
  to report every `.instructions.md` considered — included or not, and why — was populated by
  `api.analyze` and never by `specjudge --json`, because the CLI built its `Comparison` by hand
  and the argument was not passed. The instruction files themselves still reached the judge; it
  was the report of them that came back as `[]`, for every project, in 0.6.0, 0.6.1 and 0.7.0.

  The existing test comparing the two paths compared them field for field and still passed: on
  its fixture, both sides were empty.

- **The catalog listed a model that does not exist.** "Llama 3.3 8B (local)" was never released —
  Meta shipped Llama 3.3 at 70B only, and `ollama pull llama3.3:8b` returns not found. The entry's
  description matched Llama 3.1 8B, which does exist, so it is now that: renamed, and its id
  changed from `llama-3-3-8b-local` to `llama-3-1-8b-local`. Anything keyed on the old
  `model_id` in the JSON output needs the new one.

- **Llama 4 Scout's price was a placeholder, and twice the real one.** The entry said so in its own
  notes — "PLACEHOLDER RATE" — and carried $0.20/$0.60 per million. OpenRouter hosts it at
  $0.10/$0.30, which is now the figure, sourced like the other open-weight hosted rates.

- **A test failed on every run once its fixture turned 90 days old.**
  `test_fresh_catalog_shows_no_staleness_warning` pointed at a fixture catalog with a fixed
  `pricing_date` and assumed it was fresh, so it was a countdown rather than a check. It now dates
  its catalog today, which is what "fresh" means.

### Changed

- **The CLI and `api.analyze` run one pipeline** ([#38]). They used to orchestrate the same
  steps side by side, by hand, and drifted the way two copies do — this is the third time a
  step reached one path and not the other, after the budget warning in 0.6.1 and the field
  above. Everything between a checked project and a `Comparison` now lives in one module that
  both call; the CLI keeps what is genuinely its own (config, the judge picker, rendering, exit
  codes) and `analyze` keeps its explicit-arguments contract. No change to the public API.

  Warnings from the CLI now come in the same order as from the library, which is the
  semver-covered path. The remote-judge notice stays first in both.

  The new contract test asserts its fixture actually exercises every optional output before
  comparing them, so it cannot regress into comparing two empty lists. Run against 0.6.1, it
  fails on both historical divergences.

- **Catalog prices re-verified against their sources, 2026-11-04.** Thirteen entries had passed the
  90-day freshness window.
  - Hosted, against OpenRouter's public models API: **Gemma 4 31B** $0.12/$0.35 → $0.20/$0.40;
    **Gemma 4 26B MoE** $0.06/$0.33 → $0.087/$0.26; **Llama 4 Scout** as above.
  - Local, against the Ollama library: all nine remaining local models are still published under
    their tags, so $0 per token still holds and they are re-dated on that evidence — not simply
    re-dated.

  Gemma 4 26B MoE's lower output price moves it ahead of DeepSeek V4 Flash in the README's worked
  example, making it the cheapest hosted model that fits — 192× cheaper on output than the
  frontier, up from 179×.

## [0.7.0] - 2026-09-24

The judge no longer has to be Ollama. It never had to be — Ollama was the shortest path to a
judge that runs on your own machine, not the point — but saying so in code meant every other way
of running one was shut out. llama.cpp, vLLM, LM Studio, LocalAI, a box on your own network: same
protocol, all of them work now. So does a hosted endpoint, for anyone who decides that trade is
theirs to make.

What did not change is the default, and this release spends most of its care on making sure it
stays that way and says so when it doesn't.

### Added

- **The judge can be any OpenAI-compatible endpoint** ([#4]). It was wired to Ollama and only
  Ollama — never a statement about Ollama, just the shortest path to a judge that runs on your own
  machine, but it excluded every other way of running one. llama.cpp's server, vLLM, LM Studio,
  LocalAI, a box on your own network: all of them speak this protocol, and all of them work now.
  So does a hosted endpoint, for anyone who decides that trade is theirs to make.

  `--judge-url` for a single run, `[judge] base_url` in `config.toml` to persist it, and
  `judge_url=` on `api.analyze`. An authenticated endpoint reads its key from the environment
  variable named by `[judge] api_key_env` — the name goes in the config, never the key.

  **The default has not moved and is not going to.** No config and no flag means local Ollama. A
  non-local endpoint is never inferred, never fallen back to when something local fails, and never
  turned on for you; it happens when you write the URL down. Every run that uses one puts a notice
  naming the host **first** in the warnings, on every run rather than once at setup, because a URL
  written months ago is still in the config today.

### Changed

- **Principle I of the constitution now says what it actually protects** (3.1.0 → 3.2.0, [#4]). It
  named Ollama specifically and described a guarantee with no exception. The guarantee is the same
  one, stated properly: local is the default, a remote judge is always the user's explicit and
  informed decision, and the tool must say so on every run that uses one. Forbidding the choice
  outright would have been paternalism; what the principle defends is the default and the
  explicitness of the exception, not the technical impossibility of it.

### Fixed

- **The budget warning from 0.6.1 never reached the CLI** ([#4]). `cli.py` assembles its own
  warning list rather than going through `api.analyze`, and the warning added in 0.6.1 was wired
  into the API path only — so the people most likely to see it, running `specjudge` in a terminal,
  were the ones who did not. Found while wiring the remote-judge notice through the same list.

## [0.6.1] - 2026-09-22

One fix, to a defect 0.6.0 made easier to hit. The budget knew how to divide what it had and
not how to tell when a share had stopped being worth anything, so a project with enough written
context got all of it, shredded.

### Fixed

- **A source could be truncated below the point of being worth sending** ([#35]). The character
  budget divided what there was without ever asking whether a share was large enough to be worth
  anything, so with enough sources competing every one of them arrived as a sliver. Measured before
  the fix: sixteen matching context files, per-artifact limit 1000, and each was sent as **31
  characters** — a cut clause rather than a statement anyone can reason from, and still citable
  under FR-020, so it cost the judge attention and bought nothing. The only existing guard dropped a
  source whose text came out empty; anything above zero shipped.

  There is now a floor. Below it a source is left out whole and reported, exactly like a file that
  loses to `sources.max_context_files` — the same sixteen files now arrive as two read properly,
  with the other fourteen named in the warnings. A source that fits entirely inside its share is
  complete however short it is, so a 40-character `.cursorrules` is never mistaken for a fragment of
  one, and at least one source always survives: a floor that silenced everything would answer "this
  budget is too small" by sending nothing at all.

  The floor is derived from the per-artifact limit rather than configured. The prompt and the
  citable fragment set are built by two different call sites from that same limit, so a threaded
  setting would only have to be forgotten at one of them to let the judge cite text it was never
  shown; deriving it makes the two structurally incapable of disagreeing.

  Raised indirectly by a commenter on the 0.6.0 release thread, whose diagnosis was wrong — a
  greenfield feature does not trigger every glob, and `AGENTS.md` never drops below half — but whose
  instinct, that truncated context can be worse than absent context, pointed straight at this.

## [0.6.0] - 2026-09-22

The projects that organise their context best were the ones SpecJudge read worst. If you
keep your constitution short and push the stack-specific guidance into Copilot's
`.github/instructions/*.instructions.md`, every one of those files was invisible to the
tool — so the better your context discipline, the thinner the profile it estimated from.

This release reads them, and has to answer a question no other context format posed: each
file's `applyTo` glob selects by *file*, and SpecJudge runs before the files exist.

### Added

- **Copilot's path-specific instructions are read as context** ([#33], raised by [@sabelaV]).
  `.github/instructions/*.instructions.md` is where a project puts the guidance that only
  holds for part of the repository — the Java conventions, the React conventions — and
  keeping the constitution short is exactly why people use it. SpecJudge was blind to all
  of it, so the projects that organise their context best were the ones it read worst.

  Each file carries an `applyTo` glob naming the files it governs, which poses a question
  the other formats do not: SpecJudge runs *before* the code exists, so there is no diff
  to match against. Applicability is decided deterministically — never by asking the judge
  to guess — against what the repository already contains **and** what `plan.md` and
  `tasks.md` say will be created. A task promising `FooService.java` makes `**/*.java`
  apply before that file is written, which is the greenfield half a repository listing
  cannot answer on its own.

  A file with no `applyTo` is *not* treated as applying everywhere: VS Code does not
  auto-apply those either, so neither does this. `sources.instructions: all` in
  `data/rating-rules.yaml` overrides the whole decision for a feature so new that nothing
  matches yet.

  Every file considered is reported with its verdict and the reason, in the output and in
  the new `instructions_considered` payload field, because a glob that matches nothing and
  a file that was never found are otherwise the same absence.

### Changed

- **The environment budget is split in two pools**, one for path-specific instructions and
  one for everything else ([#33]). A project has one `AGENTS.md` and as many
  `*.instructions.md` as it has stacks, so a single pool let the narrow files crowd out the
  broad one — the more stacks a project documented, the less of its `AGENTS.md` the judge
  saw. The split is water-filled at the group level too, so a pool that cannot use its half
  releases the remainder and a project with no instruction files is budgeted exactly as
  before, to the character.

- `schema_version` is now **1.3**: `instructions_considered` is additive, so a 1.2 consumer
  is unaffected.

## [0.5.5] - 2026-09-04

Two corrections to what SpecJudge *claims*, which matter more here than what it does: the
behaviour barely moves, and a promise it could not keep is gone.

### Fixed

- **A compact judge got one attempt where a full-prompt judge got two** ([#30], [#32]).
  The retry fell back from the full prompt to the compact one, so a judge already on the
  compact prompt had nothing to fall back to and its branch simply did not exist — leaving
  the judges most likely to fumble the response shape as the only ones without a second
  try. Both get two now, the second with a different seed by design rather than by relying
  on the runtime varying between identical calls.

  Measured, and it is worth saying plainly: **the retry recovered nothing.** Both 8B
  judges needed one and both refused twice. The asymmetry was a real defect; fixing it did
  not buy the benefit the issue expected, and `docs/judges.md` does not pretend otherwise.

### Changed

- **FR-021 promised something the tool cannot deliver.** It said two runs on the same
  project produce the same assessment *because sampling is pinned*. Sampling is pinned —
  temperature 0, fixed seed — and the answer still moves: two identical calls to
  `qwen3:8b` came back different. The variation belongs to the local runtime and no
  option we can send removes it.

  The guarantee is now the one that is true: SpecJudge contributes no randomness of its
  own, and any retry sequence is deterministic. The residual variation is stated where
  reproducibility is reported rather than buried ([#30], [#32]).

- [`docs/judges.md`](docs/judges.md) reports retries as their own column, and says how
  much these figures move between runs — `devstral-small-2` went 32/32 → 32/33 and
  `llama3.1` 24/32 → 25/31 with no change to any input. Without that, comparing two runs
  of the table would look like a judge regressing.

- The spec-kit extension's README explains spec-kit's "discovery only — not installable",
  which applies to every third-party extension until a project approves the community
  catalog, and gives the command — including the part it does not say out loud, that it
  approves the whole catalog rather than one extension.

### Compatibility

Nothing to do. No API, schema or exit code changed, and the recommendations themselves are
unchanged within the run-to-run variation now documented.

## [0.5.4] - 2026-08-12

Carries a corrected spec-kit extension archive. No change to the code the package
installs, and none to the extension's behaviour.

### Changed

- **The spec-kit extension is versioned in lockstep with SpecJudge** from here on, so it
  ships as 0.5.4 rather than 0.1.3 ([#27]). The community catalog pins one download URL
  and validates that the declared version matches the release tag it points at; an
  independent version would need a release tag of its own for every change. The cost,
  stated so nobody has to guess later: this number now moves when the tool moves, even
  when the extension is untouched.

  The archive attached to v0.5.3 is left exactly as published — it already has downloads,
  and rewriting a released artifact to fix its metadata is the kind of quiet mutation this
  project avoids elsewhere. This release supersedes it.

## [0.5.3] - 2026-08-12

**This release changes what the tool recommends.** It is a bug fix and the version number
says so, but the effect is not cosmetic: on projects whose requirements do not sit in the
first 1,500 characters of the file, the judge was rating something it had never read. If
you pin a patch range and expect identical output, read this entry before upgrading.

### Fixed

- **The compact digest was built from truncated text** ([#29], [#31]). It faithfully
  summarised the first 1,500 characters of each artifact and said nothing false about
  them, which is why nothing caught it. On a real feature that meant the judge received
  four section titles and nothing else — `FR-001` sat at line 82 of the spec, `T001` at
  line 41 of the tasks, both past the cut. Of 28 citable fragments, 22 were headings and
  none was a requirement or a task, so a 20-requirement access-control rewrite came back
  `reasoning: medium, size: low`.

  A digest is bounded by its own structure, not by the length of the document it
  describes. It is now built over the whole source, with the budget applied to the
  rendered digest; every named unit carries its own text so it stays citable and
  verifiable; samples span the file rather than its head, because a task list opens with
  setup and closes with the hard part; and counts come from the whole file even when the
  sample does not.

  Measured on the 18-case corpus: `devstral-small-2` 30/30 → **32/32 in band**, two more
  dimensions graded and still no misses; `qwen3:8b` 25/28 → 26/30; `llama3.1:8b` 22/27 →
  24/32, which answers five more and gets more of them wrong.

- **Unfilled template placeholders are no longer citable evidence** ([#29], [#31]). An
  untouched spec-kit constitution was contributing eight `[PRINCIPLE_1_NAME]` fragments.
  Matched anchored on the whole fragment, never as a substring: `[US1]` and `[P]` appear
  inside real task lines.

- **The constraint table resolved citations against the wrong fragment set** for judges
  above the compact-prompt threshold ([#29], [#31]). Every lookup missed, so the table
  came out with no text and every row marked `customary` — silently, and only for people
  running a large judge.

- **The spec-kit extension's install command** (extension 0.1.2). `--from` supplies the
  source, it does not replace the name; the line shipped with 0.1.1 fails immediately.

### Changed

- The quick start recommends `qwen3:8b` rather than `llama3.1:8b`, and
  [`docs/judges.md`](docs/judges.md) states the trade rather than a headline: fewer errors
  and better signalled, at the cost of refusing about one project in eighteen. All three
  rows re-measured on the new corpus, so nothing stale sits under one stamp.

### Compatibility

No API, schema or exit code changed. What changed is the input the judge receives, and
therefore its answers — for the better, but not identically. If you keep recommendations
under review, expect movement on projects with long artifacts.

## [0.5.2] - 2026-08-12

A one-line fix to the spec-kit extension, and a release to carry it: the archive ships as
a release asset, so a data fix needs a version number. No change to the code the package
installs.

### Fixed

- **The spec-kit extension would not install on spec-kit 0.14 or newer** ([#27]). The
  manifest pinned `>=0.13.0,<0.14.0`, so a manifest that is compatible with 0.15 in every
  respect was refused over its upper bound. It now declares a floor and no ceiling.

  The bound was reasoned from the wrong end: it was there so the extension would not claim
  compatibility nobody had tested. But the range is evaluated at install time, so an
  untested *upper* bound does not protect a user — it breaks every user, on a date set by
  somebody else's release calendar. The versions actually tested (0.13.0 and 0.15.2) are
  named in the extension's README, which is where a fact about the past belongs.

  Extension version 0.1.1. Verified installing on spec-kit 0.15.2.

## [0.5.1] - 2026-08-12

**Integration with [spec-kit](https://github.com/github/spec-kit).** SpecJudge now runs
itself at the moment the decision is actually made: right after `/speckit.tasks`, when the
spec, the plan and the task list exist and no tokens have been spent.

### Added

- **[`extensions/spec-kit/`](extensions/spec-kit)** — one command and one hook, so the
  recommendation arrives at the moment it is worth having: right after `/speckit.tasks`,
  when the spec, the plan and the task list exist and no tokens have been spent
  ([#27], [#28]).

  ```bash
  specify extension add --from https://github.com/JoaquinRuiz/SpecJudge/releases/latest/download/spec-kit-specjudge.zip
  ```

  It asks before running, because the judge is a local model. It writes nothing
  (`effect: read-only`). And it never blocks: no judge, no Ollama, or a project too thin
  to judge, and it says so in one line and gets out of the way — a recommendation nobody
  asked for should not be the reason an implementation did not start.

  No product code was needed. The integration surface is the versioned `--json` payload
  and the distinguishable exit codes, both contract since 0.3.0.

- The release workflow builds and attaches `spec-kit-specjudge.zip`, refusing to upload an
  archive whose `extension.yml` is not at the root — the packaging mistake that would fail
  in a user's project rather than in ours ([#27], [#28]).

### Compatibility

Nothing to do. `extensions/` is not part of the wheel, so the installed package is
identical to 0.5.0 apart from its metadata. The extension carries its own version (0.1.0),
independent of SpecJudge's: it is a manifest and a prompt, and changes far less often than
the tool it wraps.

## [0.5.0] - 2026-08-10

One project rarely has one complexity. This release stops pretending it does: the demand
comes back as an envelope — what the bulk of the work needs, what the hardest part needs,
and which fragment of your project is responsible for each — and you say whether you will
implement it with one model or switch model per task.

### Added

- **The budget envelope** ([#3], [#25]). Every rated dimension now comes with the fragment
  that demands it and whether that fragment states a requirement or describes a habit:

  ```
  Budget envelope (escalating: ranked on the bulk of the work)
     default: reasoning medium, size low
     reasoning: top — S:FR-001 (requirement)
     size: low — T:T002 (customary)
     escalate for:
       • S:FR-001 — needs reasoning top
  ```

  Hard versus customary is derived from the cited text (RFC 2119 wording, or a numbered
  requirement id) rather than asked of the judge: a user can open a fragment and disagree
  with it, and cannot do that with an opinion.

- **`--execution-model single|escalating`** ([#3], [#25]). Whether one demanding task is
  decisive is not a property of the spec, it is a property of whoever implements it. With
  `single` — the default, and the previous behaviour — the podium is ranked on the hardest
  part, because one model has to clear it. With `escalating` it is ranked on the bulk and
  the outliers become explicit triggers, which is how you stop paying frontier prices for
  twenty mechanical edits.

- **`envelope` in the JSON payload, schema 1.2** ([#3], [#25]). Additive. Carries the
  demand the ranking used, the demand the hardest part needs, the constraint table behind
  both, and `execution_model` — which matters, because it changes what `best_choice` means.

- `Envelope`, `Constraint` and `ExecutionModel` on the public API, and an
  `execution_model` argument to `api.analyze` ([#3], [#25]).

- **[`docs/judges.md`](docs/judges.md)** — what makes a good judge for this task, measured
  results for three local models, and the command that reproduces any row ([#23], [#24]).
  Reported by [@rmarable]. An 8B judge lands 81–89% of demand levels inside the band the
  corpus expects; a 24B-class judge lands 100%.

- `--markdown-row` on `scripts/eval_judge.py`, so numbers contributed from other hardware
  are computed the same way rather than transcribed by hand ([#23], [#24]).

- `execution.*` in `data/rating-rules.yaml`: the default execution model, whether the
  judge is asked for the bulk at all, and the judge size above which it is asked.

### Changed

- The README quick start explains why it recommends an 8B judge instead of leaving the
  choice looking arbitrary ([#23], [#24]).

- **Catalog prices refreshed** against the providers' own pricing pages: GPT-5.6 Terra
  2.50/15.00 → 2.00/12.00, GPT-5.6 Luna 1.00/6.00 → 0.20/1.20, GLM-5.1 0.97/3.04 →
  1.40/4.40, and Claude Sonnet 5 3.00/15.00 → 2.00/10.00 — the last of which corrects an
  entry that contradicted its own note about introductory pricing. `pricing_date` moved
  only on the entries actually re-checked; the ones whose cost depends on which host serves
  them keep their earlier date, because that field means "verified on" and moving it
  without looking would be the exact rot it exists to prevent.

- **Only judges above 20B parameters are asked to separate the bulk from the peak**
  ([#3], [#25]). Measured, not assumed: the extra fields cost `qwen3:8b` five points of
  accuracy and doubled its refused answers, while `devstral-small-2` answered them
  correctly and lost nothing. A smaller judge still ranks and still cites; it reports one
  level for the project instead of a range, and an escalating run says so rather than
  leaving you to infer it from an empty trigger list. Same shape as the existing compact
  prompt threshold, and configurable next to it.

### Measured

`scripts/eval_judge.py` over the regression corpus, grown to 17 cases: `devstral-small-2`
30/30 dimensions in band with the bulk correct, `qwen3:8b` 25/28, `llama3.1:8b` (q4) 22/27.
No existing case regressed.

### Compatibility

**Nothing moves unless you ask.** Without `--execution-model`, the podium is ranked exactly
as in 0.4.0 — there is a test that fails if that changes. `envelope` is an additive payload
field, so a 1.1 consumer is unaffected, and the three new public types are additions to
`specjudge.api`, not changes to it.

If you automate spend, `envelope.execution_model` is the field to branch on: under
`escalating`, `best_choice` answers "what should implement most of this" rather than "what
can implement all of it".

## [0.4.0] - 2026-08-07

A spec is no longer the price of entry. SpecJudge reads whatever written context a
repository already has — `AGENTS.md`, `CLAUDE.md`, editor rules, architecture decision
records, and spec-kit's `plan.md` — so a project that never adopted Spec-Driven
Development gets an answer instead of exit code 2.

The reason this is safe to do is [#1], shipped in 0.2.0: every rated dimension must cite
a fragment that exists in the input, and a dimension that cannot be grounded drops out of
the calculation. The source stops mattering; only what is citable does. Without that,
mixing formats would have needed per-format trust rules — deciding in advance how much to
believe a `.cursorrules` file versus a spec — which is unmaintainable across formats that
each evolve separately.

### Added

- **Context files are read wherever they are** ([#16], [#21], [#22]):

  | Source | Where it looks |
  |---|---|
  | spec-kit artifacts | `constitution.md`, `spec.md`, `plan.md`, `tasks.md` |
  | agent-context files | `AGENTS.md`, `CLAUDE.md`, including nested ones in a monorepo |
  | editor rules | `.cursorrules`, `.github/copilot-instructions.md` |
  | decision records | `docs/adr/`, `docs/decisions/`, `adr/` |

  They are read *together*, never one instead of another: the artifacts describe the work
  about to be done, the rest describes how demanding the codebase is to work in at all.
  `plan.md` had been sitting beside the spec and the tasks all along, unread.

- **A repository with no spec now gets a floor**, not a refusal ([#16], [#21]). When
  nothing describes the work, the run is `scarce` and says out loud that the answer is a
  floor for the codebase rather than a recommendation for a piece of work, and the gap
  block asks for the one thing that would change that.

- **`sources_read` and `environment_only` in the JSON payload**, schema **1.1** ([#16],
  [#21]). Both additive, so a 1.0 consumer is unaffected. `sources_read` lists the kinds
  that contributed, deduplicated; `environment_only` is the flag worth branching on,
  because it marks the run that answers a different question than usual.

- **`sources.max_context_files`** in `data/rating-rules.yaml` ([#16], [#22]).

### Changed

- **Context sources share one prompt budget** instead of each getting its own cap
  ([#16], [#22]). Twelve caps of 8000 characters is a 96k-character prompt, which is not a
  cap. Sharing is by water-filling, so a 200-character `.cursorrules` costs 200 characters
  and the room it does not need goes to a long root `AGENTS.md`. Work artifacts keep their
  own cap. Truncation now lands on a line boundary rather than mid-clause.

- **The files read are named in the output** — `Read: 3× AGENTS.md, ADR` in the terminal
  and in the HTML report ([#16], [#21], [#22]). A thin answer should be traceable to a
  thin input rather than looking like a confident one.

- **Discovery is bounded and says so.** Dependency and build directories are pruned, depth
  is limited, at most 12 context files are read with reserved room for both agent-context
  files and ADRs — so a monorepo's 88 `AGENTS.md` cannot bury its decisions — and anything
  left out is reported rather than silently dropped ([#16], [#22]).

- **Context files that announce a tool generated them are skipped**, with a warning
  ([#16], [#22]). Generated context largely restates what the code already shows, and it
  would take its share of the budget from the hand-written file next to it. Detection is
  limited to an explicit marker; guessing from similarity to the README would infer intent
  from style, and the cost of a false positive is discarding a repository's only context.

- `docs/` is **not** read wholesale — only decision records, by convention. A user guide is
  length with little bearing on how demanding the work is, and every low-signal character
  is one the judge can cite instead of something that matters ([#16], [#22]).

### Fixed

- **Fragment prefixes were assigned per source kind**, so several files of one kind would
  have shared a prefix ([#16], [#22]). Latent while a project had one file of each; with
  nested discovery it would have made one file's citable fragments disappear into
  another's, and the judge is then either rejected for citing a fragment it was shown or
  validated against text it never saw. Prefixes are now per file, and uniqueness is
  enforced rather than assumed.

### Measured

`scripts/eval_judge.py --judge devstral-small-2` over the corpus, grown from 12 cases to
16: **28/28 dimensions in band**, 0 steps of ordinal distance, over-abstention 1. No
existing case regressed.

One regression was caught by that harness during development and fixed before merge:
labelling every source with its path moved `thin-no-constitution` from correct to
over-abstaining, on a project whose input had not changed at all. Prompt text is an input.
Labels now disambiguate only when a kind has more than one file.

Over-confidence rose from 1 to 4: the three environment-only cases answer `size` rather
than abstaining when nothing in the input describes an amount of work. That is a real
prompt-calibration gap, left visible in the corpus rather than labelled away.

### Compatibility

No action needed to keep current behaviour: a project with `.specify/` artifacts is read
exactly as before, and the two new payload fields are additive.

Worth knowing if you run SpecJudge on a large repository: it now reads context files
outside `.specify/`, so a run in a monorepo may pick up per-package `AGENTS.md` files it
previously ignored. Set `sources.max_context_files` in `data/rating-rules.yaml` to bound
that.

## [0.3.1] - 2026-08-07

A correctness fix that had been quietly degrading every cited assessment since 0.2.0, and a
warning that finally says something you can act on.

Nothing covered by semantic versioning changed: no `specjudge.api` symbol, no JSON schema
field, no exit code. What changed is terminal and HTML output, the judge prompt, and fragment
extraction — all of which [`docs/api.md`](docs/api.md) lists as explicitly outside the
contract.

### Fixed

- **Cited evidence was half a sentence.** Fragment extraction matched bullets with a
  line-anchored pattern, so any requirement wrapped across lines lost everything after the
  wrap — 140 of 160 fragments in the evaluation corpus were affected. The judge has been
  reading truncated requirements, and quoting them back, since #1 shipped in 0.2.0. Bullets
  now absorb their continuation lines ([#19], [#20]).

### Added

- A thin project now says **what** is missing rather than only that something is, and says it
  after the table instead of above it. One line of caveat above a ranked podium loses to the
  podium; the actionable block is now the last thing on screen ([#11], [#18]).

  ```
  This ranking rests on a thin definition. Before acting on it:
     • the spec declares no numbered requirements (looked for FR-NNN)
       → state what the system must do, one numbered requirement per behaviour
  ```

  Each message names what it searched for, so a project numbering its requirements another way
  can dismiss the warning instead of being accused of not having written them. The HTML report
  gets the same treatment.

- `scarce_thresholds.min_spec_chars` in `data/rating-rules.yaml`, so the "too short to judge
  on" bar is a data edit like every other threshold ([#11], [#18]).

### Changed

- The judge is asked for the fragment **most relevant** to a dimension rather than one that
  *supports* the rating. Requiring support made any whole-project dimension unanswerable:
  every over-abstention measured across two judges was `domain_specialization`, which no single
  sentence supports. Measured on `devstral-small-2`: accuracy 19/19 → 20/20 with one more
  dimension answered, over-abstention 2 → 1 ([#19], [#20]).
- Contradiction between requirements is offered as a reason to abstain. This part does not work
  yet — two prompt formulations produced identical results — and is documented in [#19] rather
  than claimed as fixed.

### Compatibility

No action needed. Terminal output gains a block on thin projects and cited evidence gets longer
(because it is no longer truncated), but nothing under `specjudge.api`, the JSON schema or the
exit codes moved.

## [0.3.0] - 2026-08-06

You can now build on SpecJudge instead of only running it: the machine-readable output
has a versioned schema you can fetch without touching Python, and there is a small
documented Python entry point with an explicit list of what semver covers.

Nothing here is breaking. Upgrading from 0.2.0 needs no action.

### Added

- A versioned JSON output contract. Every `--json` payload now carries
  `schema_version` (currently `1.0`), independent of the package version ([#2], [#17]).
- A formal JSON Schema for that payload, shipped inside the package and printable with
  **`specjudge --print-schema`** — so a TypeScript, Go or shell consumer can target the
  contract without cloning the repo or reading Python ([#2], [#17]).
- `specjudge.api`, a documented public Python surface: `analyze()` runs the same
  pipeline as the CLI and returns a `Comparison`, `to_dict()` produces the same payload
  as `--json`, and the typed errors carry the CLI's exit codes so a caller can branch on
  the failure without parsing messages ([#2], [#17]).
- [`docs/api.md`](docs/api.md), listing exactly what semantic versioning covers — and
  what it deliberately does not ([#2], [#17]).

### Changed

- The README states the **Ollama 0.5.0+** requirement introduced in 0.2.0, which had
  only ever appeared in the changelog and in the error message, and documents the cited
  evidence the judge now has to provide.
- `data_state` semantics are spelled out in the README: an ungrounded dimension degrades
  a run to `scarce` even when all three artifacts are present.

### Fixed

- The HTML report advertised *Del vibe coding al Spec-Driven Development* as forthcoming,
  with no link, when it had been on sale since July, and omitted *Explora la Inteligencia
  Artificial* altogether. Both shipped that way in 0.1.4 and 0.2.0. The cause was the same
  list living in two places with nothing tying them together; a contract test now compares
  them and rejects a book that is both linked and marked as forthcoming.

### Compatibility

No breaking changes. `schema_version` is a new field, and adding one is additive by the
contract's own rules — a consumer written against the 0.2.0 payload keeps working
unchanged, it simply gains a version to pin against.

The public Python surface is `specjudge.api` and nothing else. Anything imported from
another `specjudge.*` module is internal and may change in any release, including patch
ones; if you were reaching into `specjudge.cli` for the serialiser, it now lives in
`specjudge.serialize` and is re-exported as `api.to_dict`.

## [0.2.0] - 2026-08-03

The judge now has to show its work. Every dimension it rates must cite the fragment of
your spec that supports it, and the citation is checked against the text it was actually
given — so a fluent explanation is no longer enough to pass for an assessment.

**This release has breaking changes. See [Migration](#migration-from-014) below.**

### Added

- The judge must cite a project fragment per dimension, and code verifies the fragment
  exists in the text it was given. A citation naming something absent invalidates the
  whole assessment rather than that one field ([#1], [#12]).
- `unsupported` as a peer value in the judge's answer vocabulary: a dimension it cannot
  ground is answered, not guessed. Ungrounded dimensions leave the fit calculation
  instead of quietly counting as low demand ([#1], [#12]).
- `demand` in `--json`, carrying the assessment, its evidence and a coverage summary. The
  profile was previously computed and discarded ([#1], [#12]).
- Evidence coverage in the terminal output, so the grounding is visible without `--json`
  ([#1], [#12]).
- `evidence.require_spans` in `data/rating-rules.yaml` — set it to `false` to rate without
  citations if your judge cannot manage the schema ([#1], [#12]).
- A judge evaluation corpus of twelve projects with expected profiles, covering
  well-specified, thin, task-less and adversarial specs ([#5], [#13]).
- A deterministic regression suite running in CI as its own `Judge regression` job:
  classification, frozen rankings and prompt invariants ([#5], [#13]).
- `scripts/eval_judge.py`, which runs the corpus against a real local judge and reports
  accuracy and abstention quality separately ([#5], [#13]).

### Changed

- **Ollama 0.5.0 or newer is required** for the default cited-assessment mode. The judge
  request now carries a JSON schema, which older versions reject ([#14], [#15]).
- Judge sampling is pinned (`temperature: 0`, fixed seed), so the same project and judge
  produce the same assessment twice. Two runs could previously recommend different models
  ([#5], [#13]).
- A project whose judge could not ground every dimension is reported as `scarce` rather
  than `sufficient`, with a warning naming the dimensions ([#1], [#12]).
- Fragment ids are offered to the judge without surrounding brackets, and citations are
  normalised before lookup ([#14], [#15]).
- The project constitution is amended to 3.1.0: changes to the judge prompt or the rating
  rules must be evaluated against the corpus ([#5], [#13]).

### Fixed

- Citations were impossible for 8B judges, the most common local setup. `format: "json"`
  guarantees valid JSON but not the requested shape, so the model returned the right
  ratings with `[true]` where a fragment id belonged, and every run was rejected with no
  recommendation. Measured on the corpus: `llama3.1` went from 0 of 9 usable cases to 9 of
  9, `devstral-small-2` from 5 of 9 to 9 of 9 ([#14], [#15]).
- An Ollama too old for structured outputs now produces an error naming the version
  requirement and both ways out, instead of a bare HTTP failure ([#14], [#15]).

### Migration from 0.1.4

**Upgrade Ollama to 0.5.0 or newer.** This is the one change that turns a working setup
into a failing one: the judge request now carries a JSON schema, and older versions reject
it. You will get exit code 3 with an error naming the requirement. If you cannot upgrade,
set `require_spans: false` (below).

**Expect some judges to be refused.** A judge that cannot cite evidence now fails loudly
rather than returning an unverified assessment:

| What the judge does | Result |
|---|---|
| Cites a fragment that does not exist | Exit 3, naming the dimension and the invented id |
| Answers `unsupported` for every dimension | Exit 2, no recommendation |
| Grounds some dimensions but not all | Exit 0, warning, `data_state` becomes `scarce` |

If your judge cannot manage this, add to `data/rating-rules.yaml`:

```yaml
evidence:
  require_spans: false
```

That restores 0.1.4 behaviour and loses the grounding check with it.

**If you script against `--json`:** the schema gains a `demand` key — additive, nothing
was removed. But `data_state` can now be `scarce` on a project that reported `sufficient`
in 0.1.4, when the judge grounds only part of its assessment. `price_stale` is unchanged
and still means "this entry carries no date", not "this price is old".

**If you compare runs:** results are now deterministic for a given project, judge and
catalog. A recommendation that used to vary between runs will settle on one answer — which
may not be the one you saw last time.

## [0.1.4] - 2026-07-30

Two things stop going stale on their own: the prices in the catalog, and the
example in the README.

### Added

- Warn when the catalog's prices have aged past a threshold. The warning names how
  many entries are stale and the age of the oldest, rather than just asserting that
  the catalog is old ([#6], [#9]).
- `catalog_freshness.max_age_days` in `data/rating-rules.yaml`, defaulting to 90
  days. Tuning it is a data edit, no Python. A missing, malformed or non-positive
  value falls back to the default rather than stopping a recommendation ([#6], [#9]).
- `examples/task-manager/`, a small CRUD spec checked into the repo, so the README
  example can be run by the reader instead of taken on faith ([#7], [#10]).
- `scripts/render_example.py`, which regenerates the README's worked example from
  the live catalog, plus a contract test that fails when the two drift apart
  ([#7], [#10]).
- A Roadmap section and a link to the walkthrough video in the README.

### Changed

- The README's front-page sample is now generated from `data/models.yaml` instead of
  being hand-written. It runs against `examples/task-manager`, shows an `overkill`
  row, and quotes a cost gap computed from the catalog ([#7], [#10]).
- `CONTRIBUTING.md` tells catalog contributors to regenerate that block, and
  documents the new freshness knob.
- The shipped catalog is now held to its own freshness bar by a contract test, so a
  neglected catalog fails CI instead of shipping a confidently outdated
  recommendation ([#6], [#9]).

### Fixed

- Warnings are printed whatever the project's data state. They were gated on
  `scarce`, which silently swallowed catalog warnings on healthy projects — exactly
  the runs where the price data is actually used. The pre-existing
  "no `pricing_date`" warning had never been visible on a `sufficient` project
  either ([#9]).

### Compatibility

No breaking changes; upgrading needs no action. The `--json` contract is unchanged,
including `price_stale`, which still means "this entry carries no date" and **not**
"this price is old" — the two are reported separately and deliberately.

One behavioural change worth knowing if you scrape the terminal output rather than
using `--json`: warnings now appear on `sufficient` projects, where previously
nothing was printed above the table.

## [0.1.3] - 2026-07-28

Catalog-only release: no code, CLI or schema changes.

### Added

- Claude Fable 5 and Claude Opus 5; Gemini 3.6 Flash and Gemini 3.5 Flash-Lite;
  GPT-5.4 mini; Kimi K3 (new `Kimi` family in the report filters); DeepSeek V4 Pro.

### Changed

- GPT-4.1 nano replaced by GPT-5.4 nano as the budget floor. Prices verified against
  provider sources; only entries actually re-checked carry a bumped `pricing_date`.

### Removed

- Claude Opus 4.8, Gemini 3.5 Flash and DeepSeek V3, each superseded by a newer
  entry at the same or a better rate.

## [0.1.2] - 2026-07-21

### Added

- Filter the HTML report by model family, with a count per family.
- An "open source only" toggle for models with downloadable, self-hostable weights.
- A running "showing X of Y models" count.

Both facts live in `data/models.yaml`, so correcting a misfiled model is a one-line
PR. The report remains a single self-contained HTML file that loads nothing from the
network.

## [0.1.1] - 2026-07-20

First public release. Reads Spec-Driven Development artifacts, estimates how
demanding the work is with a judge running locally through Ollama, and ranks a
community-maintained catalog by how well each model **fits** the job.

### Added

- Gold/silver/bronze podium in the terminal plus a self-contained HTML report.
- Fit-based recommendation: price is shown for every model but never overrides fit.
- Models, prices and rating rules in editable YAML, so contributing needs no Python.
- Explicit degradation with distinct exit codes when project data is insufficient,
  the judge is unavailable, or the catalog is empty.

[Unreleased]: https://github.com/JoaquinRuiz/SpecJudge/compare/v0.9.0...HEAD
[0.9.0]: https://github.com/JoaquinRuiz/SpecJudge/compare/v0.8.0...v0.9.0
[0.8.0]: https://github.com/JoaquinRuiz/SpecJudge/compare/v0.7.1...v0.8.0
[0.7.1]: https://github.com/JoaquinRuiz/SpecJudge/compare/v0.7.0...v0.7.1
[0.7.0]: https://github.com/JoaquinRuiz/SpecJudge/compare/v0.6.1...v0.7.0
[0.6.1]: https://github.com/JoaquinRuiz/SpecJudge/compare/v0.6.0...v0.6.1
[0.6.0]: https://github.com/JoaquinRuiz/SpecJudge/compare/v0.5.5...v0.6.0
[0.5.5]: https://github.com/JoaquinRuiz/SpecJudge/compare/v0.5.4...v0.5.5
[0.5.4]: https://github.com/JoaquinRuiz/SpecJudge/compare/v0.5.3...v0.5.4
[0.5.3]: https://github.com/JoaquinRuiz/SpecJudge/compare/v0.5.2...v0.5.3
[0.5.2]: https://github.com/JoaquinRuiz/SpecJudge/compare/v0.5.1...v0.5.2
[0.5.1]: https://github.com/JoaquinRuiz/SpecJudge/compare/v0.5.0...v0.5.1
[0.5.0]: https://github.com/JoaquinRuiz/SpecJudge/compare/v0.4.0...v0.5.0
[0.4.0]: https://github.com/JoaquinRuiz/SpecJudge/compare/v0.3.1...v0.4.0
[0.3.1]: https://github.com/JoaquinRuiz/SpecJudge/compare/v0.3.0...v0.3.1
[0.3.0]: https://github.com/JoaquinRuiz/SpecJudge/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/JoaquinRuiz/SpecJudge/compare/v0.1.4...v0.2.0
[0.1.4]: https://github.com/JoaquinRuiz/SpecJudge/compare/v0.1.3...v0.1.4
[0.1.3]: https://github.com/JoaquinRuiz/SpecJudge/compare/v0.1.2...v0.1.3
[0.1.2]: https://github.com/JoaquinRuiz/SpecJudge/compare/v0.1.1...v0.1.2
[0.1.1]: https://github.com/JoaquinRuiz/SpecJudge/releases/tag/v0.1.1
[#6]: https://github.com/JoaquinRuiz/SpecJudge/issues/6
[#7]: https://github.com/JoaquinRuiz/SpecJudge/issues/7
[#9]: https://github.com/JoaquinRuiz/SpecJudge/pull/9
[#10]: https://github.com/JoaquinRuiz/SpecJudge/pull/10
[#1]: https://github.com/JoaquinRuiz/SpecJudge/issues/1
[#5]: https://github.com/JoaquinRuiz/SpecJudge/issues/5
[#12]: https://github.com/JoaquinRuiz/SpecJudge/pull/12
[#13]: https://github.com/JoaquinRuiz/SpecJudge/pull/13
[#14]: https://github.com/JoaquinRuiz/SpecJudge/issues/14
[#15]: https://github.com/JoaquinRuiz/SpecJudge/pull/15
[#17]: https://github.com/JoaquinRuiz/SpecJudge/pull/17
[#11]: https://github.com/JoaquinRuiz/SpecJudge/issues/11
[#18]: https://github.com/JoaquinRuiz/SpecJudge/pull/18
[#19]: https://github.com/JoaquinRuiz/SpecJudge/issues/19
[#20]: https://github.com/JoaquinRuiz/SpecJudge/pull/20
[#2]: https://github.com/JoaquinRuiz/SpecJudge/issues/2
[#16]: https://github.com/JoaquinRuiz/SpecJudge/issues/16
[#21]: https://github.com/JoaquinRuiz/SpecJudge/pull/21
[#22]: https://github.com/JoaquinRuiz/SpecJudge/pull/22
[#3]: https://github.com/JoaquinRuiz/SpecJudge/issues/3
[#23]: https://github.com/JoaquinRuiz/SpecJudge/issues/23
[#24]: https://github.com/JoaquinRuiz/SpecJudge/pull/24
[#25]: https://github.com/JoaquinRuiz/SpecJudge/pull/25
[@rmarable]: https://github.com/rmarable
[#27]: https://github.com/JoaquinRuiz/SpecJudge/issues/27
[#28]: https://github.com/JoaquinRuiz/SpecJudge/pull/28
[#29]: https://github.com/JoaquinRuiz/SpecJudge/issues/29
[#31]: https://github.com/JoaquinRuiz/SpecJudge/pull/31
[#30]: https://github.com/JoaquinRuiz/SpecJudge/issues/30
[#32]: https://github.com/JoaquinRuiz/SpecJudge/pull/32
[#33]: https://github.com/JoaquinRuiz/SpecJudge/issues/33
[@sabelaV]: https://github.com/sabelaV
[@lweis-83]: https://github.com/lweis-83
[@Yurii201811]: https://github.com/Yurii201811
[#35]: https://github.com/JoaquinRuiz/SpecJudge/issues/35
[#4]: https://github.com/JoaquinRuiz/SpecJudge/issues/4
[#38]: https://github.com/JoaquinRuiz/SpecJudge/issues/38
[#41]: https://github.com/JoaquinRuiz/SpecJudge/issues/41
[#44]: https://github.com/JoaquinRuiz/SpecJudge/issues/44
[#48]: https://github.com/JoaquinRuiz/SpecJudge/pull/48
[#49]: https://github.com/JoaquinRuiz/SpecJudge/issues/49
[#52]: https://github.com/JoaquinRuiz/SpecJudge/issues/52
[#53]: https://github.com/JoaquinRuiz/SpecJudge/pull/53
