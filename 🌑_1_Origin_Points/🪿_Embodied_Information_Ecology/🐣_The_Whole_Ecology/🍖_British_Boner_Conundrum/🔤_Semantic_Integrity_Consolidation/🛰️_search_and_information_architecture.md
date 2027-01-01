# 🛰️ Search And Information Architecture
**First created:** 2026-12-28 | **Last updated:** 2027-01-01
*Public-service discoverability, institutional identity and independent information infrastructure.*

---

## 🛰️ Orientation

The British Boner Conundrum asks whether competing meanings of BBC affect the identification, classification, retrieval or distribution of British Broadcasting Corporation material. Search is one place where the question becomes observable. It is not the entirety of the question. SI07–09, SI12–15 and SI20 remain the historical research routes; SI-C13–22 develop their technical foundations. SI-COMP02 remains a comparative research lead.

Earlier exploratory retrieval reportedly returned correct institutional results. The original query logs are unavailable, so this is a retained counterfinding, not a reproducible performance estimate. No controlled external acronym-specific search trial has been completed. The constructed classification pilots do not supply one.

## ✨ Key Features

- Distinguish publication, discovery, crawling, rendering, indexing, ranking and actual access.
- Preserve entity identity independently of names, URLs and commercial classifications.
- Maintain contextual, multilingual and independently recoverable discovery routes.
- Assess observed outcomes rather than inferring platform mechanisms from a search result.

## 🧿 From Directories To Computational Discovery

Early network discovery depended upon resource inventories and human-maintained descriptions. Archie (1990), Gopher (1991), Veronica and Jughead (1992–93) and early web directories illustrate different approaches to finding resources. Crawlers and full-text indexes subsequently expanded automated discovery. The inherited historical sources disagree on some priority dates, including Veronica; those discrepancies remain open.

The 1998 Brin and Page paper describes a prototype indexing at least 24 million pages. Link relationships became one means of estimating relevance and authority alongside textual information. Later systems combined multiple content formats and entity-oriented representations. Google's Knowledge Graph announcement in 2012 is a documented milestone, not the invention of semantic representation.

The important institutional change is the distribution of discovery responsibility. A directory editor, a crawler operator, a ranking system and an entity registry exercise different functions. Their outputs should not be confused with the constitutional authority or editorial responsibility of the publisher whose material they describe. (SI-C13.)

## 🛰️ Publication Is Not Indexing

```mermaid
flowchart TD
    A[Authoritative publication] --> B[Discovery]
    B --> C[Crawling]
    C --> D[Rendering]
    D --> E[Indexing]
    E --> F[Retrieval and ranking]
    F --> G[Observed access]
    A --> H[Independent navigation and inventories]
    H --> G
```

This is a diagnostic model, not a universal platform implementation. Each transition can fail independently. A resource may be accessible by its URL but absent from an index. A crawler may obtain an initial HTML document without successfully rendering the material a human reader sees. A correctly indexed page may rank poorly for a particular query. None of these observations alone establishes intentional interference.

RFC 9309 describes the Robots Exclusion Protocol; crawler directives are not access authorisation. Google guidance also distinguishes crawling from indexing: blocking a crawler can prevent it from seeing a noindex directive. A publisher must inspect actual responses, rendered content, links, language and attribution rather than assuming that a successful HTTP response establishes semantic completeness. SI-I01–08 retain these diagnostic requirements. (SI-C14.)

## 🧿 Canonicalisation And Historical Continuity

A publisher-declared canonical URL, a search-selected canonical URL and the evidential original are distinct. Google describes redirects and canonical annotations as strong canonicalisation signals and sitemap inclusion as weaker; these are not guarantees of selection. RFC 6596 and RFC 9110 provide technical reference points for canonical links and HTTP semantics.

Migration requires an inventory of old and new addresses, appropriate redirects, updated internal links and post-migration checks. A successful redirect does not establish that the destination preserves the same programme, edition, language or historical record. Permanent and temporary redirects have different meanings; method preservation also differs between status codes.

Technical duplicate copies may be consolidated. Corrected editions, translations, historical versions and licensed republications may have independent evidential value. A Semantic Continuity Register should retain persistent identity, version, language, attribution and verified address mappings. SI-U01–08 remain the acceptance requirements. (SI-C15.)

## 🧬 Entity Resolution And Semantic Capital

An entity is not its name. The British Broadcasting Company and British Broadcasting Corporation have a historical relationship, but their legal forms and dates should remain distinguishable. BBC is an alias, not an exclusive global identifier. The candidate Wikidata Q9531 mapping remains unverified.

Persistent identifiers depend on maintenance commitments and appropriate scope. DOI, ARK, ROR, ORCID and institutional HTTP identifiers address different classes of resource or entity. They cannot be substituted indiscriminately. A stable identifier must be accompanied by accurate descriptions, verified relationships and a maintained resolution mechanism.

RDF provides a graph representation; SKOS supports concept schemes and mappings; OWL expresses ontological relationships; JSON-LD provides a linked-data serialisation; SPARQL supports graph queries; SHACL can validate graph constraints. Structural validation is not proof of factual accuracy. Equivalence assertions require evidence, particularly across historical entities and external registries.

The BBC's documented ontology collection includes institutional, programme, creative work, core concept, storyline, provenance and CMS vocabularies. The inherited inventory establishes historical documentation, not current production coverage. Existing semantic capital should be evaluated before replacement systems are proposed. SI-EID01–08, SI-KG01–08 and SI-IA01–08 preserve the associated obligations. (SI-C16–17, SI-C30.)

## 🧿 Ranking, Relevance And Query Intent

Ranking combines multiple signals. Google's documentation describes link analysis, neural matching, freshness, passage relevance and deduplication among other systems. The weights and application to particular observations are not established by those descriptions. E-E-A-T is not itself a specific ranking factor, and quality-rater assessments are not directly used as individual ranking decisions.

Constitutional authority, evidential authority, editorial responsibility, contextual relevance and computational ranking are different dimensions. Public-service status does not mean every result should outrank every other meaning of an ambiguous query.

Broder's navigational, informational and transactional categories provide a useful starting point for intent analysis. A bare BBC query may legitimately admit several interpretations. A query specifying British Broadcasting Corporation or BBC Radio 4 provides additional context. Diversity may be desirable for the former; accurate resolution is particularly important for the latter.

Precision at k, reciprocal rank, graded relevance and diversity can describe different properties of retrieval. Entity accuracy and attribution should also be assessed. Autocomplete, organic results, advertisements, recommendations and generated answers require separate observation. SI-RK01–08 and SI-QI01–08 retain the testing obligations. (SI-C18–19.)

## 🛰️ Multilingual Discoverability

Language-specific publication is not necessarily a translation of an English original. Independent editorial production, regional vocabulary and historical naming must remain intelligible in their own contexts. Language tags, distinct URLs and appropriate alternate-language relationships can support discovery, but they do not guarantee correct retrieval.

BCP 47 language identification and a particular search provider's supported hreflang syntax are not identical. The proposed Ulster-Scots tag remains subject to registry verification. Visible content and user language choice also matter. The inherited Charter Review White Paper is a policy proposal, not an operative obligation. MIRACL supplies a comparative multilingual retrieval benchmark, not an evaluation of BBC services.

Testing should use competent language assessors, native query variation and separate monolingual and cross-language results. Aggregate English-language performance cannot establish equivalent discoverability in Irish, Welsh, Scottish Gaelic or other languages. SI-ML01–08 remain untested. (SI-C20.)

## 🧿 Intermediary Dependency And Independent Discovery

The inherited CMA findings describe Google accounting for more than 90% of UK traditional general search over an extended period. That concentration concerns a defined market, not every form of discovery. Ofcom's 2025 and 2026 news-use observations use different categories and overlapping populations; they should not be presented as a harmonised time series.

Dependency extends beyond search referrals to distribution, representation, economic arrangements and underlying infrastructure. Two discovery services may share an upstream index. Counting their interfaces does not establish independent recovery capacity.

Reindexing The Commons contributes independent domains, webrings, community directories, feeds, multilingual indexing, consensual archiving and physically verified resources. These are complementary discovery routes, not an instruction to abandon commercial search. Sitemaps supplement navigational links and provide discovery hints; they cannot guarantee inclusion or ranking.

Public-interest SEO should support accurate discovery without surrendering the ability to publish and recover information independently. Discovery, access, preservation, redistribution and computational use are separate permissions and capabilities. Context Sovereignty remains the governing inheritance for selective disclosure and machine-use decisions. SI-DEP01–08, SI-PSEO01–08 and SI-X01–07 retain the relevant requirements. (SI-C21–22.)

## 🧪 Controls And Outstanding Verification

Compare bare initialism, full name, named services, matched broadcaster and ambiguous acronym controls. Predefine relevance and intended meaning; record platform, geography, locale, account state, safety settings, timestamp, exact output and repeatability. Preserve correct disambiguation, null findings and alternative explanations. Distinguish ranking, classification, enforcement and downstream reach.

Common Crawl WARC, WAT and WET preserve different information layers. [Dodge et al.](https://arxiv.org/abs/2104.08758) and C4 filtering are comparative corpus research, not BBC-specific evidence; the inherited extract inspection does not substitute for full source authentication. Route computational acquisition to the AI manuscript. Current BBC deployment, live endpoint resolution, registry mappings, independent discovery recovery and controlled external trials remain outstanding. No live institutional audit or causal conclusion is claimed.

## 📚 Source Routes

The following inherited references retain their provisional status. Links are reproduced from the cumulative research checkpoint; they have not been independently reopened in this drafting pass.

### SI-C13

- SI-C13-S01 — [Archie, Gopher, Veronica, early crawlers and academic origins; Veronica dated 1992](https://www.ideals.illinois.edu/items/79609/bitstreams/208800/data.pdf#page=72) — academic thesis indexed page 66.
- SI-C13-S02 — [Growth of web and need for automated discovery; Veronica dated 1993, discrepancy retained](https://api.repository.cam.ac.uk/server/api/core/bitstreams/2ba6ccc5-8688-4ca0-a8a8-3e94b462be6c/content#page=8) — academic paper indexed page 8.
- SI-C13-S03 — [Early engine chronology](https://observatoriocibermedios.upf.edu/wp-content/uploads/2022/04/INDOCS_All_2022.pdf#page=52) — academic chronology indexed page 52.
- SI-C13-S04 — [Brin and Page 1998 prototype at least 24 million pages; DOI 10.1016/S0169-7552(98)00110-X](https://www.sciencedirect.com/science/article/pii/S016975529800110X) — publisher abstract.
- SI-C13-S05 — [Same paper as S04; not independent corroboration](https://research.google/pubs/the-anatomy-of-a-large-scale-hypertextual-web-search-engine/) — author institution abstract.
- SI-C13-S06 — [Historical PageRank formula; verify against original full text](https://tamnd.github.io/papers-reader/p/brin-1998-pagerank/en/) — third-party transcription extract.
- SI-C13-S07 — [Entity disambiguation example](https://blog.google/products-and-platforms/products/search/introducing-knowledge-graph-things-not/) — official announcement 2012-05-16.
- SI-C13-S08 — [Universal Search 2007](https://blog.google/products-and-platforms/products/search/25-biggest-google-search-updates/) — official retrospective extract.

### SI-C14

- SI-C14-S01 — [Google Search stages](https://developers.google.com/search/docs/fundamentals/how-search-works) — retrieved documentation extract.
- SI-C14-S02 — [Google JavaScript SEO](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics) — retrieved documentation extract.
- SI-C14-S03 — [IETF RFC 9309](https://www.rfc-editor.org/rfc/rfc9309.html) — retrieved documentation extract.
- SI-C14-S04 — [Google noindex guidance](https://developers.google.com/search/docs/crawling-indexing/block-indexing) — retrieved documentation extract.
- SI-C14-S05 — [Google JavaScript troubleshooting](https://developers.google.com/search/docs/crawling-indexing/javascript/fix-search-javascript) — retrieved documentation extract.

### SI-C15

- SI-C15-S01 — [RFC 6596 — The Canonical Link Relation](https://www.rfc-editor.org/info/rfc6596/) — Informational RFC abstract and status.
- SI-C15-S02 — [Google — Specify a canonical URL](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) — Official guidance extract.
- SI-C15-S03 — [Google — URL canonicalization](https://developers.google.com/search/docs/crawling-indexing/canonicalization) — Official guidance extract.
- SI-C15-S04 — [RFC 9110 — HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) — Standards Track section 15.4 extracts.
- SI-C15-S05 — [Google — Site moves with URL changes](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes) — Official migration guidance extract.

### SI-C16

- SI-C16-S01 — [W3C Cool URIs for the Semantic Web](https://www.w3.org/TR/cooluris/) — section 3 extract.
- SI-C16-S02 — [W3C DCAT version 3](https://www.w3.org/TR/vocab-dcat-3/) — section 8 extract.
- SI-C16-S03 — [Towards a National Collection PID infrastructure early findings](https://www.nationalcollection.org.uk/sites/default/files/2020-10/PIDsIROInfrastructure_EarlyFindings_v1-0.pdf#page=26) — indexed table extract.
- SI-C16-S04 — [ARK Alliance FAQ](https://arks.org/about/ark-faq-en/) — provider guidance extract.
- SI-C16-S05 — [ROR FAQs](https://ror.org/about/faqs/) — official registry extract.
- SI-C16-S06 — [ORCID organisational identifier functional requirements](https://info.orcid.org/wp-content/uploads/2021/01/20161031-Functional-Reqts-OrgIDs.pdf#page=4) — indexed hierarchy extract.
- SI-C16-S07 — [Can Persistent Identifiers Be Cool?](https://www.ijdc.net/index.php/ijdc/article/download/8.1.14/298/1013#page=5) — indexed academic table extract.

### SI-C17

- SI-C17-S01 — [RDF 1.1 Concepts and Abstract Syntax](https://www.w3.org/TR/rdf-concepts/) — section 1 extract.
- SI-C17-S02 — [SKOS Reference](https://www.w3.org/TR/skos-reference/) — normative specification extracts.
- SI-C17-S03 — [RDF 1.1 Primer](https://www.w3.org/TR/rdf-primer/) — vocabularies and JSON-LD extracts.
- SI-C17-S04 — [OGC Testbed-21 Ontologies for Coverage Description](https://docs.ogc.org/per/25-042.html) — Annex C extract.
- SI-C17-S05 — [BBC ontology collection](https://iptc.org/thirdparty/bbc-ontologies/index.html) — collection overview.
- SI-C17-S06 — [BBC Ontology](https://www.iptc.org/thirdparty/bbc-ontologies/bbc.html) — version 1.37 and introduction.
- SI-C17-S07 — [BBC Core Concepts Ontology](https://www.iptc.org/thirdparty/bbc-ontologies/coreconcepts.html) — version 1.30 and introduction.
- SI-C17-S08 — [BBC CMS Ontology](https://www.iptc.org/thirdparty/bbc-ontologies/cms.html) — version 3.7 and introduction.

### SI-C18

- SI-C18-S01 — [A guide to Google Search ranking systems](https://developers.google.com/search/docs/ranking/ranking-systems-guide) — official documentation search extract.
- SI-C18-S02 — [Creating helpful, reliable, people-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content) — official documentation search extract.
- SI-C18-S03 — [Our principles for ranking results](https://developers.google.com/search/docs/ranking/principles-for-ranking-results) — official documentation search extract.

### SI-C19

- SI-C19-S01 — [Broder (2002), A taxonomy of web search](https://sigir.hosting.acm.org/files/forum/F2002/broder.pdf#page=1) — academic paper abstract and introduction.
- SI-C19-S02 — [Deriving Query Intents from Web Search Engine Queries](https://searchstudies.org/wp-content/uploads/2021/06/Deriving-Query-Intents-from-Web-Search-Engine-Queries-2012.pdf#page=14) — methodology extract p14.
- SI-C19-S03 — [Clarke et al. (2008), Novelty and Diversity in Information Retrieval Evaluation](https://cormack.uwaterloo.ca/novelty.pdf#page=1) — academic paper abstract.
- SI-C19-S04 — [Google ranking results and query meaning](https://www.google.co.uk/intl/en_uk/search/howsearchworks/how-search-works/ranking-results/) — official documentation extract.
- SI-C19-S05 — [Google autocomplete predictions](https://support.google.com/websearch/answer/7368877/) — official documentation extract.
- SI-C19-S06 — [Why Google Search results differ](https://support.google.com/websearch/answer/12412910?hl=en-ca) — official documentation extract.

### SI-C20

- SI-C20-S01 — [BBC Charter Review White Paper](https://www.gov.uk/government/publications/our-national-broadcaster-personal-local-universal-the-bbc-royal-charter-review-white-paper/our-national-broadcaster-personal-local-universal-the-bbc-royal-charter-review-white-paper) — policy proposal extract.
- SI-C20-S02 — [Language Tags and Locale Identifiers for the World Wide Web](https://www.w3.org/TR/ltli/) — guidance extract; BCP47 registry not inspected.
- SI-C20-S03 — [Managing Multi-Regional and Multilingual Sites](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites?hl=en) — official guidance extract.
- SI-C20-S04 — [Localized Versions of your Pages](https://developers.google.com/search/docs/specialty/international/localized-versions) — official guidance extracts including supported codes.
- SI-C20-S05 — [Zhang et al. 2023 MIRACL](https://aclanthology.org/2023.tacl-1.63/) — published abstract and bibliographic record.

### SI-C21

- SI-C21-S01 — [CMA final decision](https://assets.publishing.service.gov.uk/media/68e8b643cf65bd04bad76724/Final_decision_-_strategic_market_status_investigation_into_Google_s_general_search_services.pdf#page=145) — paras 5.245–246.
- SI-C21-S02 — [CMA annual report 2025–26](https://www.gov.uk/government/publications/cma-annual-report-and-accounts-2025-to-2026/annual-report-and-accounts-2025-to-2026) — case study 7.
- SI-C21-S03 — [Ofcom Online Nation 2025](https://www.ofcom.org.uk/siteassets/resources/documents/research-and-data/online-research/online-nation/2025/online-nations-report-2025.pdf) — p45 indexed extract.
- SI-C21-S04 — [Ofcom UK news habits 2025](https://www.ofcom.org.uk/media-use-and-attitudes/attitudes-to-news/top-trends-from-our-latest-look-at-the-uks-news-habits) — published findings extract.
- SI-C21-S05 — [Ofcom AI and news consumption 2026](https://www.ofcom.org.uk/media-use-and-attitudes/attitudes-to-news/one-in-five-brits-using-ai-to-keep-up-with-news) — published findings extract.
- SI-C21-S06 — [CMA case register](https://www.gov.uk/cma-cases/googles-general-search-and-search-advertising-services) — case register extract.

### SI-C22

- SI-C22-S01 — [W3C Architecture of the World Wide Web, Volume One](https://www.w3.org/TR/webarch/) — sections 2.3.1, 3.5.1–2 indexed extracts.
- SI-C22-S02 — [Sitemaps protocol](https://www.sitemaps.org/protocol.html) — XML schema and priority guidance extracts.
- SI-C22-S03 — [Google SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide) — indexing limitations and promotion extracts.
- SI-C22-S04 — [Google sitemap overview](https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview) — navigation and indexing limitations extract.

---

## 🌌 Constellations
🧿 🧬 🛰️ 🧪 — institutional identity and technical evidence.

---

## ✨ Stardust
semantic integrity, public broadcasting, search infrastructure, canonicalisation, entity resolution, multilingual discovery, independent indexing, provenance

---

## 🏮 Footer

*🛰️ Search And Information Architecture* is a living node of the **Polaris Protocol**. It contributes a technical framework for independent public-service discoverability and evidential accountability.

> 📡 Cross-references:
>
> - [🔤 Semantic Integrity](./🔤_semantic_integrity.md) — *overarching research framework*
> - [📚 Semantic Integrity Evidence Register](./📚_semantic_integrity_evidence_register.md) — *source traceability*
> - [🧠 AI And Semantic Processing](./🧠_ai_and_semantic_processing.md) — *computational acquisition and interpretation*
> - [🛠️ Institutional Identity Protection And Remediation](./🛠️_institutional_identity_protection_and_remediation.md) — *restoration and continuity*
>
> 🏮 Return To:
>
> - [Semantic Integrity](./🔤_semantic_integrity.md) — *local parent*
> - [Parent cluster](../README.md) — *provisional repository path*

*Survivor authorship is sovereign. Containment is never neutral.*

_Last updated: 2027-01-01_
