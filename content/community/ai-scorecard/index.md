---
title: "AI in Galaxy: the GCC2026 fishbowl scorecard"
---

<div class="alert alert-warning trim-p" role="alert">

**Draft — not yet reviewed by feature owners.** Prepared for the February 2027
[Galaxy Community Call](/community/community-calls/). Statuses below are inferred from public
artifacts; rows marked *(unconfirmed)* need an owner to confirm or correct them.

</div>

<div class="alert alert-warning trim-p" role="alert">
Also, yes, this was mostly written by Claude, but it is just a draft.
</div>

Compiled 2 December 2026 from the [GCC2026 fishbowl summary](/news/2026-07-09-gcc2026-fishbowl-summary/),
the 26.0 and 26.1 release announcements, the `release_26.2` branch, the
[AI agent admin documentation](https://docs.galaxyproject.org/en/master/admin/ai_agents.html),
and the public galaxyproject repositories.

## How to read this

At GCC2026 in Clermont-Ferrand, the community spent a fishbowl session on how Galaxy should adopt AI.
It closed with a list of concrete next steps and, deliberately, no consensus position. This document
takes that list and asks one question of each item: **what happened?**

Status values: **Shipped** · **Partial** · **Not started** · **Contested** (built, but not in the shape
the fishbowl asked for).

Every status below needs confirmation from whoever owns the work. Rows marked *(unconfirmed)* are
inferred from public artifacts only — if you know better, correct them before the call rather than
during it.

---

## Three surfaces, not one

Much of the disagreement at GCC2026 turned on *where* the AI is, and the rows below only make sense
once that is settled. Galaxy's AI work spans three surfaces with different owners, different model
choices, and different degrees of project responsibility.

**A — In Galaxy.** GalaxyAI, GalaxyWizard, the notebook assistant, Vintent. These run server-side,
are configured by the instance administrator through `inference_services`, and answer inside Galaxy's
own interface. The administrator picks the provider and the model; the user takes what they are given.
This is the surface the fishbowl meant when it warned that AI appearing inside Galaxy "carries a
different level of responsibility" — a user may reasonably read an answer here as Galaxy endorsing it.

**B — Galaxy as a server.** The built-in MCP endpoint (`enable_mcp_server`, 26.1+) and the ordinary
REST API. No AI runs in Galaxy on this surface: Galaxy exposes operations, outside clients drive them,
and everything routes through the normal service layer with the same authorization and validation as
any other client.

**C — Client-side harnesses.** Orbit, and equally Claude Code, Codex, Antigravity, Cursor, Pi or
Claude Desktop with `galaxy-mcp` and `galaxy-skills` installed. These run on the user's own machine
and drive surface B.

**Orbit is a harness, not an agent**, and that distinction runs through every row below. Orbit supplies
the loop, the approval gates, the `notebook.md` record, the Galaxy routing and the skills. It does not
supply the intelligence. The model comes from whatever provider the user configures with their own
key — Anthropic, OpenAI, Google, DeepSeek, an existing ChatGPT subscription, or a local open-weight
model. "Using Orbit" therefore covers a very wide range of models, chosen and paid for by the user,
over which the Galaxy Project exercises no control and carries no cost.

A fourth, smaller surface is project infrastructure: `gxy-tool-bot` runs in GitHub Actions against
whatever model the consuming repository configures, gated on maintainer approval.

Each row below names the surfaces it applies to. Several of the sharpest disagreements change shape
once the surface is named — and one of them, the admin control question, turns out to have been asked
about the wrong lever.

---

## Part 1 — What shipped since the fishbowl

### Galaxy releases

| Release | Status | AI-related content |
|---|---|---|
| **26.0** (March 2026) | Released | **GalaxyAI** built-in assistant (conversational help, error analysis guidance, tool recommendations, GTN training discovery, "extensible agent framework"); **AI-assisted notebooks** with JupyterLite; **Vintent** natural-language-to-visualization in a versioned Pyodide runtime; ToolShed search redesign; workflow error navigation (clickable failure paths, precise step hints) |
| **26.1** (July 2026) | Released | **Galaxy Notebooks** (history as living notebook, GalaxyAI works in-notebook with that notebook's context); **GalaxyAI specialized agents** — context-aware dockable panel, purpose-built agents for error analysis, tool recommendations, GTN tutorials and IWC workflows, clarifying questions instead of guessing, report drafting, verified-container resolution for custom tools, **each answer labeled with the agent that produced it**; **MCP server** — any MCP client can drive Galaxy, routed through the normal service layer with the same authorization, **disabled by default** (`enable_mcp_server`); favorite/recent tools panel; hardened access control for user-defined tools |
| **26.2** | Branch cut; milestone due 14 Oct 2026, 1392 closed / 6 open; user-facing announcement not yet written | **No AI features.** The admin notes cover completion notifications, workflow `when` expression compatibility, Singularity/Apptainer home directories, and the Python 3.11 floor. Worth saying out loud: after two AI-heavy releases, the third ships none. |

### Related projects

| Project | Since | Surface | What it is |
|---|---|---|---|
| **galaxy-mcp** | Mar 2025 | C → B | Python and TypeScript MCP servers over the Galaxy API (48 operations: histories, datasets, tools, IWC workflows, UDTs, pages), held to a shared contract with golden-result replay; optional OAuth sign-in; optional verified BioContainers resolution |
| **galaxy-skills** | Dec 2025 | C | Curated skills teaching agents to use Galaxy well — explicitly framed as "guardrails preventing LLMs from doing crazy things" and keeping work on-graph |
| **Orbit** | Feb 2026 | C | Galaxy's own *harness*: desktop app and CLI built on Pi.dev, running whatever model the user configures. A git-tracked `notebook.md` is the durable record — exploration, plans, executed steps, interpretations. Plans are drafted in chat and **wait for explicit approval**, then parameter review, before execution; each step is tagged `[galaxy]`/`[local]`/`[hybrid]`/`[remote]`; running invocations tracked in-notebook as YAML |
| **Foundry** + **foundry-pattern** | Apr / Jun 2026 | C | Workflow knowledge base that compiles into frozen, inspectable skill artifacts with provenance. Keeps upstream systems authoritative, traces every reference to curated IWC exemplars, validates with `gxwf` rather than prose caveats. 69 casts ship via `agentic-plugins` |
| **agentic-plugins** | Sep 2026 | C | One install path across Claude Code, Codex, Antigravity, Pi, Cursor, Claude Desktop and Orbit; public Q&A in the `Agents & UDTs` discussions category |
| **gxy-tool-bot** / **tools-iwc-lab** | Jul / Sep 2026 | CI | Agentic tool-wrapper generation gated on maintainer review: agent proposes a plan, **a maintainer applies `ready-to-implement`**, agent opens a PR. `tools-iwc-lab` is a sandbox, not a production tool repo |

---

## Part 2 — The scorecard

### 1. Guardrails and scope — **Partial** · *surfaces A and C*

*The ask: define what Galaxy AI should and should not do; don't present AI-generated conclusions as
Galaxy-endorsed; make AI assistance distinguishable from validated interpretation; keep humans
responsible for scientific judgment.*

**Built, in Galaxy (A).** 26.1 labels each answer with the agent that produced it, and asks a
clarifying question rather than guessing. The custom-tool agent resolves verified containers instead
of inventing one.

**Built, client-side (C).** Orbit will not execute a plan without explicit approval, twice — plan,
then parameters — and `galaxy-skills` exists specifically as guardrails. But these are *harness*
guardrails: they shape how the loop behaves, not what a model is capable of, and Galaxy cannot enforce
them on someone running a different client. A user with an API key and no skills installed is bounded
only by Galaxy's ordinary authorization.

**Gap (both).** There is no written statement of scope anywhere — nothing a user, instructor or
reviewer can point to that says what Galaxy's AI will and will not do. The engineering is more
conservative than the policy, because there is no policy. A scope statement would also have to say
whether it speaks only for surface A, or also for the harnesses the project itself ships.

**Also (A).** All registered agents are enabled together when the AI system is active; the admin docs
describe no way to run, say, error analysis without the custom-tool agent. *(unconfirmed — worth asking
whether per-agent control is planned)*

### 2. Auditability and provenance — **Partial, and the largest gap** · *A and C diverge sharply*

*The ask: record whether AI was used, which model or agent, the prompt, what sources it relied on,
what the user changed afterwards, and whether the suggestion was accepted, modified or rejected. The
motivating case was an instructor asking how to know what a student did.*

**In Galaxy (A).** Answers carry an agent label, and chat is persisted server-side in
`chat_exchange` and `chat_exchange_message` — so the instance holds a record, of undocumented scope,
retention and access.

**Client-side (C).** Orbit's `notebook.md` is the fullest answer that exists anywhere today: the plan,
the approval, the reasoning and the invocations, in git. But it lives in the user's working directory.
Galaxy never sees it, the instructor never sees it, and a different harness may keep nothing at all —
whatever a student did in Claude Code against usegalaxy.org leaves no trace beyond the jobs themselves.

**Both.** Every job an agent runs lands in a history with ordinary Galaxy provenance — tool and
version, container, command line, inputs, outputs, logs. That holds on surface B regardless of which
client drove it, and it is the strongest guarantee in this document.

**Gap.** Galaxy records that *a job ran*, not that *an agent proposed it*. There is no AI-assisted flag
on a history, dataset or workflow on any surface, so the instructor's question — what here was
AI-assisted? — still cannot be answered from inside Galaxy. Note the asymmetry: on surface C, Galaxy is
arguably the *only* place that question could ever be answered, because the client-side record is
beyond the reach of anyone but the user.

**Open question for owners.** The admin docs do not say what `chat_exchange` stores, who can read it,
how long it is kept, or whether storage can be disabled. That needs an answer before February, because
somebody will ask.

### 3. Source attribution — **Partial** · *A unclear, C strong*

*The ask: link AI answers back to GTN tutorials, tool documentation and forum posts; preserve credit
for the humans who wrote them. Foundry was named as an example of doing this well.*

**Built, client-side (C).** Foundry is built on exactly this principle — upstream authoritative,
provenance recorded, every reference traceable to a curated exemplar, casts frozen against a known
version. This is the best attribution story the project has, and it is on the surface Galaxy controls
least.

**Built, in Galaxy (A).** GalaxyAI surfaces GTN tutorials and IWC workflows through dedicated agents.

**Gap.** Whether GalaxyAI's conversational answers carry inline citations back to the GTN page, tool
doc or Help thread they drew on is not documented. *(unconfirmed — a demo would settle it in thirty
seconds and it is the single most-asked-about item in this section)*

### 4. Keeping community knowledge public — **Not started**

*The ask: have AI point users back to public forums; let users publish a decontextualized version of a
solved problem; turn unresolved AI conversations into draft Help posts; improve indexing so simple
lookups don't need an LLM.*

Nothing found. Conversations are stored in the database; no pipeline exists to turn any of them into
public knowledge.

This was among the strongest concerns raised at GCC2026 — that private AI chat quietly replaces the
public Q&A loop that trained the models in the first place — and it has the least to show. Saying so
plainly is more useful than finding something adjacent to claim.

### 5. Error interpretation — **Shipped**

*The ask: AI-assisted error interpretation in the bug/error reporting system; distinguish user error
from tool, infrastructure and admin problems; put more context in error logs.*

26.0 shipped error-analysis guidance and GalaxyWizard on failed job pages; 26.1 added a dedicated
`error_analysis` agent and a panel that knows which job you are looking at. 26.0 also improved the
non-AI path the fishbowl asked for: clickable failure paths into the exact failing step, including
inside subworkflows.

Outstanding: whether errors are *classified* (user / tool / infrastructure / known issue), and whether
the logs themselves now carry more context. *(unconfirmed)*

**Lead with this one.** It is the clearest case of the community asking for something and getting it.

### 6. AI-use guidance, ecological cost, model choice — **Partial / Contested** · *A and C answer differently*

*The ask: a "when to use AI and when not" guide; weigh ecological cost; use search or better indexing
where that suffices; prefer smaller, local, open or publicly funded models.*

**In Galaxy (A) — built, and under-advertised.** Galaxy's own agents run against **any
OpenAI-compatible endpoint**. The admin docs document Ollama, vLLM, LiteLLM and TACC endpoints
alongside OpenAI, Anthropic and Google, with per-agent `model`, `api_base_url`, `temperature` and
`max_tokens`. An instance that wants to run entirely on self-hosted open-weight models can, today.
That is a direct answer to one of the sharpest asks at the fishbowl, and very few people know it.

**In Galaxy (A) — contested.** The default when an admin doesn't choose is `gpt-4o-mini`, a US
commercial API. The capability points one way and the default points the other. This is a choice
Galaxy makes on the user's behalf, which is what makes it a project question rather than a personal
one.

**Client-side (C) — not Galaxy's choice to make.** Here the user brings the model and the key. Orbit's
own documentation points at Anthropic, OpenAI, Google and DeepSeek, or signing in with an existing
ChatGPT subscription; nothing stops a user pointing a harness at a local open-weight model instead.
There is no Galaxy default on this surface because there is no Galaxy-side configuration — and equally,
no Galaxy-side lever if the community were to conclude that some providers are unacceptable. The
strongest thing the project can do here is what it already does: ship skills, write documentation, and
choose which harnesses it endorses and bundles.

**The admin control question is about the wrong lever.** `enable_mcp_server` governs Galaxy's
*built-in* MCP endpoint only. The external `galaxy-mcp` servers — the ones Orbit, Claude Code, Codex
and the rest actually use — call the public REST API instead; the galaxy-mcp roadmap states this
directly ("the external servers call the public REST API; the built-in server calls in-process
services"). So an administrator who has left `enable_mcp_server` off has not stopped agents from
driving their instance: any user with an API key can still do so from any harness. Turning off surface
A and leaving surface B's built-in endpoint disabled are two different decisions, and neither of them
is a decision about surface C. Worth stating plainly on the call, because some admins believe
otherwise. *(The roadmap also anticipates the built-in server being on by default eventually, "the way
the API is.")*

**Not started (both).** No "when to use AI / when not" guide. No guidance on cost, rate limits, what
data leaves the instance, or user consent. On surface A the only opt-out is instance-level — configure
no credentials and the features are invisible — and there is no documented per-user opt-out.

### 7. Training — **Not started** *(unconfirmed — GTN should check this)*

*The ask: GTN-style training on responsible AI use — how to verify AI-assisted work, understand
limitations, avoid over-reliance, especially for students and junior developers.*

The GTN has an `ai4life` topic and machine-learning material, but those teach AI *methods*. A search
for responsible-AI-use or AI-literacy material returned nothing. The `galaxy-skills` and
`agentic-plugins` docs are installation instructions, not pedagogy.

Given how much of the fishbowl was about junior researchers and students, this is the gap most
disproportionate to the concern expressed.

### 8. Community incentives and keeping humans visible — **Partial, unmeasured**

*The ask: design AI features that encourage contribution rather than only consumption; keep humans
visible in support and development.*

`gxy-tool-bot` is a good example of the shape the fishbowl asked for: the agent proposes, a named
maintainer approves, the PR is reviewed like any other, and the experimental work lives in a sandbox
repo rather than in `tools-iuc`. The `Agents & UDTs` discussions category keeps questions public.

**Unmeasured.** Nobody is tracking whether Help forum volume, first-time contributions or support
answers have changed since 26.0. The fishbowl's central worry about community behaviour has no
instrumentation behind it, so in a year we will be arguing from anecdote again.

---

## Part 3 — Summary

| # | Fishbowl ask | Surface | Status |
|---|---|---|---|
| 5 | Error interpretation | A | **Shipped** |
| 1 | Guardrails and scope | A, C | **Partial** — engineering yes, policy no |
| 2 | Auditability and provenance | A, C | **Partial** — jobs yes, AI-assistance flag no |
| 3 | Source attribution | A, C | **Partial** — strong in Foundry (C), unclear in GalaxyAI (A) |
| 6 | Model choice | A | **Shipped** — local/open models supported; default is not one |
| 6 | Model choice | C | **Not applicable** — the user's choice, not Galaxy's |
| 6 | AI-use guidance | A, C | **Not started** |
| 4 | Keeping community knowledge public | A | **Not started** |
| 7 | Responsible-AI training | A, C | **Not started** |
| 8 | Community incentives | all | **Partial, unmeasured** |

## Part 4 — What this leaves for Montréal

Proposed as the agenda for the AI session at [GCC2027](/events/gcc2027/) (26 June – 1 July 2027), so
that session can settle questions rather than re-open them:

1. **Should Galaxy publish a written scope statement for its AI** — what it will and will not do, who
   owns it, and whether it speaks for the in-Galaxy assistant alone or also for the harnesses the
   project ships?
2. **What should the in-Galaxy default model be?** The capability to run open, local or publicly funded
   models exists. The default is a US commercial API. This is a values question, not a technical one,
   and it is the sharpest unresolved disagreement on this list. It applies to surface A only — on
   surface C there is nothing to decide, because the user decides.
3. **Should AI assistance be recorded in the history** the way everything else in Galaxy is? If yes,
   what is recorded, who can see it, and does it cover work driven from outside Galaxy — where Galaxy
   is the only party in a position to record anything at all?
4. **Does Galaxy owe anything back to the public knowledge commons** it is drawing on — and is anyone
   going to build it?
5. **What does "turning agents off" actually mean?** Surface A is governed by `inference_services`,
   the built-in MCP endpoint by `enable_mcp_server`, and external harnesses by neither. Should admins
   have a single, comprehensible lever — and should the project want one?
6. **Per-user opt-out**: should a user on an AI-enabled instance be able to turn it off for themselves?

## Owners needed before February

- Confirm or correct every *(unconfirmed)* row above.
- `chat_exchange` retention, access and disable story.
- Whether GalaxyAI answers cite their sources inline (demo it).
- GTN: is responsible-AI-use training planned?
- Someone to own the "when to use AI / when not" guide, or an explicit decision not to write one.
- Whether any admin-facing documentation states clearly that `enable_mcp_server` does not govern
  external harnesses. If not, that is a documentation bug worth fixing before February.
