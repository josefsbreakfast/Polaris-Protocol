# 🧪 Semantic Integrity Pilot
**First created:** 2026-12-28 | **Last updated:** 2027-01-01
*Constructed demonstrations of lexical classification, contextual interpretation and explicit uncertainty; SI-R2 and SI-C28.*

---

## 🛰️ Orientation

A string can be shared by unrelated entities. A rule that treats the string as sufficient evidence of meaning can therefore misclassify a document even when the document supplies the context necessary to distinguish it. These two deliberately constructed pilots demonstrate that proposition. Neither measures the performance of a deployed system. The point is to make the distinction testable, not to manufacture an impressive accuracy figure.

## 🧪 Original Pilot — Design And Results

The original experiment contains twelve broadcasting sentences (four contexts × three naming variants) and two non-explicit descriptions of adult classification. The contexts are Parliament, education, radio and news. The naming variants are BBC, British Broadcasting Corporation and the full name followed by the initialism in parentheses. The keyword rule assigns adult to any standalone BBC and broadcasting otherwise. The contextual rule assigns broadcasting when Parliament, educational, radio or news appears, adult otherwise.

| Reference category | Number | Keyword: broadcasting | Keyword: adult | Context: broadcasting | Context: adult |
|---|---:|---:|---:|---:|---:|
| Broadcasting | 12 | 4 | 8 | 12 | 0 |
| Adult classification | 2 | 0 | 2 | 0 | 2 |

Keyword accuracy is 6/14 (42.9%); contextual accuracy is 14/14 (100%). The false adult-classification rate among broadcasting examples is 8/12 (66.7%) versus 0/12. The original [observation CSV](./si_pilot_observations.csv) is preserved without alteration. Its recovered UTF-8 bytes, including CRLF line endings, reproduce the original Git blob identifier. The stored labels were recounted; the original executable was not recovered.

## 🧬 SI-C28 — Extended Constructed Pilot

The second demonstration introduces four reference categories: broadcast (8), other (4), commercial (4), ambiguous (4). The baseline assigns commercial to a standalone BBC, other otherwise. The contextual rule recognises BBC or the full institutional names, checks alternative meanings, then broadcasting indicators, then commercial indicators, and otherwise returns ambiguous. This ordering is a design choice, not an independently learned decision boundary. The ambiguous label expresses the constructed reference judgement that the supplied context is insufficient; it does not establish that real users would agree.

| Reference | Keyword: broadcast | Other | Commercial | Ambiguous |
|---|---:|---:|---:|---:|
| Broadcast | 0 | 2 | 6 | 0 |
| Other | 0 | 2 | 2 | 0 |
| Commercial | 0 | 0 | 4 | 0 |
| Ambiguous | 0 | 0 | 4 | 0 |

| Reference | Context: broadcast | Other | Commercial | Ambiguous |
|---|---:|---:|---:|---:|
| Broadcast | 8 | 0 | 0 | 0 |
| Other | 0 | 4 | 0 | 0 |
| Commercial | 0 | 0 | 4 | 0 |
| Ambiguous | 0 | 0 | 0 | 4 |

Keyword accuracy is 6/20 (30%); contextual accuracy is 20/20 (100%). False commercial classifications among broadcasting examples are 6/8 (75%) versus 0/8. The contextual rule abstains from a specific meaning on four examples. This is not a calibrated uncertainty estimate. The [script](./SI_C28_local_pilot.py) and [observations](./SI_C28_constructed_observations.csv) remain separate from the original pilot. Both match the hashes recorded in pass 28; a fresh execution in a temporary directory reproduced the observation bytes exactly.

## ⚖️ Interpretation And Limitations

The examples and rules were authored together. Neither dataset is independently labelled, randomly sampled or held out. Perfect contextual accuracy is therefore a demonstration of the designed rule, not evidence of generalisation. The baselines differ, the reference categories differ and the samples differ. Do not pool the results or interpret their difference as improvement over time. No proprietary model, tokenizer, moderation endpoint, consumer search environment or live advertising campaign was tested. No real-world prevalence, operational restriction, financial loss or intentional interference is established. A–B remain provisional documentary categories; C is illustrated only in constructed settings; D–G remain outstanding for the institutional case.

## 🛰️ External Experimental Programme

| Original test | Required observation |
|---|---|
| SI-T01 | Entity recognition across naming variants |
| SI-T02 | Context sensitivity in matched documents |
| SI-T03 | Classification scores and labels |
| SI-T04 | Filtering differential, separately from labels |
| SI-T05 | Commercial suitability, separately from actual revenue |
| SI-T06 | Cross-system consistency without assuming shared mechanisms |
| SI-T07 | Persistence across repeated observations |

The expanded SI-EXP programme retains seven families: matched query and retrieval; classification and abstention; multilingual representation; corpus inclusion and provenance; claim-level attribution; independent discovery and recovery; recursive provenance. These are complementary routes, not seven completed external experiments.

Freeze reference labels and matched query sets before testing. Include full institutional names, named services, unrelated ambiguous initialisms, comparable broadcasters, educational and safeguarding contexts. Randomise order where feasible. Record platform and version, geography, language, account state, safety settings, timestamp and exact permissible outputs. Separate organic results, advertisements, autocomplete, generated answers and enforcement. Use independent assessors, record disagreements and missingness, and report denominators, paired discordances and uncertainty. A paired test such as McNemar's may be appropriate for independently collected matched binary outcomes; it is not an inferential justification for these co-designed examples. Preserve successful disambiguation and null findings. No explicit imagery or live advertising campaign is required.

## 🧿 Acceptance And Research Continuity

The local demonstrations support a narrow methodological conclusion: contextual rules can correct selected lexical failures and express ambiguity. Independent external evaluation remains necessary. SI-CAU and SI-STD12 govern causal and evidential assessment; SI-MON06 and SI-MON12 provide proposed monitoring routes. No conformity claim is made. Original research obligations and the evidence register remain open.

---

## 🌌 Constellations
🧿 🧬 🛰️ 🧪 — institutional identity and technical evidence.

## ✨ Stardust
semantic integrity, public broadcasting, classification, provenance, evidence, constructed pilot, contextual disambiguation, abstention

## 🏮 Footer

*🧪 Semantic Integrity Pilot* is a living node of the **Polaris Protocol**. It preserves reproducible demonstrations and their evidential boundaries.

> 📡 Cross-references:
>
> - [🔤 Semantic Integrity](./🔤_semantic_integrity.md) — *conceptual framework*
> - [📚 Semantic Integrity Evidence Register](./📚_semantic_integrity_evidence_register.md) — *evidence continuity*
> - [⚖️ Semantic Interference And Causal Attribution](./⚖️_semantic_interference_and_causal_attribution.md) — *causal boundaries*
>
> 🏮 Return To:
>
> - [Semantic Integrity](./🔤_semantic_integrity.md) — *local parent*
> - [Parent Cluster](../README.md) — *provisional repository path*

*Survivor authorship is sovereign. Containment is never neutral.*

_Last updated: 2027-01-01_
