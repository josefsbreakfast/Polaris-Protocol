# 💎 Context as collective bargaining power
**First created:** 2026-12-19 | **Last updated:** 2026-12-28  
*An examination of operational context within physical and computational loop engineering, the labour required to make that context computationally usable, and the potential collective bargaining power of craft communities.*

---

## 🛰️ Orientation

This node begins with knitting because it gives us a material system in which the consequences of contextual decisions can be inspected. Its argument extends to the terms on which specialist communities participate in computational development. We are not proposing that every community possesses the same kind of knowledge, or that all knowledge must become a commercial asset. We are asking who determines the purpose, conditions and beneficiaries of additional work that makes knowledge computationally usable.

The revision integrates the analytical work of the seven-phase Stashing Context programme. Completion of research-task coverage is not completion of empirical verification. The models below are explanatory or proposed evaluation frameworks; no new physical trials, model benchmarks, commercial negotiations or practitioner surveys have been conducted for this revision.

## ✨ Key Features

- Operational context, contextual selection and embodied engineering as distinct from mere information possession.
- The costs of codification, corrective engineering and validation, and the conditions under which these may create negotiating leverage.
- Purpose-specific disclosure, distributed stewardship and independent productive capacity.
- Legitimate representation, accessible participation and the right to decline commercial collaboration without abandoning the commons.

## 🧬 What We Mean by Context in Loop Engineering

Before we discuss the economic value of context, we need to be rather specific about what we mean by it. We are not simply talking about the history of knitting, the contents of somebody's pattern library or the general knowledge accumulated by a community. We mean context in the operational sense: the relevant conditions, relationships and constraints that inform the selection, execution and evaluation of an operation within a system.

Knitting is a particularly useful place to begin because we can hold the system in our hands. We can see an existing arrangement of loops, manipulate it and observe what happens when we change it. The operation we perform is dependent upon the structure already present. In performing it, we change the structure upon which the next operation will depend.

The yarn has properties. The loops have orientations. There are relationships between adjacent stitches, between rows and between different regions of the fabric. There are boundary conditions, including edges, joins and points of attachment. There is tension, friction and elasticity. There is a sequence of construction and an intended outcome. Some of these relationships become apparent only when we manipulate the material, remove it from the needles or finish the garment.

A simplified way of describing the transformation is:

$$
S_{t+1}=F(S_t,A_t,C_t)
$$

Here, $S_t$ is the current structural state, $A_t$ the operation, $C_t$ the relevant contextual conditions, and $F$ the transformation that produces the next state. This is an explanatory abstraction, not a validated textile simulation. State and context may overlap depending upon how the system is represented; the distinction is useful because it draws attention to conditions that a representation might otherwise omit.

A knitted loop is a physical structure. A computational loop is a mechanism for repeating operations. They are not the same thing. Nevertheless, both provide opportunities to examine state, dependencies, iteration and the consequences of performing an operation under particular conditions. An AI agent may also operate iteratively, receiving observations, selecting actions and updating its working state. Not every computational loop involves learning, and not every AI inference changes model parameters.

The comparison is useful precisely because we can demonstrate the difference between possessing an instruction and possessing the context necessary to make that instruction work. We can also demonstrate the consequences of getting that context wrong. Occasionally, we can demonstrate them by frogging an entire afternoon's work.

Throughout this essay, operational context refers to the conditions and relationships relevant to an operation. Context representation means expressing them in a usable form; context selection means identifying which of them matter; context application means using them to inform an operation. Feedback is information about the outcome. These are working definitions, not an assertion that every engineering discipline uses identical terminology.

A context window, by contrast, is the capacity available for model input during inference. It is one possible means of supplying contextual information, not a synonym for operational context itself. Model parameters, external memory, retrieval systems and physical sensors are also distinct mechanisms. We will need these distinctions if we are to discuss what we are actually being asked to give away.

## 🧠 Context Selection Is a Technical Operation

Consider the instruction *knit two together*. It is short enough to fit into a very small context window. That does not mean that the engineering problem it addresses is equally small.

The practitioner needs to know whether the stitches are mounted in the expected orientation, whether the decrease will lean in the intended direction, whether it belongs at that point in the pattern and whether the surrounding architecture will accommodate it. If we are adapting a garment, we may also need to consider how many decreases are required, where to distribute them and what they will do to the finished dimensions.

| Context | Why it matters |
|---|---|
| Stitch orientation | Affects how the decrease is formed and whether stitches twist. |
| Adjacent stitch architecture | Determines compatibility with the surrounding motif. |
| Fibre and yarn construction | Affect friction, elasticity and the appearance of the resulting fabric. |
| Garment position | Establishes the structural purpose of the decrease. |
| Construction sequence | Determines what subsequent operations must accommodate. |
| Intended fit and finishing | Inform whether the change is appropriate for the finished garment. |

An experienced knitter does not need to recite everything she knows about knitting before making this decision. She selects the context relevant to the problem. We can represent that selection of an operation schematically as:

$$
A_t=\pi(S_t,C_t,G)
$$

Here, $G$ is the intended outcome and $\pi$ represents a decision process. Again, this is an abstraction rather than a complete model of human cognition. The practitioner may revise the goal, discover a previously unnoticed constraint or change the way she understands the state itself.

The expertise is not simply the ability to perform the stitch. It includes knowing when to perform it, which implementation to use, when to change it, when not to perform it and how to recognise whether the result is acceptable. There may be several legitimate ways to achieve the same outcome. There may also be several superficially similar operations that produce quite different outcomes.

This is why we should be careful when somebody describes the work of an experienced craftsperson as supplying content. Identifying the dependencies that matter to a technical operation is itself technical work. A useful explanation of why one decrease works in one construction but not another may be considerably more valuable to an engineering project than another thousand photographs of decreases.

### Context Selection And Material Feedback

A representation of the state is not the state itself. An observation can be incomplete, noisy or dependent on the instrument and practitioner. We can express this schematically as $O_t=H(S_t,Q_t)+\epsilon_t$, where $Q_t$ denotes observation conditions. The next decision may depend on what has been learnt from that observation, not merely on the previous instruction. A working record can be updated as $K_{t+1}=U(K_t,O_t,A_t,S_{t+1})$. Neither equation implies that a machine has learnt simply because it has received feedback.

The distinction matters when a computational system proposes an operation and a person carries it out. A successful result after practitioner intervention is evidence about the combined process, not necessarily about the unassisted system. The original proposal, intervention, physical outcome and remaining uncertainty should be recorded separately. A stitch-count check may establish arithmetic consistency without establishing orientation, connectivity, material suitability or fit.

## 💎 Recognising the Contextual Resources We Already Possess

Craft communities have accumulated operational expertise through repeated interaction with physical materials. Some of it is explicitly taught. Some is acquired through observation, imitation and experimentation. Some is sufficiently habitual that the practitioner may struggle to explain how she knows that something is about to go wrong.

Material expertise tells us how a particular yarn behaves under tension. Structural expertise tells us what happens when we change the relationships between loops. Sequential expertise tells us why an operation needs to occur before another. Diagnostic expertise allows us to distinguish a problem with the instruction from a problem with its implementation. Validation expertise allows us to determine whether the resulting structure actually meets its requirements.

These categories are not exclusive. A tailor may combine knowledge of grain, drape, seam allowances and the movement of a body. A potter may respond to the resistance and moisture of clay. A smith may interpret visual, acoustic and tactile information while working metal. A woodworker may change an operation in response to grain direction. The relevant physical mechanisms differ, but each practitioner is selecting and applying context within a changing system.

There is a reason why watching somebody perform an operation is not necessarily sufficient to reproduce their competence. A recording may show the movement without revealing all the information used to decide upon that movement. It may not reveal what the practitioner felt, what alternatives she rejected or what would have caused her to stop.

We should not confuse the absence of formal technical credentials with the absence of technical expertise. Nor should we assume that the people who have historically been paid to describe engineering are necessarily the only people capable of doing it. Our argument is not that one gender possesses superior intelligence. It is that social recognition and technical competence have never been interchangeable measurements.

### Competence Before Credentials

The historical research programme places the Arts and Crafts movement, swadeshi and khadi, punk DIY and the early craft internet alongside the changing classification of textile work. These are distinct histories, not interchangeable political movements. Their relevance is the question of who controls productive knowledge, tools and distribution, and who is recognised as a technical worker. Historical claims about particular trades, gender transitions and regional institutions still require source-specific verification.

A practitioner can reason proportionally, geometrically or topologically without using the notation employed in a mathematics department. Conversely, familiarity with notation does not establish material competence. We should recognise the ability to explain, demonstrate, diagnose and validate a relationship without making an academic credential the sole admissible evidence of expertise. Nor should recognition require a person to undertake unpaid commercially useful tests.

## 🧶 The Stash Is not the Product

Fortunately, we already have considerable experience in accumulating valuable resources without any immediate intention of putting them into production. Buying yarn and using yarn are, as many of us have established through extensive independent research, two entirely separate hobbies.

The intellectual stash works rather similarly. We can possess considerable operational expertise without having converted it into a product suitable for commercial computational acquisition.

Teaching another knitter may involve showing her how to hold the yarn, demonstrating an operation and allowing her to feel the difference. She brings a body, previous experience and the capacity to interact with the material. We can respond to her particular difficulty without having to produce an exhaustive representation of every possible difficulty.

Developing a computational representation may require different work. We may need to identify the relevant state variables, record the material properties, specify alternative operations, annotate failures and test the relationships across a range of circumstances. We may need to decide which observations are reliable enough to use and which are peculiar to one material or practitioner.

None of this means that machines cannot acquire the necessary competence. It means that the process of acquiring it has requirements and costs. Some of the work may be automated; some may be accomplished through independent research; some may benefit considerably from the participation of experienced practitioners.

The existence of our knowledge does not mean that we have already undertaken that additional work. The existence of our stash does not constitute consent to somebody else's project.

### From Possession To Productive Capability

| Stage | Distinct work or condition |
|---|---|
| Possession | Knowledge held by a person or community. |
| Articulation | Making an implicit relationship explicit. |
| Codification | Expressing it in a representation suitable for a specified purpose. |
| Implementation | Incorporating the representation into a working process or tool. |
| Validation | Establishing what works, under which conditions, and with what limitations. |
| Deployment | Making the capability available in an operational setting. |
| Maintenance | Correcting, updating and preserving the capability. |
| Utilisation | Actual application of the capability to a task. |

These stages can overlap or recur. None establishes the next by itself. An annotated pattern is not necessarily executable; an executable pattern is not necessarily physically valid; a validated tool is not necessarily commercially deployed. The labour and permissions associated with each stage may differ.

This is also why a tutorial freely offered to another knitter need not be treated as an offer to undertake every subsequent stage for a commercial developer. The tutorial can remain free. The research commission can still be paid.

## 🤖 A Bigger Stash Does not Make You a Better Knitter

There is a particularly entertaining complication in the computational acquisition of context: having more information available does not necessarily mean that a system becomes better at using it.

A model may have access to a relevant instruction and still fail to identify the dependency that makes it applicable. It may retrieve the correct passage but combine it incorrectly with another constraint. It may be capable of handling a simple instruction in isolation yet struggle when the instruction is embedded in a long, heterogeneous input.

Acquisition, representation, retrieval, selection, integration, application and validation are distinct engineering problems. Increasing input capacity addresses only part of that sequence. A system may also use external tools, structured state, retrieval or specialist algorithms to manage these problems rather than placing everything into one enormous prompt.

The research programme therefore includes the distinction between advertised and effective context capacity, long-context performance degradation and context selection as technical expertise. Initial literature leads include *Lost in the Middle*, *RULER*, *NoLiMa*, *Context Rot* and *Context Length Alone Hurts LLM Performance Despite Perfect Retrieval*. Their bibliographic details, methods and findings require primary-source verification under roadmap Sections 3.14–3.16. No numerical benchmark result is relied upon here.

We should distinguish degradation during long-context inference from instability during training. We should also avoid treating findings from text benchmarks as direct measurements of physical craft competence. Architectures and methods may improve, and performance depends upon the task and the system being evaluated.

The proposition worth investigating is that increasing access to information may not remove the need to understand which information matters and how it relates to an operation. If specialist contextual selection remains difficult, the work of practitioners who can explain and validate those relationships may remain valuable.

A bigger yarn stash does not automatically produce a better jumper. Apparently, this is a lesson civilisation may need to learn in more than one department.

### Effective Context And Dependency Preservation

For a specified task family $T$, system configuration and reliability threshold $\tau$, we can define a conservative effective capacity as the largest tested input length for which performance meets the threshold at that length and all shorter tested lengths. This is a proposed measurement convention, not a universal property of a model. Repeated trials, input composition, position of relevant evidence, retrieval conditions and uncertainty must be reported. Performance need not decline monotonically with length.

A useful context-selection process preserves units, dependencies, exceptions, material conditions, version information, practitioner decisions and unresolved contradictions. Compression that retains a stitch count but loses the condition under which it applies may preserve words whilst destroying operational usefulness. Retrieval success, arithmetic success, structural success and physical success therefore need separate measures.

The relevant comparison is between complete workflows: conventional practice, specialist deterministic tools, language-model assistance and integrated systems. Count preparation, operation, verification, correction and recovery, including physical work where it differs. An apparently rapid answer that requires an afternoon of corrective labour is not necessarily a rapid solution. No comparative performance result is claimed here.

## 💰 The Cost of Acquiring Operational Context

Consider a tool we might actually want: software that helps us adapt a garment to our own measurements, needle tension, chosen yarn, stitch architecture and preferred fit. It would be rather nice to have such a tool. We do not need to pretend otherwise in order to discuss the terms under which it is developed.

A basic gauge calculator can use straightforward arithmetic. A more ambitious tool must contend with the relationship between gauge, material behaviour, construction and fit. A swatch may behave differently after washing. A cable panel may draw in differently from stocking stitch. A garment may require changes that cannot be achieved by multiplying every stitch count by the same factor.

Developing reliable software may therefore involve several kinds of work:

| Activity | Contribution |
|---|---|
| Acquisition and elicitation | Locate expertise and identify contextual relationships used implicitly. |
| Representation and annotation | Express relationships between state, operation, conditions and outcome. |
| Experimentation | Establish how materials behave under specified conditions. |
| Diagnosis and correction | Identify why a proposed operation fails and develop alternatives. |
| Validation | Test whether the alternatives work across relevant circumstances. |
| Integration and maintenance | Incorporate the findings into a tool and update them when requirements change. |

These activities have costs in time, materials, computational resources and foregone alternative work. A practitioner who already understands the relevant dependencies may reduce the cost of discovering them. A community capable of testing across different materials and techniques may reduce uncertainty about whether a representation generalises.

That does not mean we own the laws of physics. It means that identifying, representing and validating the application of those laws to a particular engineering problem is work. We are perfectly capable of recognising that distinction when an engineer is employed to develop a commercial product. We should be equally capable of recognising it when the engineer happens to be holding knitting needles.

The value of a contribution cannot be inferred solely from the cost of producing it. Commercial demand, alternatives and the reliability of the contribution also matter. Nevertheless, the cost of acquiring equivalent expertise is a reasonable starting point for investigating its economic significance.

### Acquisition Cost Is Not The Price Of Knowledge

A provisional cost model for a specified codification project is

$$
C_{cod}=\sum_i h_i r_i+M+E+V+O
$$

where hours and rates describe distinct labour activities, $M$ materials, $E$ equipment, $V$ separately accounted validation and $O$ overhead. Avoid double counting validation labour already included in the sum. This is a costing framework, not an estimate of market value or a prescribed wage.

For illustration, eighteen hours of specialist work at an assumed £30 per hour, £45 of materials and £15 of equipment costs total £600. This is a fictional commission, not evidence of prevailing rates. It excludes any separately negotiated licence, exclusivity, maintenance or benefit-sharing arrangement.

Replacement cost asks what equivalent capability would cost to obtain elsewhere. Opportunity cost asks what the practitioner forgoes. Commercial value depends on demand and the application. Compensation is what is actually agreed and paid. Bargaining power concerns the ability to influence those terms. These are related but not interchangeable quantities. An expensive failed experiment can be commercially unhelpful; a short diagnostic intervention can save considerable development work. Neither observation establishes a universal price.

## ♻️ Do not Negotiate Against Yourself

Suppose an AI-generated knitting pattern contains an instruction that cannot produce the intended structure. A practitioner attempts it, discovers the problem and explains the failure. She identifies the missing contextual relationship, proposes a correction and tests it physically.

The resulting explanation may be useful to other knitters. It may also be useful to somebody developing a computational system.

The important part of this feedback loop is not necessarily the corrected instruction. It may be the relationship between the original instruction, the circumstances under which it failed, the reason for the failure and the conditions under which the alternative succeeds.

```text
Proposed operation
        ↓
Physical implementation
        ↓
Observed failure
        ↓
Contextual diagnosis
        ↓
Alternative operation
        ↓
Physical validation
        ↓
Additional operational context
```

If that information is published, it may become available for subsequent acquisition. Whether it is actually collected, used for retrieval, incorporated into an evaluation dataset or used in training depends upon the system and the circumstances. We should not confuse possible acquisition with demonstrated acquisition. Nor do we need to assume that the original failure was deliberately produced to solicit corrective labour.

The point is that we can recognise the value of the work before deciding how much of it we wish to undertake and where we wish to publish it. Warning another knitter that a pattern does not work is not the same obligation as developing a comprehensive, annotated engineering explanation of its failures for a commercial system.

We should continue to teach one another, protect consumers and share useful information. We should also be free to decide that some additional research is better undertaken within our own projects or under agreed commercial terms.

Where there is slop, we can re-index. We can direct people towards reliable resources, strengthen our own networks and decide what problems we actually want to solve. We do not have to allow the failures of somebody else's product to determine the entire direction of our technical labour.

### Corrective Engineering And The Evidence Chain

Record the original output and version, initial assessment, physical attempt, intervention, revised operation, validation conditions and limitations. Distinguish a negative finding from an inconclusive trial. Competently performed work should not become unpaid merely because the result is negative. An unsuccessful experiment is not necessarily unsuccessful work.

The commercial question requires five separately evidenced stages:

| Stage | Evidence required |
|---|---|
| E1 — Contribution | What was actually produced or disclosed, by whom and when? |
| E2 — Collection | Was the contribution acquired by the relevant organisation or system? |
| E3 — Authorisation | What permission, licence, agreement or other applicable legal basis governed the relevant activity? |
| E4 — Utilisation | Was it used for retrieval, evaluation, training, product correction or another specified purpose? |
| E5 — Benefit | What attributable benefit, if any, resulted, and to whom? |

These are evidential distinctions, not a claim that authorisation always occurs after collection or that consent is the only possible legal basis. Evidence at one stage does not establish the others. No particular developer's collection, utilisation or benefit is established by the examples in this node. There is no evidence here that defective patterns are intentionally generated to induce unpaid correction, and no calculated cost constitutes a debt owed by a particular company.

A consumer warning, a voluntary community explanation and a commissioned comparative engineering report can coexist. We can protect one another without treating every defective product as a research assignment.

## 🕸️ Individual Expertise, Collective Engineering Capacity

The contextual expertise of craft communities is distributed. One practitioner may understand a particular fibre exceptionally well. Another may have extensive experience of adapting garments for different bodies. Another may know construction techniques that are rarely documented in the language of the commercial developer.

Their collective capacity is not simply the sum of their pattern libraries. It includes the ability to compare observations, identify disagreements, investigate exceptions and validate results across different circumstances. A technique that works for one practitioner may need modification for another. That variation is itself useful engineering information.

Independent domains, directories, webrings, mailing lists and specialist communities can help us locate expertise without requiring every practitioner to publish an exhaustive account of it. A directory of expertise is not the same thing as a comprehensive engineering dataset.

We can make it easier for a person to find a reliable teacher, a specialist pattern editor or a community working with a particular material. We can improve the signal available to other craftspeople without making unrestricted commercial acquisition the organising principle of our infrastructure.

This is also why collective capacity does not require a single institution to possess everybody's knowledge. A distributed commons can remain distributed. The relationships between its participants are part of its strength, and those relationships should not be confused with a mandate to sell their expertise.

### Discoverability Without Compulsory Disclosure

A directory may identify a specialist, language, technique, resource version and access route without publishing the underlying technical archive. Provenance should distinguish the source of an assertion, the version examined, the operation tested and the conditions of validation. A link is not a licence; a licence is not a physical validation certificate.

Independent domains, portable records and community-curated indexes are possible ways to reduce dependence on a single discovery intermediary. Metadata-only indexing is a useful default where appropriate, not a requirement to expose private metadata. Archiving, full-text redistribution, embedding generation, retrieval and training require separate consideration. Existing lawful uses and licences remain relevant. The objective is reliable discovery and meaningful choice, not deceptive indexing or obstruction of independent research.

A collective can provide shared discovery, commissioning administration, translation and validation infrastructure without claiming ownership of its members' background knowledge. Membership does not constitute a mandate to negotiate every use of that knowledge.

## ⚖️ What Actually Creates Bargaining Power?

Possessing valuable operational expertise does not automatically give us bargaining power. We need to examine the conditions under which the expertise matters to a prospective collaborator and the conditions under which we can meaningfully decline an offer.

| Factor | Potential significance |
|---|---|
| Contextual scarcity | Difficulty acquiring equivalent reliable operational relationships. |
| Substitutability | Availability of alternative expertise or methods of learning. |
| Acquisition cost | Expense of independent discovery, representation and validation. |
| Commercial demand | Value of the application to a prospective purchaser. |
| Collective organisation | Capacity to negotiate legitimate common terms. |
| Legal protection | Ability to enforce applicable rights and agreements. |
| Independent infrastructure | Ability to pursue our own objectives without the proposed arrangement. |
| Alternative income | Practical ability to decline unfavourable work. |

Contextual scarcity is used here as a working concept: difficulty in acquiring relevant, reliable and usable contextual information. It does not mean that information is necessarily secret, nor that a community has an exclusive legal right to it.

A developer may independently discover the same relationship, obtain it from an existing public resource or develop a different method that avoids the need for it. Commercial demand may be smaller than we anticipate. Practitioners may disagree about whether they want to participate. Some may need immediate income and have little practical capacity to wait.

These are reasons to investigate bargaining conditions, not reasons to assume that there is no value in the expertise. Collective organisation can potentially reduce some of the asymmetries between individual practitioners and large organisations, but its effectiveness depends upon legitimate representation, resources and applicable law.

Formal collective bargaining in employment law is not identical to collective commercial negotiation by independent practitioners. Competition law, employment status and jurisdiction matter. We should investigate appropriate cooperative and representative arrangements rather than assume that any proposed agreement is automatically lawful or enforceable.

The purpose of recognising operational context as a resource is to make negotiation possible where appropriate. It is not to announce that we have already established a monopoly over it.

### The Practical Capacity To Decline

A prospective collaborator compares the cost and reliability of obtaining equivalent capability through independent discovery, existing resources, commissioned expertise or a different technical approach. Compare like outcomes, including validation, maintenance and intervention costs. A cheap but unreliable substitute is not equivalent merely because it produces an answer.

For the practitioner, the relevant alternative may be paid work elsewhere, an independent project or simply not undertaking the commission. A simplified financial runway model is $T=R/(E-I)$ for reserves $R$, expenditure $E$ and recurring income $I$, when $E>I$ and the assumptions remain stable. This is an illustration of liquidity constraints, not a prescription that anyone should wait or sacrifice income. When income covers expenditure, this particular depletion model does not apply.

Shared infrastructure may reduce administrative burdens, but it has costs of its own. For example, an entirely hypothetical annual budget of £18,000, offset by £6,000 of other income and shared equally by 250 members, would require £4 per member per month. It is not a forecast or an agreed membership fee. Accessibility, maintenance, governance and legal support must be included rather than treated as free labour. If collective arrangements cost more than the benefits they deliver, or reduce members' control, they require revision.

The economic proposition is conditional: independent alternatives and legitimate organisation may improve negotiating capacity. It would be weakened by evidence of readily available equivalent substitutes, absent demand, excessive administrative burdens or better existing arrangements.

## 🌌 The Strategic Value of Waiting

We are not obliged to undertake every possible act of computational codification at the earliest moment at which it becomes technically feasible. We can continue making things, teaching one another and developing our own tools whilst we consider the conditions of additional commercial participation.

Waiting may allow us to improve independent discovery infrastructure, establish cooperative arrangements, investigate appropriate compensation and observe regulatory developments. It may also allow us to develop better methods of representing operational context ourselves, so that we can decide what a useful technical collaboration would look like.

There are several possible futures. Continued AI investment could increase demand for specialist expertise. Improved architectures or robotic learning could reduce some acquisition costs. A market correction could reduce demand or change commercial priorities. Stronger regulation might improve consent and compensation arrangements; fragmented regulation might make independent infrastructure more important.

None of these outcomes is guaranteed. Waiting also has costs: opportunities may disappear, knowledge may be lost if it is not transmitted, and other parties may independently develop equivalent techniques. Retaining context should not mean abandoning intergenerational teaching or failing to preserve knowledge that communities wish to preserve.

We should distinguish a decision not to accelerate additional commercial codification from a decision not to document anything at all. We can preserve our knowledge on terms appropriate to its holders and still decide when further work is warranted.

The strategy does not require the AI industry to collapse. It does not require computational systems to remain incapable of knitting. It requires us to consider whether our choices are better served by undertaking particular work now, later, independently or under negotiated conditions.

### Waiting As A Choice, Not A Duty

Distinguish retaining unpublished work, continuing ordinary education, preserving knowledge for future generations, undertaking independent development and accepting a commission. These choices need not be made collectively or at the same time. A community may choose open publication; an individual may need immediate paid work. Neither should be treated as betraying the other.

Waiting is valuable only in relation to alternatives, costs and objectives. It may improve terms or preserve options, but it may also lose opportunities or impose hardship. No prediction about AI investment, market correction or future capability is required for the right to decline additional work.

## 🌍 Whose Context Are We Negotiating With?

The expertise relevant to textile engineering is not confined to affluent, English-speaking online craft communities. It is distributed across regions, materials, languages, occupations and traditions. The global distribution of textile production and the distribution of its economic rewards are not necessarily the same thing.

A commercial system may benefit from operational relationships maintained by people who have never described themselves as engineers, who have limited access to formal education or whose work is largely invisible in the online spaces familiar to its developers.

We should recognise the importance of textile workers in the Global South, Indigenous and traditional knowledge holders, minority-language communities, informal workers and practitioners whose expertise has been underestimated because of gender, class, disability or other forms of marginalisation.

We must also distinguish individual expertise, collaboratively developed representations and knowledge governed by particular cultural communities. A practitioner may be able to negotiate the use of her own work without having authority to negotiate the use of everything she was taught. An organisation may represent its members without representing an entire tradition.

The same principle of contextual sovereignty that we claim for ourselves must apply to others. We cannot respond to commercial appropriation by appointing ourselves the commercial representatives of people who have not authorised us to act for them.

International representation, accessible participation, translation and legitimate governance are therefore substantive engineering and economic concerns, not decorative additions to a compensation policy. Excluding practitioners can exclude the very contextual relationships a system needs to understand.

### Representation, Language And Accessibility

Even apparently simple notation can conceal contextual differences: UK crochet double crochet corresponds to US single crochet. Translation therefore involves operational equivalence, not just substituting words. Preserve original terminology, regional conventions, alternative labels and the conditions under which equivalence holds. Translation and validation are specialist labour.

Accessible participation may require written or asynchronous communication, flexible milestones, alternative demonstrations of competence, accessible formats and advance provision of materials. A practitioner should not have to disclose a diagnosis to establish a functional requirement. International arrangements must also consider currency, payment access, connectivity, time zones and local costs rather than treating lower wages as the sole reason to commission work abroad.

The same analytical questions extend to linguistic, cultural, creative and other specialist communities, but authority and rights must be determined in their own contexts. Indigenous and customary knowledge governance must not be collapsed into a generic model of individual copyright. No organisation is presumed to represent a community merely because it can locate its members.

## 🗝️ Sovereignty Without Enclosure

The commons is not the problem. The ability to learn from one another is one of the reasons we possess the expertise we are discussing. We should not dismantle that infrastructure in an attempt to protect ourselves from an economic model that undervalues it.

We can encourage beginner education, intergenerational transmission, independent experimentation and accessible public resources. We can respect the rights of individual authors and the governance arrangements of particular communities. We can also distinguish ordinary teaching from commissioned annotation, comparative testing and commercial engineering research.

The distinction is not simply between a human and a machine accessing information. It concerns the purpose of the activity, the work involved, the applicable rights and the conditions under which additional information is supplied.

Publicly available information may already be usable by others under applicable law. A preference about machine use does not necessarily create an enforceable restriction. Conversely, commissioned research can be governed by agreements concerning payment, attribution, confidentiality and secondary use, subject to the relevant legal framework.

We should not claim ownership of mathematics, physics or the basic mechanics of knitting. We should not create a new gatekeeping class that demands payment from people simply because they wish to learn a craft. Nor should participation in the commons require people to make their personal measurements, private records or unpublished technical work available for commercial development.

Contextual sovereignty, as used here, is the capacity to exercise meaningful discretion over additional contextual disclosure, codification and use. It is an objective for governance, not a claim that existing law already provides complete control.

### Purpose-Specific Stewardship

| Activity | Question to settle separately |
|---|---|
| Private project record | Who can access it, and can it remain local? |
| Public educational resource | What has actually been published and under which terms? |
| Research or evaluation | What material, purpose, recipients and reporting are authorised? |
| Commercial development | What work, payment, rights and subsequent uses are agreed? |
| Maintenance and withdrawal | What can be corrected, removed from an index or discontinued, and what cannot be recalled? |

Inference, retrieval, evaluation, fine-tuning, foundation-model training, synthetic-data generation and deployment are not interchangeable purposes. Agreements should distinguish them where relevant. Background knowledge, newly commissioned work, personal information and shared infrastructure may be governed differently. Existing public-domain material, lawful independent learning and previously granted licences must be respected. Withdrawal of a listing does not guarantee deletion of copies or reversal of model influence; an open licence may not be revocable for existing compliant uses.

This is a proposed governance framework, not a statement that current law supplies every requested control. Copyright, design rights, database rights, confidentiality, data protection, contract, employment and competition law require jurisdiction-specific examination. Individual consent, collective mandate and cultural authority are distinct. Detailed legal analysis belongs in the regulation and knowledge-transfer nodes.

## 🛠️ Our Alternative to Somebody Else's Business Model

We can use our operational expertise to develop technologies that we actually want. There is no requirement that the most useful application of computational craft should be the one currently being proposed by a large technology company.

We may want gauge calculators, garment adaptation software, accessible pattern interfaces, deterministic structural checks, textile simulation or local-first tools that retain our personal contextual information on devices we control. Some problems may be better addressed through explicit mathematical relationships than through a language model. Others may benefit from combining specialist software with machine learning.

The important question is which operational relationships the tool needs to represent, and who determines that. We can begin with the problem experienced by the practitioner rather than the capabilities of a product somebody wishes to sell.

Our own engineering loop might proceed from identifying a problem, selecting relevant context and developing a tool, through physical testing, diagnosis and revision. We can then decide which findings to publish, which to retain for further work and which might warrant a negotiated collaboration.

We can also decide that a particular tool should be open source. Open collaboration is not incompatible with sovereignty when the people undertaking the work have meaningful choices about their participation and the applicable terms. Nor does an open-source licence necessarily settle every question about personal data, separately held knowledge or commissioned research.

Independent productive capacity matters even if we never negotiate with a commercial AI developer. It gives us tools, strengthens our communities and allows us to pursue the pleasure of making things. The ability to make a ridiculous handbag without becoming an unpaid research department is a perfectly respectable technological objective.

### Independent Tools As A Credible Alternative

Begin with the practitioner's problem and retain the authoritative project record separately from generated recommendations. A local-first architecture could combine structured context, deterministic arithmetic, structural checks, optional language-model assistance and physical reconciliation. Open source, open formats, open content and open governance are separate decisions.

For example, a target circumference of 104 cm at 22 stitches per 10 cm implies 228.8 stitches before repeat constraints. With a repeat of eight and no other constraints, 224 stitches give approximately 101.8 cm and 232 give 105.5 cm. Neither is automatically correct: the practitioner must decide which fit and construction constraints matter, and the actual fabric must be checked. The arithmetic is illustrative, not a validated garment pattern.

A proposed tool should expose assumptions, preserve versions, distinguish confirmed actions from suggestions, support correction and export, and abstain when the required context is missing. Physical validation, accessibility, privacy and maintenance belong in the design rather than being deferred until deployment. Compare existing tools before commissioning new ones; independent capacity need not mean reinventing everything.

The garment should be adapted to the person. The person should not have to become a dataset in order to obtain the garment.

## 💎 Our Context, Our Choice

The economic argument begins with the engineering. We understand relationships between operations, physical conditions, system states and intended outcomes. We understand that the next operation occurs within a context altered by the previous one. We know how to select relevant information, respond to feedback and correct failures.

Making that expertise computationally usable may require additional intellectual labour. We should recognise that labour before deciding how much of it we wish to undertake, for whom and under what conditions.

There is something rather funny about a civilisation capable of investing extraordinary resources in advanced military technology whilst still encountering difficulties with the production of a reliable knitting pattern. The comparison is not a technical benchmark: these are different engineering problems with different requirements and investment histories. It is, however, a reasonable invitation to reconsider which forms of expertise we have been taught to recognise.

We can choose to share knowledge freely with one another. We can choose to undertake paid research. We can choose to build independent tools. We can choose to wait whilst we develop better arrangements. We can also choose not to participate in a particular commercial project at all.

The point of bargaining power is not that we must eventually sell what we possess. It is that we should retain the capacity to decide. The dragon does not have to sell the diamonds simply because somebody has identified a possible commercial application.

Our loops. Our labour. Our context. Our choice.

---

## 🧭 From Principle To Negotiating Conditions

The following sequence is a proposed route for voluntary collaboration, not an established representative institution or a mandate to negotiate.

1. Identify the problem, the required expertise and the people authorised to decide about it.
2. Distinguish existing public resources from additional work and separately held knowledge.
3. Agree scope, payment, materials, access, permitted purposes and reporting before useful commissioned work begins.
4. Record original outputs, interventions, negative findings and validation limits without making payment contingent on favourable results.
5. Agree any secondary use, maintenance, attribution, termination and subsequent commercial arrangements separately where necessary.
6. Preserve independent alternatives, portability and the ability to decline future work.

A shared service, producer cooperative, worker cooperative, federation or licensing administrator may support parts of this sequence. None is assumed to be the appropriate legal form. Representation must be voluntary, bounded and accountable. The ability to leave, the costs of administration and the risk of funder capture are design constraints. No universal mandate, exclusive claim to a technique or compulsory commercialisation follows from the argument.

The nine sister nodes develop these questions in detail. This node establishes why they belong together.

## 🔬 Research and Verification Route

This remains a foundational argument, now expanded through analytical research integration, not a completed empirical or legal assessment. The following questions belong within the existing research programme rather than a competing roadmap.

| ID | Question | Roadmap route |
|---|---|---|
| CB01 | Which relationships determine successful physical loop operations? | 2.4–2.7 |
| CB02 | How do practitioners select relevant operational context? | 2.8–2.10; 3.16 |
| CB03 | How does operational context differ from procedural instructions? | 3.1–3.4 |
| CB04 | What work is required for computational representation? | 3.5–3.9 |
| CB05 | How do context capacity and utilisation affect reliability? | 3.14–3.16 |
| CB06 | What value arises from diagnosis, correction and validation? | 3.9–3.11; 4.5–4.7 |
| CB07 | When does contextual scarcity create leverage? | 3.13; 4.10–4.11 |
| CB08 | How can distributed expertise become collective capacity? | 5.10; 7.3; 7.7 |
| CB09 | What developments might alter acquisition costs? | 3.5–3.8; 3.12–3.16 |
| CB10 | What are the benefits and limitations of waiting? | 4.11; 7.4 |
| CB11 | How can international representation avoid appropriation? | 7.8–7.9 |
| CB12 | How can stewardship avoid enclosing the commons? | 7.1–7.3; 7.12 |
| CB13 | How can independent development strengthen negotiating capacity? | 6.11–6.12; 7.11 |

Verification requires textile engineering literature and physical demonstrations; computational research and benchmark-specific analysis; research into embodied cognition and tacit knowledge; documented development costs and commercial feedback mechanisms; labour economics, commons governance and jurisdiction-specific legal analysis. Michael Polanyi, Elinor Ostrom and Friedrich Hayek are preliminary theoretical leads concerning tacit, collectively governed and distributed knowledge respectively, not a verified bibliography or a claim that their work establishes this essay's conclusions.

The subsequent nodes will address recognition of domain engineering, compensation for technical knowledge, fair wages for quality workers, commercial knowledge transfer, international representation, protections for marginalised practitioners, regulation, cooperative governance and terms of future collaboration. Detailed wage calculations, legal proposals and institutional designs remain reserved for those nodes.

---

### Research Integration And Outstanding Evidence

The seven-phase programme has completed its initial analytical coverage (84 tasks) and accelerated synthesis (21 tasks). These counts describe task coverage, not verified source counts. The CB identifiers above remain the routing keys for the original questions.

| CB route | Integrated analytical work | Remaining verification |
|---|---|---|
| CB01–CB03 | State, operation, material feedback, contextual selection and embodied competence | Textile mechanics, historical and cognition literature; physical demonstrations |
| CB04–CB05 | Codification lifecycle, effective context and dependency preservation | Primary computational papers, benchmark methods and task-specific results |
| CB06–CB07 | Corrective engineering, evidence chain, acquisition and substitution costs | Documented commissions, labour rates, commercial use and benefit evidence |
| CB08–CB09 | Distributed discovery, provenance and alternative acquisition routes | Infrastructure case studies, comparative capability and maintenance evidence |
| CB10–CB11 | Liquidity, waiting, accessible and international participation | Labour economics, practitioner preferences and cultural authority |
| CB12–CB13 | Purpose limitation, independent tools and anti-enclosure governance | Current jurisdiction-specific law, licensing, feasibility and practitioner-led evaluation |

Preliminary literature leads for further verification include McCann and colleagues on machine knitting compilation; Liu and colleagues on *Lost in the Middle*; RULER and NoLiMa; Gebru and colleagues on *Datasheets for Datasets*; Kleppmann and colleagues on local-first software; von Hippel on sticky information; and Ostrom on commons governance. The historical and feminist economics strands require their own source apparatus. These are leads, not a verified bibliography. No benchmark percentage, prevailing wage, legal entitlement or commercial acquisition claim is derived from them here.

The central propositions remain open to counterevidence: contextual expertise may be easier to acquire than anticipated; independent tools may fail to improve autonomy; collective administration may outweigh benefits; practitioners may prefer existing arrangements. The right to choose does not depend upon any particular economic hypothesis succeeding.

### Sister-Node Routing

| Node | Detailed responsibility |
|---|---|
| [🧠 Recognising Domain Engineering](./🧠_recognising_domain_engineering.md) | Competence, credentials and recognition. |
| [💰 Compensation For Technical Knowledge](./💰_compensation_for_technical_knowledge.md) | Costing, valuation and compensation. |
| [🧪 Fair Wages For Quality Workers](./🧪_fair_wages_for_quality_workers.md) | Testing, evaluation and corrective labour. |
| [📜 Commercial Knowledge Transfer](./📜_commercial_knowledge_transfer.md) | Commissioning, rights and secondary uses. |
| [🌍 International Craft Representation](./🌍_international_craft_representation.md) | Language, cultural authority and international participation. |
| [🕸️ Protections For Marginalised Practitioners](./🕸️_protections_for_marginalised_practitioners.md) | Accessibility and unequal negotiating conditions. |
| [⚖️ Regulation And Negotiating Conditions](./⚖️_regulation_and_negotiating_conditions.md) | Applicable law and proposed safeguards. |
| [🏛️ Cooperative Governance Models](./🏛️_cooperative_governance_models.md) | Shared infrastructure and accountable representation. |
| [🐦‍🔥 Terms Of Future Collaboration](./🐦‍🔥_terms_of_future_collaboration.md) | Practical terms for voluntary partnerships. |

Sibling filenames are confirmed by the author's folder inventory of 28 December; manuscript completion is not implied. Parent and foundational links retain their original destinations pending repository verification.

---

## 🌌 Constellations
💎 🧬 🧠 ⚖️ 🧶 — operational context, loop engineering, collective intellectual resources and negotiating sovereignty.

---

## ✨ Stardust
craft, collective bargaining, context sovereignty, operational context, loop engineering, context selection, contextual scarcity, physical validation, technical labour, productive autonomy

---

## 🏮 Footer

*Context as collective bargaining power* is a living node of the **Polaris Protocol**. It establishes the technical foundation of the Our Context, Our Choice cluster and routes the economic argument into the existing research programme.

> 📡 Cross-references:
>
> - [🧿 The importance of stashing context](../🧿_the_importance_of_stashing_context.md) — *foundational argument for retaining contextual agency; original destination pending verification*
> - [🗺️ Research roadmap](../🗺️_research_roadmap.md) — *research and verification programme*
>
> 🏮 Return To:
>
> - [⚖️ Our Context, Our Choice](./README.md) — *1up; folder inventory confirmed*
> - [🧶 Stashing Context](../README.md) — *2up*
> - [🌓 In The Moment](../../README.md) — *3up; repository destination*
> - [🌌 Polaris Protocol — Root](../../../README.md) — *root; repository destination*

*Survivor authorship is sovereign. Containment is never neutral.*

_Last updated: 2026-12-28_
