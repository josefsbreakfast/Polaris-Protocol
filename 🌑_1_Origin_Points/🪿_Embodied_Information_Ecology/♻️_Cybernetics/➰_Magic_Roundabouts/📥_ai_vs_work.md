# 📥 AI Vs Work
**First created:** 2026-08-25 | **Last updated:** 2027-01-02  
*Why reducing the cost of a task does not necessarily reduce the total amount of work performed by a system.*

---

## 🛰️ Orientation

AI saves labour.

That statement can be perfectly true.

A drafting task that once took thirty minutes may take five. A clinician may spend less time constructing a letter. A programmer may generate boilerplate in seconds. A civil servant may summarise a long submission without reading every paragraph from scratch.

The cybernetic question begins **after** the saving appears.

What happens to the released capacity?

Does the worker finish earlier? Does the organisation produce more? Do standards rise? Does demand increase? Does somebody downstream receive more work? Does creation become verification? Does a new bottleneck appear?

Does the system become better at resolving underlying problems, or merely faster at producing representations of them?

> **Task-level efficiency is not the same thing as system-level efficiency.**

AI can reduce work.

AI can also relocate it, multiply it, intensify it or make previously uneconomic work possible.

The outcome depends upon the feedback around the tool.

---

## ⏱️ Task-Level Efficiency Is Not System-Level Efficiency

At least three levels need to be separated.

### Unit Productivity

How long does one task take? Minutes per email, report, summary, referral or code function are useful measures. This is where many AI trials produce impressive results. Those results can be real.

### Organisational Productivity

What does the organisation do with the saved capacity? It may produce the same output with fewer hours, increase output, broaden scope, raise quality expectations, personalise communications, or undertake additional checking and coordination. Other teams may receive more demand.

### System Performance

Does the underlying state improve?

A government department may answer more letters. A hospital may produce more documentation. A court may process more documents. A company may review more applications.

Those are activities.

The system-level question is whether they produce more resolved cases, treated patients, corrected errors, successful placements, sound decisions, repaired services and useful interventions.

A thirty-minute task becoming a one-minute task demonstrates a task-level efficiency gain. It does not tell us how demand, checking, downstream capacity, expectations or resolution will change.

---

## 🌀 Where The Saved Work Goes

```mermaid
flowchart TD
    A[AI reduces cost of Task A]
    B[Capacity is released]
    C{What happens to saved capacity?}

    A --> B
    B --> C

    C --> D[Same output, less labour]
    C --> E[More of Task A]
    C --> F[Broader task scope]
    C --> G[Higher quality expectations]
    C --> H[New verification work]
    C --> I[Downstream bottleneck]

    D --> J[True workload reduction]
    E --> K[Volume rebound]
    F --> L[Scope rebound]
    G --> M[Expectation inflation]
    H --> N[Verification transfer]
    I --> O[Bottleneck displacement]
```

There is no requirement that every AI deployment follow the lower branches.

The point is that **capacity release is a branching point, not an outcome**. The first branch represents potential workload reduction; the whole-system ledger below is needed to establish whether it is realised.

---

## ♻️ Productivity Rebound

The simplest rebound occurs when lowering the cost of producing something increases the amount produced.

This resembles the family of effects often associated with Jevons-style rebound, but not every AI workload effect should be casually labelled a Jevons paradox. Energy-economics treatments distinguish partial rebound, full rebound and backfire [CY08-S01–S02]. Applying this vocabulary to labour is a proposed analogy, not a measured economy-wide equivalence.

```text
lower task cost
→ increased feasible production
→ increased production
→ some or all of the original saving is consumed
```

More applications, grant proposals, correspondence, reports, code, analyses, personalised variants and administrative interactions may become feasible.

The unit cost can fall dramatically while total system expenditure remains stable or rises.

That is not a contradiction.

It is adaptation.

### Direct Labour Arithmetic

For baseline quantity Q0 and minutes per task t0, direct labour is L0 = Q0 × t0. After adoption L1 = Q1 × t1, with routine checking included in t1. The break-even volume is Q0 × t0 / t1. For a positive initial saving, the volume rebound fraction is (Q1 − Q0) × t1 / [Q0 × (t0 − t1)].

For 100 tasks at 30 minutes, baseline labour is 50 hours. At six minutes per task, 300 tasks consume 30 hours: 50% of the potential 40-hour saving is absorbed by additional volume. At 500 tasks the saving disappears. Beyond 500, direct labour exceeds baseline. This hypothetical model holds task quality and complexity constant and excludes other labour categories.

---

## 🔍 Verification Transfer

Generative AI frequently moves work from:

```text
creation
↓
checking
```

This can still be an excellent trade.

If a thirty-minute drafting task becomes:

```text
one minute generation
+
five minutes checking
```

the worker has saved twenty-four minutes.

But verification is not merely abbreviated creation.

It has different cognitive requirements: sustained attention, anomaly detection, factual checking, source verification, consistency checking, accountability for the final output, resistance to automation bias and recognition of plausible but incorrect material.

| Verification Function | Required Work |
|---|---|
| Accuracy | Check assertions |
| Provenance | Establish origins |
| Completeness | Identify omissions |
| Consistency | Reconcile conflicts |
| Context | Assess suitability |
| Compliance | Check applicable requirements |
| Exceptions | Resolve unusual cases |
| Accountability | Establish authorisation |

Bainbridge's *Ironies Of Automation* [CY08-S09] provides a historical foundation: routine automation can leave humans responsible for difficult exceptions while reducing opportunities to practise relevant skills. This does not make deskilling inevitable. Training, authority and support may instead enrich the remaining role.

> **Is verification cheaper than the production process it replaces, at the accuracy and accountability level the task actually requires?**

And cheaper for whom?

---

## 🚧 Bottleneck Displacement

Making one stage dramatically faster does not remove scarcity if the next stage remains constrained.

```text
code generation → code review
referral drafting → specialist triage
job applications → candidate screening
grant proposals → evaluator attention
inspection reports → quality assurance
legal drafting → judicial attention
```

AI may solve the original bottleneck so successfully that another bottleneck becomes visible.

The system is then faster at delivering work to the constraint.

This can feel like failure even when the original automation works exactly as intended.

The work has moved.

### Elementary Capacity Model

Let λ be arrivals per day and μ the receiving stage's daily capacity. Required utilisation is λ/μ. In a deterministic model with constant arrivals and capacity, backlog evolves as B(next) = max(0, B + λ − μ). For 160 arrivals and capacity of 100, a zero initial backlog becomes 1,800 after thirty days. This is illustrative, not a stochastic waiting-time prediction; variable arrivals, service times, priorities and abandonment require separate modelling. Even below full utilisation, variability can create queues.

---

## 📈 Scope Rebound

Saved capacity does not have to become more of the same task. Non-programmers can produce small pieces of code; citizens can prepare appeals; teams can attempt previously unaffordable analyses, personalised documents and additional scenarios.

This can be socially valuable.

It can improve access and increase organisational capability.

It also means that “hours saved” may not appear as shorter working hours.

They may appear as **expanded ambition**.

Acemoglu and Restrepo [CY08-S03] distinguish automation's displacement of labour from new-task creation. Task displacement is not synonymous with occupational displacement; new work need not compensate the same workers who lost earlier tasks.

---

## 🧠 Cognitive Rebound

If cognitive operations become cheaper, people can perform more of them: iterations, alternatives, drafts, scenarios, summaries, comparisons and parallel tasks.

The individual microtask becomes easier.

The total cognitive environment can become more intense.

Workers may switch tasks faster, supervise more simultaneous work or take responsibility for unfamiliar domains. Subjective workload and task-level time saving can therefore move in different directions. Measure intensity, interruptions, autonomy and exception handling rather than assuming that speed implies ease.

---

## 🎯 Expectation Inflation

Capabilities can become norms.

If producing a polished document becomes much easier, a polished document may cease to be exceptional. If personalised communication becomes cheap, personalised communication may become expected. If five alternatives can be generated in seconds, one proposal may begin to look insufficient.

Yesterday:

```text
one report
```

Tomorrow:

```text
one report
+ executive summary
+ five tailored versions
+ presentation
+ FAQ
+ scenario analysis
```

Nobody has necessarily ordered workers to become less efficient.

The definition of **normal output** has changed.

---

## 📣 Signal Dilution

Cheap production can change what an output signifies. A polished artefact might previously have partially signalled time invested, expertise, writing ability, preparation, access to professional support or seriousness.

Those signals were never perfect.

They were also unequally distributed.

Generative AI can weaken the relationship further. A polished CV, complaint, proposal, legal submission, essay or report can be produced with far less direct labour.

That can be democratising.

It can also make surface quality less informative to the receiver. The receiver then needs ways to distinguish expertise from fluency, evidence from confidence, genuine tailoring from synthetic tailoring, useful signal from inexpensive polish.

Those new screening mechanisms create work. The magnitude and distribution of that work remain empirical questions; dedicated signalling literature is outstanding.

---

## 🧱 Representation Versus State Change

### Automation Of Representation

AI can produce or transform reports, letters, summaries, notes, dashboards, explanations, submissions, classifications and chronologies.

These are not pointless.

Complex systems require representations in order to coordinate, remember, decide and account for what they have done.

### Automation Of Intervention

The underlying state changes when treatment is delivered, infrastructure is repaired, a service is provided, a decision is made, money is transferred, a dispute is resolved, an error is corrected or a resource is allocated.

Increasing representational capacity does not automatically increase intervention capacity.

A system can therefore become extremely productive at **describing, recording and responding to its own unresolved state**.

---

## 🔄 Representation Can Outrun Resolution

```mermaid
flowchart LR
    A[Underlying state]
    B[Observation]
    C[Representation]
    D[Decision]
    E[Intervention]
    F[Changed state]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F

    C --> G[AI greatly increases representational capacity]
    G --> H[More reports, messages, summaries and submissions]

    H -.-> D
```

If the pathway from representation through decision to intervention does not scale alongside representational capacity, information can accumulate faster than corrective action.

The dashboard can show more correspondence answered, documents processed, faster response times, more cases touched and reports completed.

The underlying error may remain.

This connects directly to [🌀 Absorption And Selective Sacrifice](./🌀_absorption_and_selective_sacrifice.md): visible productivity and visible accountability can both be successful intermediate operations without sufficient transmission to the underlying objective.

---

## 📊 The Wrong Productivity Metrics

Drafts per hour, messages answered, documents processed, reports produced, cases touched, summaries generated, drafting time and queue throughput are useful operational measures. They become misleading when treated as proxies for the final outcome.

Better measures may include cases resolved, first-contact resolution, repeat work avoided, downstream work generated, verification cost, exception rate, total labour per resolved outcome, intervention latency, errors corrected, rework, user effort, staff effort and unresolved demand.

> **Did AI make the task faster?**

> **Did the total system require less effort to achieve the desired state?**

---

## 🧮 A Simple System Accounting Model

The original accounting prompt is:

```text
Net labour effect
=
task labour saved
− additional volume
− verification work
− coordination work
− downstream work
− rework
± scope expansion
```

This is not a universal quantitative equation. It forces analysis beyond the task where the saving first appeared.

For a dimensionally consistent ledger, define total labour L = G + V + C + D + R + U + I, where all terms are person-hours within the same boundary and period. Net saving is L(before) − L(after). Assign each activity once. Measure financial, computational, environmental and psychological costs separately rather than adding them to hours.

| Category | Before (Hours) | After (Hours) |
|---|---:|---:|
| Generation G | 50 | 10 |
| Verification V | 10 | 20 |
| Coordination C | 5 | 8 |
| Downstream D | 20 | 35 |
| Rework R | 5 | 12 |
| User Labour U | 10 | 20 |
| Implementation I | 0 | 5 |
| Total | 100 | 110 |

Hypothetical example: with 100 comparable resolved cases in both periods, generation falls by 80% but whole-system labour rises by 10%, from 60 to 66 minutes per resolution. If resolution rises instead, report both absolute labour and labour per comparable outcome. Quality, durability and case mix must remain visible.

```text
System productivity ≠ task speed
Useful gain = resolution gained / total system effort
```

These are diagnostic prompts, not universal metrics. The point is to keep **resolution** visible.

---

## 🏛️ Externalised Labour

Moynihan, Herd and Harvey [CY08-S11] distinguish learning, compliance and psychological costs in citizen–state interactions. The accounting boundary must include people outside the organisation's payroll. An automated response may reduce internal processing while requiring recipients to correct errors, supply context again or pursue unresolved requests. Psychological burden requires a separate outcome register.

## 💰 Who Captures The Released Capacity?

Workers may receive shorter hours, employers increased output, customers improved access, public institutions expanded services, and suppliers licensing revenue. Downstream workers may receive additional work instead. These are possible allocations, not automatic consequences.

The creation of a productivity dividend and its allocation are separate questions. Protected time, service expansion, substantive quality improvement, capability maintenance and explicit completion criteria are possible governance responses. Their effects require evaluation. Labour-bargaining evidence remains outstanding.

---

## 🧬 When AI Actually Does Reduce Work

Rebound is not inevitable.

Conditions favouring genuine workload reduction include limited demand expansion, stable output expectations, cheaper verification, acceptable errors, sufficient downstream capacity, automation of the real bottleneck, protected or redirected capacity, reduced repeat work and intervention capacity that scales with information processing.

### Empirical Comparators

| Setting | Reported Finding | Boundary |
|---|---|---|
| Professional Writing [CY08-S04] | 40% less time; 18% higher assessed quality | Assigned writing tasks, not economy-wide hours |
| Customer Support [CY08-S05] | Approximately 15% more issues resolved per hour | Bounded organisational measure; effects vary by experience |
| Experienced Developers [CY08-S06] | 19% longer completion time | Small early-2025 study; not a universal coding result |
| Mammography [CY08-S07–S08] | Approximately 44% fewer screen readings | Reading workload, not total clinical labour |
| Consulting Tasks [CY08-S10] | 12.2% more tasks; 25.1% faster within selected capability boundary | Outside-frontier task performance could deteriorate |

These reported findings were carried forward from the preceding research passes and require source reauthentication before publication. The two MASAI reports are from the same research programme, not independent replications. Percentages measure different quantities and must not be averaged. The developer study does not isolate verification as the sole cause of slowdown. Mammography reading counts do not establish downstream treatment workload or long-term clinical outcomes.

The existence of rebound mechanisms is therefore not an argument against AI.

It is an argument against assuming the system-level result from the unit-level benchmark.

---

## 🪤 When AI Creates More Work

Conditions favouring workload expansion include elastic demand, reciprocal adoption, cheap submission, expensive verification, scarce downstream attention, high accountability requirements, easy iteration and escalation, throughput metrics, reinvestment of every saved minute, unclear stopping conditions and output whose surface plausibility exceeds its reliability.

Several of these can coexist. The more that do, the less useful “minutes saved per task” becomes as a description of what the organisation is experiencing.

---

## 🧭 Diagnostic Questions

1. **What task is supposedly being made cheaper?**
2. **How much labour does the task actually save after verification?**
3. **What happens to demand when the task becomes cheaper?**
4. **Who receives the additional output?**
5. **What must a human still verify?**
6. **Where does the bottleneck move?**
7. **Does the scope of expected work expand?**
8. **Do output standards rise?**
9. **Does the intervention layer scale too?**
10. **Does repeat contact or rework fall?**
11. **Does total labour per resolved outcome fall?**
12. **Who captures the released capacity?**
13. **What is the stopping condition?**
14. **What would count as evidence that the deployment has increased total work?**

The last question matters.

A productivity claim that cannot specify its own failure condition is difficult to evaluate cybernetically.

### Empirical Testing And Falsifiability

Define the boundary, observation period, comparable task mix and quality criteria before evaluation. Measure production, verification, downstream queues, worker experience, external burden, resolution and distribution. Use independent quality assessment, sufficient follow-up and comparison groups where feasible; randomisation or appropriately designed time-series comparisons can help distinguish deployment effects from staffing, demand and learning changes.

| Hypothesis | Evidence That Would Challenge It |
|---|---|
| Volume Rebound | Stable output despite lower unit cost |
| Scope Rebound | No expansion of activities |
| Verification Transfer | Checking labour falls alongside production |
| Bottleneck Displacement | Downstream waiting and queues improve |
| Expectation Inflation | Required output standards remain stable |
| Cognitive Rebound | Work intensity declines |
| Externalised Labour | Recipient effort declines |
| Representation–Resolution Divergence | Material resolution scales with representation |

These are separate hypotheses, not a validated scoring instrument. Sustained reductions in total labour with preserved quality, improved resolution and reduced external burden would support genuine system efficiency.

---

## 🔗 From Work To Feedback Environment

An isolated worker can experience a genuine efficiency gain.

A system becomes more complicated when multiple participants acquire the same capability.

One person's output is another person's input.

A citizen's faster complaint becomes a council officer's additional correspondence. A department's faster response becomes material the citizen can answer. A candidate's faster application becomes a recruiter's screening task. A recruiter's automated response changes applicant behaviour. A researcher's cheaper proposal becomes an evaluator's workload. An evaluator's automated screening changes the economics of accepting proposals.

Once those reciprocal effects matter, the unit of analysis is no longer the worker or the task.

It is the **feedback environment**.

See [📥 Chattering Chatbots](../../♻️🕸️_The_Feedback_Environment/📥_chattering_chatbots.md) for the ecological case: what happens when information-production capacity rises on multiple sides of the same administrative relationship.

---

## 📚 Bibliographic Register

The following records are inherited from passes 07–08. They are not independently reauthenticated in this consolidation.

- CY08-S01 — [Sorrell And Dimitropoulos (2008), The Rebound Effect](https://doi.org/10.1016/j.ecolecon.2007.08.013)
- CY08-S02 — [Sorrell (2009), Jevons’ Paradox Revisited](https://doi.org/10.1016/j.enpol.2008.12.003)
- CY08-S03 — [Acemoglu And Restrepo (2019), Automation And New Tasks](https://doi.org/10.3386/w25684)
- CY08-S04 — [Noy And Zhang (2023), Experimental Evidence On The Productivity Effects Of Generative Artificial Intelligence](https://doi.org/10.1126/science.adh2586)
- CY08-S05 — [Brynjolfsson, Li And Raymond, Generative AI At Work](https://arxiv.org/abs/2304.11771v2)
- CY08-S06 — [Becker Et Al. (2025), Experienced Open-Source Developer Productivity](https://arxiv.org/abs/2507.09089)
- CY08-S07 — [MASAI Trial (2023), Clinical Safety Analysis](https://pubmed.ncbi.nlm.nih.gov/37541274/)
- CY08-S08 — [MASAI Trial (2025), Screening Performance Analysis](https://pubmed.ncbi.nlm.nih.gov/39904652/)
- CY08-S09 — [Bainbridge (1983), Ironies Of Automation](https://doi.org/10.1016/0005-1098(83)90046-8)
- CY08-S10 — [Dell’Acqua Et Al., Navigating The Jagged Technological Frontier](https://doi.org/10.1287/orsc.2025.21838)
- CY08-S11 — [Moynihan, Herd And Harvey (2015), Administrative Burden](https://doi.org/10.1093/jopart/muu009)

## 🔬 Research Continuity

All 26 research obligations are retained in the accompanying CY08 research register. Dedicated signal-dilution economics and labour-bargaining research remain open. Full-text review, source authentication, formal queueing literature, automation-bias research and empirical validation remain outstanding. No objective is exhaustively closed.

---

## 🌌 Constellations

📥 ♻️ 🧮 🕸️ 🧠 — productivity rebound; verification transfer; bottleneck displacement; resolution-aware system analysis.

---

## ✨ Stardust

artificial intelligence, productivity, rebound effects, verification, bottlenecks, workload, automation, administrative labour, system efficiency, resolution

---

## 🏮 Footer

*📥 AI Vs Work* is a living node of the **Polaris Protocol**.  
It provides a cybernetic framework for distinguishing task-level AI efficiency from system-level workload, tracing where saved labour goes and whether increased information-processing capacity produces increased resolution.

> 📡 Cross-references:
>
> - [📥 Chattering Chatbots](../../♻️🕸️_The_Feedback_Environment/📥_chattering_chatbots.md) — *reciprocal automation across administrative and information environments*
> - [♻️🕸️ The Feedback Environment](../../♻️🕸️_The_Feedback_Environment/) — *system-level interaction between signals, responses and adaptive participants*
> - [🌀 Absorption And Selective Sacrifice](./🌀_absorption_and_selective_sacrifice.md) — *corrective transmission and underlying state change*
>
> 🏮 Return To:
>
> - [➰ Magic Roundabouts](./README.md) — *1up*
> - [♻️ Cybernetics](../README.md) — *2up*
> - [🪿 Embodied Information Ecology](../../README.md) — *3up*
> - [🌑 Origin Points](../../../README.md) — *4up*
> - [🌌 Polaris Protocol — Root](../../../../README.md) — *root*

*Survivor authorship is sovereign. Containment is never neutral.*

_Last updated: 2027-01-02_
