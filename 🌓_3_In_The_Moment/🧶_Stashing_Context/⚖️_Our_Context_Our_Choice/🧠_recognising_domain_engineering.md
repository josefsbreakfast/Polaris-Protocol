# 🧠 Recognising domain engineering
**First created:** 2026-12-28 | **Last updated:** 2026-12-28
*Recognising the specialist engineering already undertaken within craft communities, including the work required to make embodied expertise computationally usable.*

---

## 🛰️ Orientation

There is a difference between not knowing how to do something and not knowing what the people who went to university call the thing you already do. There is also a difference between knowing how to identify a market for knitting patterns and knowing how to engineer a knitted garment.

Neither distinction is particularly difficult to understand. Yet both matter enormously when we begin discussing the acquisition of craft knowledge by computational businesses. If the practitioner is classified exclusively as a consumer, hobbyist or content creator, the technical work she performs can disappear from the account of how a product was developed.

This node follows the argument in [💎 Context as collective bargaining power](./💎_context_as_collective_bargaining_power.md). Its purpose is recognition: identifying the competencies, activities and contributions that make domain engineering possible. It does not establish a professional accreditation scheme, a wage schedule or a universal right to payment for information already in circulation.

We are not trying to make everybody who knits into an engineer. We are trying to stop the knitting needles from functioning as evidence that engineering cannot possibly be taking place.

## ✨ Key Features

- Technical competence distinguished from institutional recognition and professional accreditation.
- Mathematics, physical systems, embodied judgement and operational context.
- Requirements engineering, computational representation and corrective labour.
- Distributed expertise, technical provenance and independent discoverability.
- Accessible recognition, international authority and voluntary participation.

---

## 01. 🧠 What we mean by domain engineering

Domain engineering is used here as a working analytical term: the application of specialist knowledge to the design, modification, diagnosis and validation of systems within a particular field. It is not a proposed protected title, nor is it intended to replace the narrower meanings of domain engineering in software product-line research.

| Concept | Distinction |
|---|---|
| Domain knowledge | Information about a particular field and its relationships. |
| Domain expertise | Reliable ability to select and apply that knowledge within relevant conditions. |
| Domain engineering | Designing, adapting, diagnosing or validating systems using that expertise. |
| Knowledge engineering | Making knowledge explicit and representable for a specified purpose. |
| Computational engineering | Applying computational methods to engineering problems. |
| Software engineering | Designing, implementing and maintaining software systems. |
| Technical research and validation | Investigating relationships and evaluating claims or solutions against evidence. |
| Professional accreditation | Institutional recognition against specified professional standards. |

These categories intersect but are not interchangeable. A textile specialist may identify a missing physical constraint in software without being able to implement the correction in code. A programmer may implement the correction without possessing the practical competence to discover it independently. Both contributions can be necessary.

Competence is also bounded. A person who can reliably construct a particular garment may not be able to design industrial machinery or establish the safety of a load-bearing textile. Recognition should identify what somebody can actually do, under which conditions, rather than confer an unrestricted status. Professional qualifications and regulated responsibilities remain important where applicable.

## 02. 🏛️ Who historically got to be an engineer?

The history of technical competence is not identical to the history of engineering institutions. Textile trades, guilds, apprenticeship, household production and industrial manufacture have organised knowledge through different relationships between labour, ownership and education. A guild credential, a factory job and a domestic practice can each involve substantial expertise, but confer very different social standing.

Knitting has not always been classified as a feminine leisure activity. Its occupational histories include commercial production and male practitioners, alongside women's paid and unpaid work. Fishermen's garments, nets, household textiles and industrial production should be investigated in their particular regional and historical settings rather than assembled into one universal chronology.

Wartime mobilisation provides a useful research question: when technical work becomes necessary to a national production system, how does its institutional classification change? Postwar domesticity provides the corresponding question about whether the competence disappears or merely changes location and recognition. Neither proposition establishes that all women experienced the same transition.

William Morris and the Arts and Crafts movement offer a route into questions of machinery, labour and the quality of production. Swadeshi, Khadi and Swaraj offer distinct routes into material production, colonial political economy and self-government. Knowledge sovereignty and the digital charkha are contemporary analytical extensions, not claims that these historical movements anticipated software licensing. Punk DIY, Riot Grrrl and fabriculture offer further histories of making and distributing things outside dominant commercial institutions.

The common question is who controls the means of exercising expertise. The histories themselves must remain distinct. Historical claims about occupational demographics, guild membership and wartime labour require regional primary-source verification.

## 03. 🧮 The mathematics she already knows

A practitioner can understand a relationship without recognising its academic notation. Consider gauge: if 22 stitches occupy 10 cm, a nominal circumference of 100 cm requires 220 stitches. If the pattern has a repeat of 12 stitches plus four fixed stitches, the admissible counts satisfy $N=12k+4$. The neighbouring admissible counts are 208 and 220; in this example 220 is exactly admissible. If the gauge changes to 24 stitches per 10 cm, the nominal target becomes 240, and the neighbouring admissible counts are 232 and 244, giving approximately 96.67 and 101.67 cm.

The choice is not merely rounding. It depends on ease, material behaviour, repeat placement and the intended fit. The practitioner is solving a constrained proportional problem.

Fair Isle repeats can involve periodicity, symmetry and modular reasoning; cable construction involves ordered crossings and structural relationships; garment shaping involves geometry, distributed increases and decreases, and the mapping of a three-dimensional body into constructible textile surfaces. Möbius construction makes the relationship between orientation and topology particularly visible. None of these descriptions implies that every cable is a mathematical knot or that a knitter automatically knows formal topology.

Ethnomathematics offers a research route for understanding mathematical activity in culturally situated practices. Formal notation can help communicate and generalise relationships; it is not the sole evidence that the relationships have been understood. Equally, practical success does not establish the ability to produce formal proofs. Education can connect these forms of competence rather than treating one as an absence of the other.

## 04. 🧬 The engineering of physical systems

A useful abstraction for loop construction is:

$$S_{t+1}=F(S_t,A_t,C_t)$$

Here the state includes active and held loops, their order and orientation, yarn position and relevant dependencies. The action is a construction operation. Context includes material properties, equipment, tension, boundary conditions and other relevant circumstances. The abstraction is not a calibrated physical simulator.

Consider a hypothetical round of 24 stitches containing 16 ordinary knit stitches, four knit-two-together operations and four yarn overs. The operations consume 24 existing stitches and produce 24 new stitches. The arithmetic is valid. Yet moving the yarn overs and decreases to different positions may change the lace motif, shaping distribution and relationship to adjacent rounds. Reversing a crossing or working into the wrong loop may likewise preserve the count while changing the structure.

| Validation layer | Question |
|---|---|
| Arithmetic | Are counts and numerical relationships consistent? |
| Operational | Can the operations be executed in the specified state? |
| Topological | Are the intended connections and orientations preserved? |
| Geometric | Does the structure achieve the required dimensions and shape? |
| Material | Does the chosen fibre and construction behave appropriately? |
| Functional | Does the resulting object meet its intended use? |

Syntax is a further preliminary layer. A syntactically valid instruction need not be executable. A valid structural representation need not predict friction, elasticity, deformation or blocked dimensions. A physically constructible garment need not be comfortable or accessible.

The engineering problem exists before the software does. Computational representation must preserve enough of that problem to support the intended operation and acknowledge what it cannot establish.

## 05. ✋ Embodied expertise is technical expertise

A knitter can feel a change in resistance before seeing the resulting defect. A potter may respond to deformation while forming clay; a woodworker may adjust an operation to the grain; a smith may use visual and acoustic information; a tailor may assess drape and fit; an instrument maker may evaluate resonance. These are examples of possible sensory contributions, not claims that all practitioners use the same cues.

A feedback abstraction is $O_t=H(S_t,Q_t)+\epsilon_t$, where observation depends on the physical state, the available sensory or measurement channels and uncertainty. The practitioner updates knowledge and action in response to the observation. Recording the hand movement alone may omit the observation that made that movement appropriate.

Tacit knowledge is not magic. Some relationships can be articulated, measured, instrumented or learned computationally. Others may be expensive to isolate, or poorly represented by a particular recording method. The distinction between habitual success, an articulated explanation and a validated causal relationship matters: practitioners can be mistaken about why a technique works.

Polanyi and research into embodied cognition are relevant theoretical leads. The practical objective is to identify the information required for reliable action, not to assert that human expertise is inherently inaccessible to machines.

## 06. 🧿 Context selection as an engineering competency

The action-selection model complements the physical state transition:

$$A_t=\pi(S_t,C_t,G)$$

The goal $G$ may concern fit, appearance, durability or accessibility. Context selection can be represented as $C_t=\sigma(K,T,S_t,G)$, selecting from available knowledge $K$ for task $T$. Neither expression asserts that human cognition literally implements this algorithm.

A practitioner deciding whether to substitute a yarn must select relevant properties rather than merely retrieve a list of yarns. Fibre composition, observed gauge, elasticity, drape, construction and intended use may matter differently. A missing measurement may require a swatch rather than a confident recommendation. A changed goal may require abandoning an otherwise valid operation.

The technical contribution includes identifying dependencies, preserving exceptions, rejecting irrelevant information and recognising when a decision is unsupported. Context selection is not synonymous with having a large archive. It is a capability exercised against a particular problem.

## 07. 💾 We were always here

Craft communities have histories of technological collaboration that predate contemporary generative AI. Faxed patterns, mailing lists, Usenet, independent websites, blogrings, LiveJournal, Craftster and Ravelry provide research routes into the development of distributed craft knowledge. Their specific chronologies and institutional histories require verification.

The technical activity includes designing representations, maintaining archives, troubleshooting tools, developing taxonomies and building software to solve practitioner-defined problems. Women's technology journalism, open-source participation and DIY computing are related historical strands, not evidence that every craft community participated in every one of them.

A platform can make an existing community more visible without having invented its expertise. Publication, indexing, retrieval, exposure and commercial opportunity are separate stages. The disappearance of an old website can make past participation difficult to document without demonstrating that participation never occurred.

The research objective is to recover those histories and their provenance, including counterexamples where new infrastructure genuinely enabled previously unavailable capabilities.

## 08. 🤖 Automation is not the whole competency

| Bounded operation | Wider capability not established by that operation alone |
|---|---|
| Bot farming | Adapting to unfamiliar game situations and goals. |
| Executing choreography | Improvising within changing physical constraints. |
| Reproducing a stitch | Selecting and adapting a construction method. |
| Rendering a textile | Producing a physically viable textile. |
| Generating instructions | Engineering a functional garment. |

These are comparisons of scope, not denials of the usefulness of automation. A deterministic calculator may outperform a person at arithmetic. A machine may execute a construction more consistently than a human. A specialised system can be excellent without possessing every surrounding capability.

The relevant question is what was tested, under which conditions, with what assistance and against what success criterion. Robotics research into cloth handling, machine knitting and adaptive manipulation must be distinguished from text generation and evaluated on its own tasks. Improved automation may reduce particular acquisition or intervention costs; that possibility belongs in the analysis rather than being treated as a threat to the argument.

## 09. 📐 Requirements engineering

Before implementing a solution, somebody must identify what the solution is supposed to achieve. For a garment adaptation tool, circumference is only one requirement. Movement, ease distribution, seam placement, fabric recovery, construction feasibility and sensory preferences may all matter.

Suppose a hypothetical wearer requires 104 cm finished circumference and unrestricted shoulder movement. A tool producing precisely 104 cm may still fail if the armhole geometry or fabric elasticity is unsuitable. A domain specialist can identify the missing requirements, propose tolerances and specify how to evaluate the garment. The programmer can then implement the relevant representation and constraints.

Requirements should distinguish mandatory conditions from preferences, measured quantities from estimates, and acceptance tests from aspirations. Some conditions require physical testing rather than software assertions. A practitioner who identifies an infeasible combination of requirements has contributed to the engineering process before a line of code is written.

## 10. 🛠️ When domain expertise becomes computational engineering

The lifecycle is iterative, not a one-way transfer from a person into a dataset.

| Stage | Possible specialist contribution |
|---|---|
| Requirements | Define intended outcomes and failure conditions. |
| Elicitation | Identify relevant relationships and exceptions. |
| Formalisation | Represent operations, states and dependencies. |
| Implementation | Select or evaluate algorithms and interfaces. |
| Experimentation | Compare outcomes under specified conditions. |
| Diagnosis and correction | Identify and resolve failures. |
| Validation | Establish the supported scope of a solution. |
| Deployment and maintenance | Update representations and investigate regressions. |

Deterministic arithmetic, constraint solvers, graph representations, geometric models, textile simulation, machine learning, robotics and hybrid architectures address different problems. A language model may assist with interpreting instructions without being the appropriate authority for stitch conservation. A structural validator may identify an impossible operation without predicting drape. A simulation may require material parameters and experimental calibration.

McCann and colleagues' machine-knitting compiler research, Narayanan and colleagues' computational knitting research, and textile simulation literature are provisional source leads for this distinction. They are not evidence that a particular proposed tool already works.

Ordinary teaching can be valuable without being commissioned knowledge engineering. Additional annotation, formalisation, controlled experimentation and maintenance are distinct activities. The person supplying them need not be the person implementing the software.

## 11. 🧮 Effective context and computational limitations

Advertised context length is an input-capacity specification, not a guarantee of reliable task performance. A task may fail because information is missing, retrieval fails, selection is inappropriate, compression removes dependencies, integration fails or the computational operation itself is unsupported.

An illustrative effective-capacity criterion is the largest tested context length for which task performance meets a declared threshold across the relevant shorter tested lengths. The conservative condition avoids assuming performance improves monotonically with length. The task distribution, threshold, repetitions and uncertainty must be specified; no capacity is estimated here.

A pattern exception can be lost even when the surrounding prose is retained. A useful representation should preserve units, numerical relationships, dependencies, conditions, provenance, version, uncertainty and contradictions. More documentation may help a knowledge deficit without repairing an implementation defect.

Inference-time context utilisation is distinct from training instability and from the physical competence of a robotic system. Lost in the Middle, RULER, NoLiMa, Context Rot and Context Length Alone Hurts LLM Performance Despite Perfect Retrieval are provisional literature leads. Their benchmark methods and findings require source-level checks. Text retrieval results must not be converted into measurements of physical knitting competence.

## 12. 🔬 The woman who fixed your algorithm

Consider a hypothetical generated lace pattern with the correct stitch count but decreases placed on the wrong side of the intended motif. A practitioner attempts the pattern, observes the distortion, identifies the dependency between the decrease direction and adjacent rows, proposes a corrected sequence and tests it in a swatch. She then documents the conditions under which the correction works.

The original output, observed failure, diagnosis, correction and physical validation are different contributions. A subsequent developer might formalise the dependency in a validator or use the example in evaluation. The corrected garment does not retrospectively establish that the original system could produce it without assistance.

| Performance category | What is being evaluated |
|---|---|
| Unassisted | Original system output under declared conditions. |
| Assisted | Output with specified practitioner intervention. |
| Reconstructed | Solution substantially developed by the practitioner. |

The example is hypothetical, not an observed benchmark or a completed physical experiment. A useful correction is also not proof of commercial acquisition. Keep five evidential questions separate: contribution, collection, authorisation, utilisation and benefit. Evidence of one does not establish the others. Nor does an error establish that a company deliberately generated defective output to obtain unpaid labour.

We can warn other knitters that something does not work without volunteering to become the entire quality assurance department.

## 13. 🧪 Recognising negative findings

A competent experiment may establish that a proposed construction fails under specified conditions. An inconclusive experiment may identify which variables need to be controlled next. A validator that reports an unsupported operation rather than inventing a result may be performing correctly.

Suppose two swatches use different needle sizes and different yarns. A difference in gauge cannot be attributed uniquely to needle size. Repeated measurements of one swatch are not independent material replicates. Recording those limitations is technical work, not an admission that the practitioner has failed.

Report passed, failed, conditional, unsupported, insufficient-information and superseded results separately. Preserve original observations and subsequent interpretations. Where physical validation remains necessary, say so. The success of the research activity is not identical to the success of the proposed product.

## 14. 🪞 The social classification of intelligence

| Familiar craft activity | Comparable technical function |
|---|---|
| Adapting a garment | Parametric design. |
| Recalculating a repeat | Constraint-based problem-solving. |
| Comparing controlled swatches | Material experimentation. |
| Diagnosing an instructional error | Technical diagnosis. |
| Testing a new construction | Prototype validation. |
| Documenting a reusable method | Procedural formalisation. |

These are functional comparisons, not automatic professional equivalences. The analytical question is whether similar intellectual work receives different recognition when performed in a domestic, recreational, commercial or accredited setting.

Feminist epistemology provides questions about whose testimony and expertise are recognised; feminist economics provides questions about the visibility and valuation of unpaid and reproductive labour; sociology of professions provides questions about institutional boundaries and credentials. These frameworks are not interchangeable, and their application here requires evidence rather than merely naming them.

Patriarchy is a plausible structural explanation for some patterns of undervaluation, not a substitute for investigating particular institutions, occupations and historical conditions. Class, race, disability and geography may interact with gender in different ways. The claim is not that all differences in occupational status are unjustified, but that status alone cannot establish the absence of competence.

## 15. 💰 Market intelligence is not domain intelligence

Identifying demand, obtaining capital, understanding the domain and delivering a reliable product are distinct capabilities. A market analyst may correctly identify demand for patterns while lacking the expertise to assess their constructibility. A highly competent practitioner may have no desire or resources to operate a commercial platform.

The Knitting.com episode is a research lead for investigating this distinction. Original commercial statements, archived material, chronology and independent reporting require verification before specific claims about investment, intentions or outcomes can be made. Practitioner-led developments such as Ravelry, Knit Picks and Tin Can Knits provide comparative leads, not automatically verified success metrics.

Commercial and domain expertise can complement one another. A business that commissions specialists, shares decisions and validates its products may be an example of productive collaboration. The comparison should include such cases rather than select only failures. The objective is to distinguish competencies, not to establish that commercial participation is inherently illegitimate.

## 16. 🏛️ Funding, visibility and institutional recognition

Recognition can influence access to capital, employment and public visibility; those resources can in turn increase opportunities to demonstrate competence. This is a plausible feedback mechanism, not a measured causal model in this manuscript.

A professional affiliation may be a useful signal of training. It may also omit people whose competence developed through apprenticeship, community practice or self-directed work. Public visibility depends on publication, indexing, distribution and access to audiences. It cannot be treated as a direct census of expertise.

Research into funding and demographic visibility must specify the population, time period, geography, selection process and denominators. Anecdotes about who appears on a conference stage cannot establish the composition of an entire technical community. Nor can unequal funding alone establish the precise mechanism responsible for it.

## 17. 🧰 Recognising specialist technical roles

| Role | Principal contribution | Example evidence |
|---|---|---|
| Domain specialist | Operational relationships | Relevant practical portfolio |
| Requirements specialist | Functional constraints | Requirements and acceptance criteria |
| Technical editor | Instructional consistency | Documented review |
| Sample maker | Physical implementation | Sample and implementation record |
| Material experimentalist | Material behaviour | Experimental observations |
| Knowledge engineer | Formal representation | Structured rules and dependencies |
| Corrective engineer | Diagnosis and correction | Failure and revision record |
| Independent validator | Acceptance testing | Version-specific evaluation |
| Accessibility specialist | Adaptive requirements | Functional assessment |
| Infrastructure maintainer | Continuing technical capacity | Maintenance and change records |

These are descriptive roles, not newly accredited titles. One person may perform several, or only a narrow part of one. A test knitter may be asked to implement a pattern, diagnose errors, develop corrections and evaluate a revised design; those tasks should not disappear into one undifferentiated label. The scope of the work determines the relevant competence and assessment. Detailed commissioning and compensation belong in the subsequent nodes.

## 18. 🎓 Recognition without compulsory credentialisation

Recognition should permit multiple routes: existing portfolios, documented experiments, practical demonstrations, peer assessment, qualifications and paid evaluation. The appropriate evidence depends on the risk and complexity of the task. A portfolio does not replace statutory qualifications where those are required.

An assessment should specify what it evaluates, how results are judged, whether the output has independent commercial utility and what subsequent use is permitted. Asking somebody to solve a real product defect as an unpaid eligibility test can combine assessment with useful engineering work. That distinction should be explicit before participation.

Accessible alternatives include written explanations, asynchronous demonstrations, reusable competency records and appropriately scoped paid trials. A practitioner should not need to repeatedly disclose personal circumstances or reproduce substantial unpaid work to establish the same competence. No universal certification body is proposed here.

## 19. 🕸️ Distributed engineering capacity

One practitioner may understand a particular fibre; another may know a regional construction; another may specialise in fit or accessibility. Comparative observations across these contexts can establish limitations that an individual experiment would miss. Distributed capacity includes the ability to locate expertise, compare observations, investigate disagreement and preserve validated relationships.

This is not simply a larger dataset. It is an ongoing capacity to undertake work. Intergenerational transmission and multilingual collaboration may preserve distinctions that a single central representation would flatten. Distributed validation still requires appropriate methods; agreement among practitioners is not automatically proof of a causal claim.

A directory, cooperative or research consortium may facilitate collaboration without acquiring ownership of every participant's knowledge. Representation requires a bounded mandate. Membership alone does not establish authority to disclose or negotiate on behalf of others.

## 20. 🔍 Discoverability without extractability

Independent domains, curated directories, webrings and specialist portfolios can make expertise easier to find. Discovery is distinct from access, redistribution, archiving, computational processing and commercial use. A directory can identify a specialist and describe their competence without publishing their complete operational archive.

Provenance should distinguish the resource, its version, its location and the specific claim validated. A metadata record can link to a public tutorial or indicate that further information is available by agreement. It need not contain the underlying restricted material. Technical authority should be attributable and correctable rather than inferred from search ranking alone.

Dublin Core, SKOS, PROV and related standards are candidate research leads, not a mandated architecture. Indexing preferences do not themselves establish legal rights or prevent copying. Preserve ordinary education, accessible resources and consumer warnings; do not encourage deceptive indexing, data poisoning or obstruction. Where there is slop, re-index.

## 21. 🧾 Attribution and technical provenance

A contribution record might identify the original output and version, the practitioner observation, diagnosis, proposed correction, experimental conditions, validation result and subsequent implementation. Each record should distinguish observed fact from interpretation and identify its permitted disclosure scope.

Attribution to a final computational product alone can obscure the distribution of work. Conversely, recording a contribution does not establish that the contribution is legally copyrightable, that the contributor owns the product or that a particular payment is owed. Technical provenance, legal authorship, ownership, remuneration and benefit sharing are distinct questions.

The purpose of provenance is to make the engineering process legible and support correction, reproducibility and appropriate recognition. It is not to compel practitioners to publish sensitive records. Detailed rights, permissions and contractual arrangements belong in the commercial knowledge transfer node.

## 22. ♿ Personalised and adaptive engineering

A hypothetical wearer has a 92 cm body circumference and requests 12 cm ease. At 22 stitches per 10 cm, the target of 104 cm corresponds to 228.8 stitches. If the construction requires a multiple of eight, 224 stitches yield approximately 101.82 cm and 232 yield 105.45 cm. Neither count is automatically correct: the intended ease, repeat placement, fabric recovery and functional requirements determine the choice.

A practitioner may additionally adapt fastening, seam position, sleeve geometry or texture to the wearer's movement and sensory preferences. The relevant requirement can often be expressed functionally without disclosing a diagnosis. Adaptive techniques are a source of engineering knowledge, not merely exceptions to a supposedly normal design.

Personal measurements supplied for fitting need not become a research dataset. Distinguish immediate use, retention, secondary modelling and publication. Accessibility includes physical, informational, temporal, linguistic and economic access; compliance with an interface standard alone does not establish accessibility of the whole craft process.

## 23. 🌍 Whose engineering are we recognising?

International recognition must account for different labour markets, educational institutions, languages, materials and cultural governance arrangements. Textile workers, informal practitioners, Indigenous knowledge holders, minority-language communities and disabled practitioners are not interchangeable categories.

Translation can be substantive technical work. UK crochet double crochet corresponds to US single crochet; UK treble corresponds to US double crochet. A translator must preserve operational equivalence rather than merely substitute words. Regional conventions, original terminology and validation should remain recoverable.

Recognising an individual's competence does not establish their authority to disclose collectively governed knowledge. Cultural authority and legal intellectual property rights may differ. Research into UNESCO cultural frameworks, Indigenous data governance and disability rights provides relevant leads requiring jurisdiction-specific interpretation.

Recognition arrangements should not depend on unpaid translation, expensive equipment, synchronous availability or the ability to finance materials in advance. These barriers belong in the international representation and marginalised-practitioner nodes as substantive design requirements.

## 24. ⚖️ Recognition is not remuneration

Recognition identifies a contribution. Commissioning specifies requested work. Payment compensates agreed activities or rights. Attribution records contributions. Ownership and benefit sharing address other relationships. None automatically establishes the others.

The cost of acquiring equivalent knowledge may inform an economic assessment, but it does not alone establish market value, an appropriate wage or a legal debt. Demand, alternatives, reliability, scope and bargaining conditions matter. Ordinary voluntary education and community participation should not be retrospectively converted into compulsory commercial transactions.

The next two nodes distinguish compensation for technical knowledge from working conditions for testing, diagnosis and validation. The present node supplies the vocabulary needed to identify those activities before negotiating their terms.

## 25. 🛠️ Engineering our own objectives

Practitioners can identify problems worth solving rather than merely respond to somebody else's product failures. Candidate tools include gauge calculators, garment adaptation systems, deterministic pattern validators, structural representations, textile simulation, accessible interfaces and local-first project records.

The development choice may be to adopt an existing tool, adapt it, integrate several components or develop something new. Compare alternatives on matched outcomes, including preparation, operation, verification, correction, recovery and maintenance. A tool that saves generation time but increases physical rework may not reduce total workload.

A local project record should distinguish original instructions, recommendations, confirmed actions and the actual textile state. Conflicting digital records require reconciliation with the physical object. Interoperability, portability, accessible interfaces and privacy are requirements rather than decorative additions.

The digital charkha is an organising metaphor for independent productive capacity, not a claim that a particular architecture has been implemented. No prototype, benchmark or physical test is reported here. The aim is to retain the feedback loop: identify a problem, engineer a solution, test it and retain the resulting knowledge on practitioner-defined terms.

## 26. 🧪 Counterarguments and limits

Domain knowledge may be independently acquired through research, public resources, experiments or improved automation. Some tasks require little specialist intervention. Existing software may outperform a proposed community tool. Qualifications can provide useful evidence and protect the public where work carries substantial risks. Practitioner judgement can be wrong, and communities can reproduce exclusions of their own.

These possibilities do not invalidate the distinction between competence and recognition. They constrain the claims that can be made about particular contributions, scarcity and bargaining power. Evidence of a useful correction does not establish continuing dependence on the person who supplied it. Evidence of a model limitation does not establish commercial demand for a remedy.

The framework should be revised if comparative evidence shows that its classifications do not improve assessment, attribution or practical outcomes. It should not create unnecessary administrative burdens or become a new gatekeeping mechanism. The argument remains valid even if machines become exceptionally good at knitting: recognise the actual work and capability wherever they occur, rather than assuming their presence or absence from institutional labels.

## 27. 🧶 You are also allowed to just knit

Recreation, pleasure, household production, cultural continuity, community education, experimentation and commercial engineering are different activities. They can overlap without one becoming the justification for all the others.

The point of recognising the mathematics in a jumper is not to require the person making it to write a mathematics paper. The point of recognising technical knowledge is not to require its sale. We can share freely, accept a commission, build our own tools, retain knowledge or decline participation altogether.

There is no requirement to turn the stash into a start-up. There is no requirement to turn a Saturday afternoon into a research and development department. We are allowed to have hobbies.

Recognition should enlarge the available choices, not remove the choice to do nothing commercially useful with our expertise.

## 28. 🔬 Research integration and verification

This manuscript integrates the seven-phase programme as an analytical synthesis. Research-task coverage is not equivalent to source-level verification. The following register routes outstanding obligations into the existing programme rather than creating a competing roadmap.

| ID | Claim or research obligation | Sections | Phase |
|---|---|---|---|
| DE01 | Occupational histories, gender, class and productive autonomy | 02, 14 | I, IV |
| DE02 | Ethnomathematics and formal versus practical competence | 03 | II |
| DE03 | Physical loop relationships and validation layers | 04 | II, VI |
| DE04 | Embodied observation and contextual selection | 05–06 | II, III |
| DE05 | Digital craft histories and participation versus visibility | 07, 16 | I, V |
| DE06 | Bounded automation, robotics and requirements | 08–10 | III, VI |
| DE07 | Effective context utilisation and benchmark limitations | 11 | III |
| DE08 | Intervention, negative findings and acquisition evidence | 12–13 | III, IV, VII |
| DE09 | Commercial cases, funding and social classification | 14–16 | IV |
| DE10 | Role taxonomy and accessible assessment | 17–18 | VII |
| DE11 | Distributed knowledge, indexing and provenance | 19–21 | V, VII |
| DE12 | Adaptive engineering and cultural authority | 22–23 | II, VI, VII |
| DE13 | Recognition, compensation and independent tools | 24–25 | IV, VI, VII |
| DE14 | Counterevidence and voluntary participation | 26–27 | I–VII |

The arithmetic examples are reproducible calculations under declared assumptions. The state-transition, observation and selection expressions are illustrative abstractions, not empirically fitted models. The pattern failure and garment examples are hypothetical. The role taxonomy and recognition arrangements are proposals. Historical, commercial, demographic and benchmark-specific findings require primary-source verification before being asserted as established results.

Provisional research leads include Polanyi on tacit knowledge; ethnomathematics literature; feminist epistemology and economics; historical sources on textile occupations, Morris, Swadeshi and digital craft communities; McCann and Narayanan on computational knitting; Liu and colleagues on Lost in the Middle; RULER and NoLiMa; Chroma's Context Rot; local-first software research; SKOS and PROV; and relevant cultural and disability rights frameworks. This is a lead register, not a verified bibliography. No quantitative benchmark result, wage statistic or commercial acquisition finding is claimed from these leads.

The remaining verification work includes counterexamples, historical chronology, benchmark methodology, contribution-level evidence, comparative compensation and jurisdiction-specific legal analysis. No interviews, external contact, community data collection, physical experiments or commercial negotiations have been undertaken or authorised by this manuscript.

---

## 🌌 Constellations
🧠 🧬 🧶 🛠️ ⚖️ — embodied competence, operational context, computational engineering and recognition of technical labour.

---

## ✨ Stardust
craft, domain engineering, embodied expertise, ethnomathematics, loop engineering, requirements engineering, corrective engineering, technical provenance, recognition, productive autonomy

---

## 🏮 Footer

*Recognising domain engineering* is a living node of the **Polaris Protocol**. It establishes the recognition framework for the Our Context, Our Choice cluster and routes the economic, institutional and contractual consequences into its sister nodes.

> 📡 Cross-references:
>
> - [💎 Context as collective bargaining power](./💎_context_as_collective_bargaining_power.md) — *foundational contextual argument*
> - [💰 Compensation for technical knowledge](./💰_compensation_for_technical_knowledge.md) — *planned valuation analysis*
> - [🧪 Fair wages for quality workers](./🧪_fair_wages_for_quality_workers.md) — *planned working conditions analysis*
> - [📜 Commercial knowledge transfer](./📜_commercial_knowledge_transfer.md) — *planned transfer arrangements*
> - [🌍 International craft representation](./🌍_international_craft_representation.md) — *planned international authority analysis*
> - [🕸️ Protections for marginalised practitioners](./🕸️_protections_for_marginalised_practitioners.md) — *planned accessibility and protection analysis*
> - [⚖️ Regulation and negotiating conditions](./⚖️_regulation_and_negotiating_conditions.md) — *planned legal analysis*
> - [🏛️ Cooperative governance models](./🏛️_cooperative_governance_models.md) — *planned institutional analysis*
> - [🐦‍🔥 Terms of future collaboration](./🐦‍🔥_terms_of_future_collaboration.md) — *planned collaboration framework*
> - [🗺️ Research roadmap](../🗺️_research_roadmap.md) — *existing research programme*
>
> 🏮 Return To:
>
> - [⚖️ Our Context, Our Choice](./README.md) — *1up*
> - [🧶 Stashing Context](../README.md) — *2up; repository link pending verification*
> - [🌓 In The Moment](../../README.md) — *3up; repository link pending verification*
> - [🌌 Polaris Protocol — Root](../../../README.md) — *root; repository link pending verification*

*Survivor authorship is sovereign. Containment is never neutral.*

_Last updated: 2026-12-28_
