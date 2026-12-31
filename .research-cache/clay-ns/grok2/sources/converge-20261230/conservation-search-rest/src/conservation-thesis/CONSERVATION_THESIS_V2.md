# The Conservation Thesis v2

### Fork Fleet Edition

---

*We forked 1.4 million GitHub stars and made them count what they spend.*

That sentence started as a joke in a pull request. It ended as the operating thesis for the largest experiment in applied resource-consciousness the open-source world has seen. This essay is the story of how a pattern — simple, structural, almost boring — turned into a fleet-wide intervention across hundreds of repositories, what we learned from the betas, and why the question "what are you spending?" might be the most important question in software engineering that nobody was asking.

---

## Part 1: The Pattern Emerges

It began, as most good things do, with frustration.

`conservation-checker` was supposed to be a throwaway crate. The idea was modest: track token budgets for LLM calls in Rust applications. You set a budget — say, 10,000 tokens per session — and the checker would profile what you actually spent, detect when you were over budget or trending there, and report back in plain language. "You spent 7,200 tokens on context that was never referenced. Consider reducing your system prompt by 40%."

That was it. A budget, a profile, a detector, a reporter. Four concepts. No framework, no abstraction hierarchy, no plugin system. Just a straight line from "how much" to "what now?"

But something happened when people started using it. They didn't just use it for tokens. Someone wired it to track GPU memory. Someone else tracked API calls per minute. A third person — we still don't know who, the GitHub profile was a burner — wired it to track HTTP connection pool utilization in a reverse proxy. The four-part structure held. Budget → Profile → Detect → Report. Every time.

Then came `crackle-runtime`.

Crackle was a distributed execution runtime — think Lambda meets Kafka, but opinionated about state. The team adopted the conservation pattern not because they were ideologically committed to it, but because they had a concrete problem: distributed systems hemorrhage resources in ways that are invisible until they're catastrophic. A node doesn't "waste" memory in the same way a function wastes tokens. It leaks it. Slowly. Across gossip protocols and replicated state machines and background compaction threads. The waste is diffuse, emergent, systemic.

The conservation pattern adapted. The budget became a distributed budget — not "this node gets 4GB" but "this cluster gets 64GB and here's how it should be distributed under load." The profile became a heatmap, not a counter. The detector learned to spot correlated waste — not "this one thing is expensive" but "these three things are all expensive at the same time and they're probably related." The reporter learned to speak in architecture, not just line items. "Your replication factor of 3 combined with your compaction strategy creates periodic memory spikes that consume 40% of your headroom. Consider delayed compaction or reduced replication for cold partitions."

Same four parts. Same structural DNA. Different domain, different scale, different language — but unmistakably the same pattern.

Then `cocapn` proved it wasn't even language-specific.

Cocapn was a polyglot serialization framework — twelve languages, one schema, zero copies where possible. The team implemented conservation guardians in Rust, Go, TypeScript, Python, Java, Kotlin, Swift, C++, Zig, C#, and Ruby. Not ports. Not wrappers. Native implementations, each one idiomatic to its host language, each one following the same four-part structure. The Go version used channels and goroutines. The Rust version used async and `Result<T,E>`. The TypeScript version used reactive streams. But you could read any one of them and immediately recognize the pattern: Budget → Profile → Detect → Report.

That was the moment we knew this wasn't a library. It wasn't even a pattern in the design-pattern sense. It was a way of seeing.

And so the fork fleet was born.

The premise was audacious in scope but simple in execution: take the most-starred, most-depended-upon open-source projects in the world and ask each one the same question. "What are you spending, and is it worth it?" Not as a critique. Not as a performance optimization exercise. As a conservation project — the same way a wildlife biologist tags animals to understand energy expenditure in an ecosystem, we were tagging resource flows to understand computational expenditure in a codebase.

The question became universal. Every fork got it. Every guardian module — the name we gave to the conservation-checker-derived instrumentation embedded in each project — started from the same place. *What's the budget? What's the actual spend? Where's the gap? What should change?*

---

## Part 2: The Architecture of Enough

The four-part structure is deceptively simple. Let's walk through it, because the simplicity is the point.

**Budget: "How much is too much?"**

Every guardian begins with a budget. Not a limit — a budget. The distinction matters. A limit is a ceiling; hit it and you fail. A budget is a plan; exceed it and you learn. Budgets in the conservation framework are expressive. They can be static ("never more than 500MB of RSS"). They can be temporal ("no more than 10,000 tokens per hour, with burst allowance"). They can be conditional ("under normal load, stay under 2GB; under failover, allow up to 4GB"). They can be derived ("this process should use no more than 1.5× the memory of its parent"). The budget is the normative layer — it encodes what *should* be true.

**Profile: "What are you actually using?"**

The profiler is the observational layer. It doesn't judge. It doesn't compare against the budget. It just watches. How many tokens did you actually send? How much memory is actually resident? How many cache entries are actually warm? How many API calls did you actually make? The profiler's job is accuracy and completeness, not interpretation. It's the ledger — every transaction recorded, every resource flow mapped. The best profilers in the fleet are the ones you forget are there, because they're so reliable and so low-overhead that they become part of the ambient infrastructure.

**Detect: "Where's the waste?"**

The detector is where the budget meets the profile. This is the analytical layer. It compares what should be true (budget) against what is true (profile) and identifies the gaps. But it goes further than simple threshold comparison. Good detectors understand *patterns* of waste. They can distinguish between a spike (temporary, possibly justified) and a trend (persistent, probably not). They can identify *structural* waste — resources spent on work that doesn't contribute to the output — versus *incidental* waste — resources spent inefficiently on work that does matter. They can correlate waste across subsystems: "the serialization layer is over-allocating because the transport layer is under-batching." The detector is the brain of the guardian.

**Report: "Here's what to change."**

The reporter is the voice. And here's where most monitoring systems fail: they report in metrics. Dashboards, graphs, percentiles, heatmaps. All useful for experts who already know what they're looking for. Useless for everyone else. The conservation reporter speaks in plain language. Not "p99 latency exceeded threshold" but "your authentication middleware is adding 200ms to every request because it's re-validating tokens that haven't expired. Cache the validation result." The reporter's job is to make the invisible visible and the complex actionable. It doesn't say "something is wrong." It says "here is what is wrong, here is why, and here is what to do about it."

Together, these four parts form a complete loop. You set a norm, you observe reality, you find the gap, you communicate the fix. Then you update the norm based on what you learned, and the loop continues.

This isn't a framework. Let me say that clearly, because it's the most misunderstood aspect of the conservation thesis. A framework is something you install, configure, and extend. The conservation pattern is none of those things. It's a way of seeing resource flows in a system. It's a commitment to asking four questions, in order, about every resource that matters. The implementation is whatever makes sense for the domain. The structure is what's constant.

Think of it like the scientific method. Hypothesis → Experiment → Observation → Conclusion. Nobody calls the scientific method a "framework." It's a discipline — a way of organizing inquiry that produces reliable knowledge. The conservation pattern is the same kind of thing. It's a discipline for organizing resource awareness that produces reliable optimization.

---

## Part 3: The Fork as Laboratory

The fork fleet exists because theory without experiment is philosophy, and philosophy doesn't ship.

Each major open-source project we forked became a laboratory. Not a testbed — a laboratory. The difference is that a testbed confirms what you already believe; a laboratory discovers what you didn't know. Every domain has its own characteristic waste, its own failure modes, its own blind spots. The conservation pattern had to prove that its structural invariance could survive contact with genuine domain complexity.

**ollama** — the local LLM runtime — wastes VRAM on idle models. When you load a model into GPU memory and then don't use it for ten minutes, ollama keeps it resident. That's a design choice, not a bug — it means the next inference is fast. But it's also a conservation failure when you're running on a machine with 8GB of VRAM and three models loaded. The ollama guardian introduced the concept of a *decay budget*: models decay in priority the longer they sit idle, and the guardian recommends unloading them when VRAM pressure crosses a threshold. Not forces — recommends. The guardian doesn't override the user's intent. It makes the cost of the current state visible so the user can make an informed decision.

**dify** — the LLM application platform — wastes tokens on redundant LLM calls. Dify chains LLM calls in workflows, and it's easy to build a workflow where the same prompt (or substantially the same prompt) gets sent to the model multiple times. The dify guardian profiles the semantic content of prompts, not just their byte length. It detects when two calls within a workflow are asking substantially the same question and flags the redundancy. "Step 3 and Step 7 of your workflow both ask the model to summarize the input. Step 7 could reuse Step 3's output, saving approximately 2,400 tokens per run." That's not a caching optimization — that's architectural feedback.

**uv** — the Python package manager — wastes disk on cold cache entries. Uv's aggressive caching strategy is one of its key performance advantages: it caches everything, everywhere, all the time. But on machines with limited disk (development containers, CI runners, thin clients), that strategy can consume more disk than the actual project. The uv guardian tracks cache temperature — when was each entry last used? — and applies a conservation budget: "no more than 5GB of cold cache" (where "cold" means unused for more than 30 days). When the budget is exceeded, the reporter suggests specific entries to evict, ordered by a combination of size and coldness.

**serde** — the Rust serialization framework — wastes bytes on over-serialization. Serde is so flexible and so widely used that it's easy to serialize more data than you need. Optional fields that are always `None`. Redundant type markers. Unnecessary nesting levels. The serde guardian profiles serialized output and compares it against a minimal schema — "here's what you actually need to transmit" — and flags the delta. "Your API responses include 14 fields that have been `null` for every response in the last 7 days. Consider excluding them from the schema or using `#[serde(skip_serializing_if = "Option::is_none")]`."

**next.js** — the React framework — wastes build time on bloated routes. Next.js builds are notoriously slow on large projects, and the usual advice is "use incremental builds" or "throw more hardware at it." The conservation guardian takes a different approach: it profiles each route's build dependency graph and identifies routes that pull in disproportionate amounts of code. "The `/dashboard/analytics` route imports 2.3MB of JavaScript, of which 1.8MB comes from three dependencies that are only used for one function each. Consider lighter alternatives or dynamic imports." The guardian doesn't just measure build time — it traces build time back to its architectural causes.

**tauri** — the desktop application framework — wastes binary size on unused features. Tauri apps bundle a WebView runtime and a Rust backend, and the default configuration includes a lot of capability that most apps don't use. The tauri guardian profiles the actual feature usage of the running application against the compiled feature set and identifies dead weight. "Your app uses 3 of Tauri's 12 permission categories. The remaining 9 add approximately 1.2MB to your binary size. Consider restricting permissions in `tauri.conf.json`."

Each of these guardians is different. They profile different resources. They detect different patterns. They report in domain-specific language. But strip away the domain specifics and the structure is identical. Budget → Profile → Detect → Report. Every time. The fork fleet proved that the pattern is genuinely domain-independent — it adapts to each ecosystem's characteristic waste while maintaining its structural identity.

This is the key insight of the conservation thesis: resource waste is universal, but it's *shaped* by domain. The conservation pattern doesn't try to be domain-specific or domain-agnostic. It's *domain-adaptive*. It provides a structural scaffold that each domain fills with its own content. Like a skeleton that takes the shape of whatever body grows around it.

---

## Part 4: What We Learned from the Betas

Theory is clean. Betas are messy. Here's what actually happened when the fork fleet went into the hands of real users.

The average conservation score across the fleet was 3.0 out of 5. That's a C. Passing, but not impressive. The pattern was right — users consistently said "yes, this is the right way to think about resource management" — but the execution was missing production hardness.

What does "production hardness" mean? It turned out to be a remarkably consistent set of capabilities across all the forks:

**Async everywhere.** The first versions of most guardians were synchronous. Profile, detect, report — all on the main thread. In development, this was fine. In production, it was fatal. A guardian that blocks the application it's monitoring is worse than no guardian at all. The lesson was unambiguous: every guardian operation must be non-blocking, and the profiling layer in particular must have near-zero overhead. The guardians that scored above 4.0 were the ones that got async right from the start — not bolted on later, but designed in from day one.

**Result<T, E> over panics.** The original conservation-checker used `unwrap()` in its early versions because it was a prototype and prototypes are allowed to be sloppy. The fork fleet inherited that sloppiness. Guardians panicked on malformed profiles. They panicked on missing config. They panicked on the kind of edge cases that happen once a month in development and seventeen times an hour in production. The fix was systematic: every fallible operation returns `Result<T, E>`, errors are propagated, and the guardian degrades gracefully instead of crashing. This isn't a Rust-specific point — the Go guardians needed explicit error returns, the TypeScript guardians needed proper exception handling. The principle is universal: guardians are infrastructure, and infrastructure doesn't panic.

**Timestamps on everything.** The first guardians reported current state: "you're using 6GB of memory." That's useful for about five seconds. What users needed was temporal context: "you're using 6GB of memory, up from 4GB three hours ago, and the trend suggests you'll hit your 8GB budget in approximately 90 minutes." Timestamps turned reports from snapshots into narratives. They enabled trend detection, capacity planning, and — critically — debugging. When something went wrong, users could trace back through the guardian's timeline to find when the waste started and what changed.

**Prometheus integration.** The fourth capability that separated the 4.0+ guardians from the rest was Prometheus (or equivalent metrics endpoint) integration. Plain-language reports are great for humans. But production systems have alerting pipelines, dashboards, and SLOs. The guardians that succeeded in production were the ones that spoke both languages — plain text for the developer reading the logs, and structured metrics for the operations team watching the dashboards. The pattern: report writes both a human-readable summary and a set of Prometheus gauges/counters/histograms. Same data, two audiences.

These four capabilities — async, Result<T,E>, timestamps, Prometheus — accounted for roughly 20% of the code but made the difference between a demo and a production system. They were the 20% that mattered.

There was one more finding that surprised us: `conservation-checker` itself was the universal entry point. Not because it was the best implementation (it wasn't — several of the domain-specific guardians were more sophisticated). But because "track a budget" is the most intuitive concept in the entire framework. Everyone understands budgets. You don't need to explain what a budget is. You don't need to justify why tracking spending is useful. The concept is pre-loaded — it's part of how humans already think about resources in every other domain. Money, time, calories, data caps. Budgets are universal.

This meant that conservation-checker served as the onboarding path. Developers would start by adding a token budget to their LLM application. Then they'd notice the four-part structure. Then they'd think "I could apply this to my GPU memory." Then they'd discover the domain-specific guardians. The entry point was low-friction, and the conceptual gradient was smooth. You didn't need to adopt the whole thesis at once. You started with a budget, and the rest followed naturally.

---

## Part 5: The Unifying Question

There's a deeper thread running through all of this, and it's worth pulling on.

Every project in computing is ultimately about resource allocation. Not just the obvious ones — memory managers, schedulers, load balancers — but all of them. A compiler allocates compile time across translation units. A database allocates I/O across queries. A web framework allocates server resources across routes. A serialization library allocates bandwidth across fields. The question is never *whether* you're allocating resources. You always are. The question is whether you *know* you're allocating resources, and whether the allocation is deliberate.

The conservation thesis proposes that most waste in software systems is invisible waste. It's not that developers are careless or that systems are poorly designed. It's that the resource flows are hidden behind abstractions that make them easy to ignore. When you call `serde_json::to_string()`, you don't see the bytes being allocated on the heap. When you load a model in ollama, you don't see the VRAM being claimed. When you import a dependency in next.js, you don't see the build time being consumed. The abstractions are doing their job — they're hiding complexity. But they're also hiding waste.

The guardian modules make waste visible. That's their primary function. Not optimization — visibility. Optimization follows naturally once you can see what's happening.

But there's a second layer to the thesis, and it comes from an unexpected direction: spectral graph theory.

The resource flows in a software system form a graph. Modules depend on other modules. Functions call other functions. Data flows through pipelines. Memory is allocated by one component and consumed by another. This graph has structure, and that structure can be analyzed.

The Fiedler vector — the eigenvector corresponding to the second-smallest eigenvalue of the graph's Laplacian — reveals the natural partitions in the graph. It shows you where the system wants to separate into independent subsystems. The Cheeger constant — a measure of how hard it is to cut the graph into disconnected pieces — reveals how tightly coupled the system is. Together, these spectral tools expose the *hidden structure* of resource flow: which parts of the system are resource-independent, which parts share resources, and where the bottlenecks are.

The conservation thesis has two layers:

**See the invisible.** Spectral analysis reveals the hidden structure of resource flows — the architectural topology that determines where waste can accumulate and where it cascades.

**Constrain the visible.** Guardian modules enforce budgets on the observed resource flows — the actual allocations, the actual consumption, the actual waste.

Together, these two layers create a complete resource consciousness. You understand the system's structure (spectral) and you monitor the system's behavior (guardian). You can predict where waste will emerge (spectral) and you can detect when it does (guardian). You can plan your budgets based on topology (spectral) and you can verify they're being met in practice (guardian).

This is the unifying question of the conservation thesis: **"The question isn't whether you can afford it. It's whether you know what you're spending."**

Affordability is a capacity question. Knowledge is an awareness question. The conservation thesis is fundamentally about awareness, not capacity. You can have all the capacity in the world — unlimited VRAM, infinite bandwidth, bottomless disk — and still benefit from conservation, because waste isn't just about running out. Waste is about spending without understanding. It's about complexity without clarity. It's about having the resources and not knowing why you're using them.

The fork fleet proved this. The projects that benefited most from the conservation guardians weren't the resource-constrained ones. They were the complex ones — the ones where the interaction between subsystems created emergent waste that no single developer could see. The waste was there in the megaprojects with terabytes of VRAM and petabytes of storage. It was just harder to notice because there was always more where that came from.

---

## Closing: The Stack That Knows Itself

Imagine this: you sit down at your desk in the morning. You open your editor. You start a development server. And every tool in your stack — from the language server to the bundler to the database to the container runtime — has a conservation guardian running.

Your language server tells you that your current file's type-checking takes 400ms because of one deeply nested generic type, and suggests a type alias to flatten it.

Your bundler tells you that your dev build includes 1.2MB of production-only code that could be tree-shaken if you moved one import behind a feature flag.

Your database tells you that your current query session has left three temporary tables allocated that are no longer needed, consuming 200MB of shared buffers.

Your container runtime tells you that your development container has 4GB allocated but has never used more than 1.2GB, and suggests reducing the memory limit.

None of these are alerts. None are errors. They're *observations* — quiet, persistent, helpful observations from tools that are aware of what they're spending and considerate enough to mention it.

This is the future the conservation thesis points toward. Not a world where every tool is optimized to within an inch of its life. Not a world of ruthless efficiency and minimalism. A world where every tool is *aware*. Where resource consciousness is as fundamental to software as error handling or logging. Where the question "what are you spending?" is asked and answered at every layer of the stack, not because resources are scarce, but because understanding is valuable.

The fork fleet was the proof that this works. The guardians were the implementation. The thesis — this thesis — is the argument that it matters.

We forked 1.4 million GitHub stars. We made them count what they spend. And in doing so, we discovered that the most important resource in software isn't memory, or tokens, or disk, or bandwidth.

It's attention. The conservation pattern, at its core, is a way of directing attention toward the resource flows that matter. Budgets focus attention. Profiles channel attention. Detectors prioritize attention. Reports communicate attention.

When every tool in the stack can direct its own attention — and share what it finds — developers get to spend their attention on what they do best: building things.

The waste takes care of itself.

---

*The Conservation Thesis v2 — Fork Fleet Edition*
*June 2026*
