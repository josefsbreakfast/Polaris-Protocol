# 🧠 AI And Semantic Processing
**First created:** 2026-12-28 | **Last updated:** 2027-01-01
*Computational representation, provenance, classification and the recoverability of public-service information.*

---

## 🛰️ Orientation

SI16–19 examine whether computational systems preserve distinctions between institutional identity and competing linguistic meanings. This node consolidates SI-C23–27, with experimental and causal safeguards from SI-C28–29. Shared tokens do not imply identical contextual representations. Neither does an observed error establish its internal cause.

The British Boner Conundrum supplies a motivating case: BBC can refer to the British Broadcasting Corporation or unrelated meanings. The question is whether a particular system distinguishes them in context, not whether all competing meanings should disappear. No BBC-specific embedding vectors, corpus exclusion rates or recursive degradation have been measured in this programme.

## 🧿 Acquisition, Extraction And Provenance

A published document is not identical to a training example. Acquisition selects resources; extraction selects representations; filtering and deduplication select what remains. Common Crawl distinguishes WARC records, WAT metadata and WET extracted text. The latter can lose relationships available in the original publication. The existence of a crawl record does not establish inclusion in any particular training dataset.

Dodge et al. (2021), SI-C23-S03, identify unexpected sources, benchmark contamination and differential exclusion of minority-related material in C4. The inherited rounded counts are 1.1 billion English-identified otherwise uncleaned documents, 395 million cleaned without the blocklist and 365 million cleaned with it. The latter difference is approximately 30 million, or 7.6% of the no-blocklist variant. These figures derive from a secondary rendering of the table and remain subject to primary-table verification. They are not a measure of BBC exclusion.

The 2024 dataset licensing audit (SI-C23-S04) examined 1,858 datasets across 44 fine-tuning collections and reported licence omissions above 70% and errors above 50% on popular hosting sites. These findings concern the studied collections, not every pretraining corpus. Accessibility, acquisition permission, training permission and redistribution permission remain distinct under the inherited Context Sovereignty framework.

A provenance record should retain original resource identity, publisher, creator, acquisition date, snapshot, language, version, extraction method, filtering decision, deduplication relationships, permissions and dataset release identity. A historical edition or translation must not be treated as a redundant technical copy merely because its content overlaps another resource.

## 🧬 Tokenisation And Contextual Representation

Tokenisation divides an input into units suitable for a model. It is not an entity registry. SentencePiece (SI-C24-S01) provides a documented approach to subword segmentation; contextual representation research (SI-D01, SI-C24-S02–03) distinguishes senses through context while retaining limitations. Gessler and Schneider (SI-D03) provide an inherited lead concerning rare senses and model variation. Huang et al. (SI-D02) remains an inherited abstract-level source lead.

| Layer | Question |
|---|---|
| Characters | What text was supplied? |
| Tokens | How was it segmented? |
| Contextual representation | How does surrounding material affect representation? |
| Entity resolution | Which entity is identified? |
| Classification | Which label or score is assigned? |
| Policy | What action, if any, follows? |

Vector similarity is not proof of identity. Comparisons require model and tokeniser versions, layer, pooling method, similarity metric and matched contextual controls. A bare initialism, full institutional name, named service and historical predecessor are distinct test conditions. Multilingual vocabulary allocation can affect performance (SI-C24-S04–05); segmentation differences alone do not establish semantic error. Language-specific evaluation is required rather than treating English as the universal reference population.

## 🧪 Classification And Moderation

Dixon et al. (2018), SI-D06, document unintended bias associated with demographic terms and mitigation through dataset balancing. The inherited extracts report 77,000 constructed examples and 31,866 held-out comments. Borkan et al. (SI-C25-S01) propose subgroup score-distribution measures; HateCheck (SI-C25-S02) defines 29 functional tests. These studies concern their respective classification tasks. Toxicity findings cannot be directly transferred to adult-content classification or BBC-specific decisions.

A classifier score, thresholded label, policy decision and enforcement action require separate observations. Medical discussion, safeguarding, historical analysis, counterspeech and institutional reporting can contain sensitive vocabulary without sharing the purpose of inappropriate material. Matched non-explicit controls should vary context while retaining the relevant lexical feature. Independent reference labels, false-positive and false-negative rates, abstention and subgroup denominators are necessary for interpretable assessment.

## 📡 Retrieval And Attribution

Lewis et al. (2020), SI-D04, report improvements from retrieval augmentation on selected tasks relative to a parametric-only baseline. Retrieval does not guarantee correct attribution. Source selection, context assembly, generation and citation are separate diagnostic operations; not every system exposes or implements them in the same sequence.

```mermaid
flowchart TD
    A[Authoritative publication] --> B[Acquisition and representation]
    B --> C[Retrieval or model processing]
    C --> D[Generated representation]
    D --> E[Claim and attribution verification]
    A --> E
    E --> F[Correction and independent reverification]
```

The BBC–EBU 2025 study (SI-D05, SI-COMP03) involved 22 organisations, 18 countries and 14 languages. The wider study exceeded 3,000 responses; the inherited core sample was 2,709. Reported significant issues affected 45%, sourcing issues 31% and accuracy issues 20%; categories overlap. The BBC-specific comparison improved from 51% to 37% significant issues, a counterfinding that must not be confused with comparison against the pooled multi-market sample. The full report and toolkit have not been inspected in this programme. No acronym causation is established.

Gao et al. (SI-C26-S01) report incomplete citation support approximately half the time for the strongest tested models on ELI5. A citation may exist without supporting the associated claim. Assessment must distinguish source existence, identity, correctness, completeness, quotation fidelity, temporal validity and editorial context. Syndication confusion, omitted qualifications and conflation of opinion with fact are separate failure categories. A correction to a retrieval index is not evidence that a previously trained model has been corrected.

## 🔁 Synthetic Data And Recursive Preservation

Shumailov et al. (2024), SI-D07, document distributional degradation under recursive training in tested settings, distinguishing early loss of distribution tails from later divergence. Gerstgrasser et al. (SI-D08) report mitigation when original and synthetic data accumulate rather than being replaced. Kazdan et al. (SI-D09) compare replacement, full accumulation and fixed-size subset sampling, reporting collapse, stable test loss and gradual degradation respectively in their tested settings. The latter studies share authors and should not be counted as independent replications. The Nature author correction remains uninspected.

A constructed arithmetic example illustrates the distinction: with 1,000 original records and 1,000 synthetic records added per generation, full accumulation retains all originals but their fraction becomes 1/(generation+1). Replacement removes originals after generation zero. This is not a model-training experiment and does not predict performance.

Distributional collapse is distinct from attribution erosion, recursive factual error, false corroboration, linguistic homogenisation and temporal distortion. These additional mechanisms are proposed diagnostic categories, not established consequences of the cited experiments. Aggregate test loss cannot demonstrate preservation of individual historical facts or minority languages. Beneficial synthetic-data applications and counterfindings must remain within the assessment scope.

Original archives and provenance are potential protective capital. Maintaining authorised reference material, derivative relationships and correction histories supports independent recovery without requiring unrestricted computational reuse.

## ⚖️ Experimental And Evidential Boundaries

The original constructed pilot and SI-C28 local pilot demonstrate only the behaviour of their specified rules on co-designed examples. Neither measures an external classifier, embedding model or assistant. The A–G evidential ladder remains applicable: lexical coexistence and digital presence are not evidence of material interference, mechanism or deliberate exploitation.

The five requirement families below remain untested and route into the proposed Public-Service Semantic Integrity Standard and monitoring framework.

| Family | Scope |
|---|---|
| SI-COR01–08 | Acquisition, provenance and permissions |
| SI-REP01–08 | Tokenisation and contextual representation |
| SI-CLS01–08 | Classification and independent reference labels |
| SI-RAG01–08 | Retrieval, attribution and correction |
| SI-REC01–08 | Recursive preservation and counterfindings |

No external corpus, model weights or internal retrieval traces were inspected during drafting. Original Batch C mappings and the potential CP-E080 alias remain unresolved. SI-COMP02–05 remain comparative research leads, not BBC-specific causal evidence.

## 📚 Source Routes

The following records are inherited from the cumulative research checkpoint. Inspection descriptions identify the earlier research scope; links have not been reauthenticated during this drafting pass.

- [SI-C23-S01 — Common Crawl About](https://commoncrawl.org/about) — formats and crawler extracts.
- [SI-C23-S02 — Common Crawl Get Started](https://commoncrawl.org/get-started) — format documentation extracts.
- [SI-C23-S03 — Dodge et al. 2021 C4](https://aclanthology.org/2021.emnlp-main.98/) — abstract and paper extracts; table 1 secondary rendering.
- [SI-C23-S04 — Dataset licensing and attribution audit 2024](https://www.nature.com/articles/s42256-024-00878-8) — abstract and methodology extracts.
- [SI-C24-S01 — Kudo and Richardson 2018 SentencePiece](https://aclanthology.org/D18-2012/) — abstract and bibliographic extract.
- [SI-C24-S02 — Ethayarajh 2019 How Contextual are Contextualized Word Representations](https://aclanthology.org/D19-1006/) — abstract and bibliographic extract.
- [SI-C24-S03 — Loureiro and Jorge 2019 Language Modelling Makes Sense](https://aclanthology.org/P19-1569/) — abstract and bibliographic extract.
- [SI-C24-S04 — Limisiewicz et al. 2023 Tokenization Impacts Multilingual Language Modeling](https://aclanthology.org/2023.findings-acl.350/) — abstract and bibliographic extract.
- [SI-C24-S05 — Liang et al. 2023 XLM-V](https://aclanthology.org/2023.emnlp-main.813/) — abstract and bibliographic extract.
- [SI-D01 — SI-D01](https://aclanthology.org/2021.cl-2.14/) — abstract extract.
- [SI-C25-S01 — Borkan et al. 2019 Nuanced Metrics for Measuring Unintended Bias with Real Data for Text Classification](https://arxiv.org/abs/1903.04561) — abstract and provider bibliographic record.
- [SI-C25-S02 — Röttger et al. 2021 HateCheck: Functional Tests for Hate Speech Detection Models](https://aclanthology.org/2021.acl-long.4/) — abstract, bibliographic record and functional test extracts.
- [SI-D06 — SI-D06](https://research.google/pubs/measuring-and-mitigating-unintended-bias-in-text-classification/) — abstract and indexed paper extracts pp 1–3.
- [SI-C26-S01 — Gao et al. 2023 Enabling Large Language Models to Generate Text with Citations](https://arxiv.org/abs/2305.14627) — academic abstract.
- [SI-C26-S02 — BBC–EBU News Integrity in AI Assistants Toolkit 2025](https://www.ebu.ch/files/live/sites/ebu/files/Publications/MIS/open/EBU-MIS-BBC_News_Integrity_in_AI_Assistants_Toolkit_2025.pdf) — page 3 introduction extract.
- [SI-D04 — SI-D04](https://arxiv.org/abs/2005.11401) — abstract.
- [SI-D05 — SI-D05](https://www.ebu.ch/research/open/report/news-integrity-in-ai-assistants) — official summary, report pages 3 and 9 extracts, press release.
- [SI-D07 — SI-D07](https://www.nature.com/articles/s41586-024-07566-y) — abstract, definition 2.1 and language experiment extracts; author correction noted, not inspected.
- [SI-D08 — SI-D08](https://arxiv.org/abs/2404.01413) — abstract.
- [SI-D09 — SI-D09](https://arxiv.org/abs/2410.16713) — preprint and published ICML 2025 abstracts, paper page 5 extract.
- [SI-D02 — Huang et al.](https://aclanthology.org/D19-1355/) — inherited abstract-level lead.
- [SI-D03 — Gessler and Schneider](https://aclanthology.org/2021.blackboxnlp-1.43/) — inherited abstract-level lead.

---

## 🌌 Constellations
🧿 🧬 🛰️ 🧪 — institutional identity and technical evidence.

## ✨ Stardust
semantic integrity, public broadcasting, corpus provenance, contextual representation, classification, retrieval attribution, recursive training, computational permissions

## 🏮 Footer

*🧠 AI And Semantic Processing* is a living node of the **Polaris Protocol**. It preserves computational research continuity and explicit evidential boundaries.

> 📡 Cross-references:
>
> - [Semantic Integrity](./🔤_semantic_integrity.md)
> - [Evidence Register](./📚_semantic_integrity_evidence_register.md)
>
> 🏮 Return To:
>
> - [Semantic Integrity](./🔤_semantic_integrity.md) — *local parent*
> - [Parent Cluster](../README.md) — *provisional repository path*

*Survivor authorship is sovereign. Containment is never neutral.*

_Last updated: 2027-01-01_
