# 🗃️ Commercial Prevalence And Brand Safety
**First created:** 2026-12-28 | **Last updated:** 2027-01-01
*Commercial taxonomies, contextual overblocking, measurement integrity and public-service information.*

---

## 🛰️ Orientation

SI06, SI10–11 and continuing SI03 examine whether competing linguistic meanings can become commercially consequential through classification infrastructure. No defensible relative prevalence estimate or BBC-specific commercial loss has been established. The question is not whether advertisers should be compelled to advertise against every kind of content. It is whether the systems implementing their preferences distinguish the content actually present from unrelated meanings of its words.

## 🧿 Prevalence Is Not A Single Measurement

A catalogue entry, a web document, a search query and a training example are different observational units. Counting one cannot establish the prevalence of another. A search result count is not a census of commercial activity; a query string is not necessarily an expression of a particular intention.

| Measurement Family | Required Denominator |
|---|---|
| Linguistic prevalence | Sampled linguistic records |
| Commercial catalogue prevalence | Eligible catalogue entries |
| Relative search interest | Searches in the specified environment |
| Retrieval visibility | Defined query-result observations |
| Classification error | Independently labelled reference observations |
| Commercial exclusion | Eligible inventory or decision opportunities |

Google Trends provides normalised sampled interest, not absolute counts or independently resolved intentions. Sparse observations, filtering and suppression constrain interpretation. Search Console describes property-specific performance and omits some query data. Neither provides a complete inventory of the meanings attached to an initialism. For example, a constructed population with 1,000 searches out of 100,000 has twice the relative share of 2,000 searches out of 400,000, despite having half the absolute count. This is arithmetic, not observed BBC search behaviour.

The SI-M01–08 requirements retain the population, sampling frame, dates, geography, language, platform, term/entity distinction, ambiguous cases, missingness, independent coding, denominators, uncertainty and replication records. The underlying commercial catalogue and earliest category lineage remain outstanding.

## 🧬 Commercial Taxonomies

IAB Tech Lab distinguishes content, audience and advertising-product taxonomies. These describe different objects. A classification attached to a document does not automatically classify its reader, the institution publishing it or every entity mentioned within it.

| Version | Inherited chronology |
|---|---|
| 1.0 | 2011 |
| 2.0 | November 2017 |
| 2.1 | October 2020 |
| 2.2 | December 2020 |
| 3.0 | June 2022 |
| 3.1 | December 2024 |
| 3.2 | Draft consultation reported open until 8 January 2027 |

The chronology derives from the official standards extracts inspected during SI-C10. The original manuscript's reported approximately 400 categories in v2.x and 1,500+ in v3.0 remain unverified counting claims. Versioned datasets and the final implementation specifications must be recovered before making category-level comparisons. The draft 3.2 descriptions intended to support language-model interpretation are not an adopted final specification.

Category identifiers, taxonomy version, sensitive-topic attributes and suitability decisions should be recorded separately. Mapping a category between versions does not guarantee semantic equivalence. There is no evidence in this programme that the competing BBC initialism is itself an IAB taxonomy category.

## 📊 SI-COMP01 — Commercial Semantic Overblocking In Journalism

Industry reports provide comparative leads concerning keyword-based exclusions. They do not constitute an independent audit of the BBC or the advertising industry as a whole.

| Candidate Evidence | Reported Observation | Verification Boundary |
|---|---|---|
| Reach/Mantis, Euro 2024 | 45% exclusion; 56% for England–Netherlands semi-final coverage | Source descriptions differ on whether 45% concerns final coverage or wider coverage |
| Reach/Mantis, Super Bowl 2025 | 47% of a sample of 416 articles | Vendor comparison; independent reference labels outstanding |
| Reuters–IAS, April 2026 | More than half of reportedly suitable pages flagged by keyword lists | Original methodology not recovered |
| ThinkNewsBrands, July 2025–June 2026 | 57% of 1,200 Australian articles contained potentially exclusion-triggering terms | Industry summary; triggering terms do not establish actual exclusion |
| ThinkNewsBrands, lower-sensitivity stories | Reported 38% incorrectly excluded | Original denominator and method outstanding |

The figures are inherited provisional leads. The Reach and trade-press accounts describe the same underlying studies, not independent replications. Different samples, denominators, definitions and industry interests prevent pooling. No revenue estimate follows from these percentages. SI-B03 Triton methodology, SI-B06 Reuters–IAS and SI-B10 advertising policy verification remain open.

A sporting report can contain words associated with violence without describing a violent event. Financial reporting may contain crash or strike in a different sense from the meaning anticipated by an exclusion list. Medical and safeguarding journalism can legitimately discuss sensitive subjects. Contextual suitability is not the same as declaring a subject harmless, nor does it require every advertiser to accept every context.

## ⚖️ Distinct Mechanisms

```mermaid
flowchart TD
 A[Published document] --> B[Content representation]
 B --> C[Classification]
 C --> D[Policy or suitability decision]
 D --> E[Observed eligibility or restriction]
 E --> F[Measured commercial outcome]
```

This is an analytical decomposition, not a claim that every platform uses this pipeline. A classification can be accurate while an advertiser chooses to exclude the content. Conversely, a classification error may have no operational effect if it is not used in an eligibility decision. An exclusion may have no measurable revenue effect where alternative demand exists.

Advertising eligibility, organic ranking, explicit-content filtering and recommendation systems require separate observations. Google acknowledges possible erroneous explicit-content classification and provides diagnostic guidance; this does not establish that any particular BBC page has been affected. Search filtering guidance must not be mistaken for advertising policy.

Domestic public-service broadcasting, international commercial publishing, BBC Studios, syndication and promotional activity have distinct exposure pathways. The relevant entity, service, jurisdiction, contractual relationship and inventory must be established before assessing commercial consequences. BBC internal analytics and advertising records remain unavailable. FA/IA/NV/IS routing is retained without assuming harm.

## 🧪 Experimental Register

| ID | Proposed Test |
|---|---|
| SI-T01 | Entity recognition |
| SI-T02 | Context sensitivity |
| SI-T03 | Content classification |
| SI-T04 | Filtering differential |
| SI-T05 | Commercial suitability |
| SI-T06 | Cross-system consistency |
| SI-T07 | Persistence |

Use matched non-explicit documents, varying naming while holding other relevant content constant. Include unambiguous broadcaster controls, nonsexual ambiguous terms, legitimate sensitive journalism and cases where uncertainty is appropriate. Record system version, settings, geography, time, reference labels and actual decisions. Preserve successful disambiguation and null findings. No live advertising campaign is required for the proposed initial comparison; commercial outcome claims would require additional appropriate evidence.

The constructed pilots demonstrate limitations of deliberately simplified keyword rules, not observed advertising platform behaviour. SI-CLS and SI-CAU requirements govern classification and causal interpretation; SI-STD06 and SI-STD12 provide the proposed assurance routes. No external acronym-specific commercial experiment has been executed.

## 🧿 Source Routes And Outstanding Verification

The following references were recorded in preceding research passes. Their inclusion does not imply renewed inspection or final authentication.

- [SI-B01](https://iabtechlab.com/standards/content-taxonomy/) — Official standards register extract; chronology, versions and mapper.
- [SI-B02](https://iabtechlab.com/wp-content/uploads/2021/09/Implementation-Guide-Content-Taxonomy-3-0-pc-Sept2021.pdf) — 2021 public-comment guide indexed extracts; not final implementation specification.
- [SI-B13](https://iabtechlab.com/content-taxonomy-3-2-and-llm-ready-category-descriptions-are-open-for-public-comment/) — Draft announcement; consultation ends 2027-01-08.
- [SI-C10-S01](https://iabtechlab.com/content-1-0-to-content-2-0-mapping-officially-released/) — Official mapping announcement; original 1.0 release 2011.
- [SI-C10-S02](https://iabtechlab.com/iab-tech-lab-releases-content-taxonomy-3-0/) — Final 3.0 release announcement.
- [SI-C10-S03](https://iabtechlab.com/why-common-taxonomies-are-key-to-programmatic-efficiency-and-growth/) — Distinguishes content, ad product and audience taxonomies.
- [SI-C10-S04](https://iabtechlab.com/standards/advanced-tv/ctv-programmatic-guide/) — CTV metadata and OpenRTB guidance extract.
- [SI-C10-S05](https://iabtechlab.com/wp-content/uploads/2020/10/Impementation-Guide-for-brand-suitability-w-IABTL-Content-Taxonomy-2.2.pdf) — Historical guide indexed extract; sensitive topics and risk attributes.
- [SI-B04](https://www.reachsolutions.co.uk/resources/blog/large-business/half-of-reachs-euro-2024-coverage-wrongly-identified-by-brands-as-unsafe) — indexed source extract.
- [SI-B05](https://www.mantissolutions.com/b/half-of-publishers-super-bowl-content-wrongly-blocked-from-advertising) — indexed source extract.
- [SI-B07](https://thinknewsbrands.com.au/trending/brand-safety-blind-spot-costs-advertisers-access-to-23-million-australians/) — indexed source extract.
- [SI-B08](https://developers.google.com/search/docs/specialty/explicit/troubleshooting) — indexed source extract.
- [SI-B09](https://developers.google.com/search/docs/specialty/explicit/guidelines) — indexed source extract.
- [SI-C11-S01](https://uk.themedialeader.com/half-of-reachs-euro-2024-coverage-wrongly-identified-by-brands-as-unsafe/) — indexed source extract.
- [SI-C11-S02](https://uk.themedialeader.com/half-of-reachs-super-bowl-content-blocked-from-advertising/) — indexed source extract.
- [SI-C11-S03](https://integralads.com/insider/supporting-news-while-ensuring-brand-suitability/) — indexed source extract.
- [SI-C11-S04](https://support.google.com/websearch/answer/510?hl=en) — indexed source extract.
- [SI-B11](https://support.google.com/trends/answer/4365533?hl=en-IE) — official indexed extract.
- [SI-B12](https://support.google.com/webmasters/answer/17011259?hl=en-UM) — official indexed extract.
- [SI-C12-S01](https://newsinitiative.withgoogle.com/resources/trainings/fundamentals/google-trends-understanding-the-data/) — official indexed extract.
- [SI-C12-S02](https://support.google.com/trends/answer/4355000?hl=en) — official indexed extract.
- [SI-C12-S03](https://link.springer.com/article/10.1007/s44248-024-00013-3) — article section extract only.

Recover original advertiser datasets, category versions, publisher-side metadata and decision logs; establish independently coded reference observations and actual commercial exposure before estimating consequences. Preserve all original research holds in the cumulative register. The central question remains empirical: can contextually legitimate information be classified accurately without erasing unrelated meanings or compromising editorial independence?

---

## 🌌 Constellations
🧿 🧬 🛰️ ⚖️ — commercial classification, contextual integrity and evidential accountability.

---

## ✨ Stardust
semantic integrity, brand safety, commercial taxonomy, contextual overblocking, public broadcasting, prevalence measurement, advertising eligibility

---

## 🏮 Footer

*🗃️ Commercial Prevalence And Brand Safety* is a living node of the **Polaris Protocol**. It preserves commercial research continuity and explicit evidential limits.

> 📡 Cross-references:
>
> - [🔤 Semantic Integrity](./🔤_semantic_integrity.md) — *conceptual framework*
> - [📚 Semantic Integrity Evidence Register](./📚_semantic_integrity_evidence_register.md) — *evidence and verification register*
>
> 🏮 Return To:
>
> - [Semantic Integrity](./🔤_semantic_integrity.md) — *local parent*
> - [Parent Cluster](../README.md) — *1up; repository path provisional*

*Survivor authorship is sovereign. Containment is never neutral.*

_Last updated: 2027-01-01_
