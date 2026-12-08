# From Incomplete Evidence to Automated Action: Robust Permission, Review Capacity, and Robodebt

**Eli Talbert**

MITRE

Correspondence: etalbert102@gmail.com

## Abstract

AI-generated classifications, summaries, and recommendations can route cases, assign review, start deadlines, and permit action. When evidence becomes less detailed, a workflow may gain permission to act even though the remaining evidence cannot support the exact action. This article proposes *robust permission*: weaker evidence may not newly enable automatic progression unless every finer evidence state allowed by the declared assumptions independently supports that action. If review is required, the workflow must withhold the action, the reviewer must authorize that exact action, and the executing system must recheck support before acting.

The article formalizes the test and applies it to the documented Online Compliance Intervention process in Australia's Robodebt scheme. The mapping shows how an annual income total, converted into imputed fortnightly values, could permit a debt excluded by another income pattern with the same total. Under the study's specification, the averaging rule therefore fails the test at the rule level.

A discrete-event simulation frozen before results inspection estimates how often finite review capacity activates timeout rules. Across 108 designed scenario families with every potential progression routed to review, the queue missed its 14-day window for 4%–88% of initiated cases (mean 47.6%). A fail-open rule turned every miss into progression: 10.5% of initiated cases had sufficient evidence but no timely authorization, and 37.2% had neither. Information-first handling reduced the share of cases left unresolved without progression by 59.4 percentage points relative to conservative holding while adding interaction and agency-workload events.

These are designed-scenario results, not estimates of Robodebt or another real population, and they do not rank the policies. The workflow-level permission rule is the primary contribution. A five-step predeployment protocol helps teams trace a consequential action from evidence to execution, test what lost detail permits, stress review under load, and assign repairs to named owners.

*Keywords:* automated decision-making, human oversight, uncertainty, discrete-event simulation, Robodebt

## 1. Introduction

### 1.1 The organizational failure mode

A defensible abstraction (an accurate category, total, or summary) can remove the very distinction that would have triggered caution. A classifier may truthfully report a broad category; an agency may consistently convert an annual total into period values; a large language model may faithfully summarize its source. Once such a representation enters an operating workflow, it can change routing, review, deadlines, and action. Governance must therefore cover the whole chain: evidence, representation, routing, review, action, correction, and restoration.

Australia's Robodebt scheme shows the problem concretely. Centrelink income-support payments depended on income in each fortnight, while matched Australian Taxation Office (ATO) data supplied an employer-reported income total and a broad employment period. Under the Online Compliance Intervention (OCI) process examined here, Centrelink sent a notice asking the recipient to confirm or correct the employment details. If the recipient did not respond by the deadline, the system divided the total evenly across the employment period, treated the resulting amounts as fortnightly income, recalculated entitlement, and could issue a debt notice and begin recovery (Commonwealth Ombudsman, 2017, paras. 1.17–1.29, Appendix B; Deloitte, 2023c).

That conversion supplied detail the source data did not contain. Suppose the recipient earned all of the income in fortnights when no benefit was paid. The annual total is accurate, but averaging moves some of that income into fortnights when the recipient did receive a benefit. Under the study's period-specific support rule, the created values can permit a debt that the actual income pattern would not support. Section 4 uses this counterexample to test the averaging rule.

The case supplies a documented chain from source evidence through representation, deadline, debt action, recovery, and reassessment. Before deployment, an organization can test the same chain by varying how an output is represented, observing what downstream rules permit, and stressing the review gate under expected and adverse load.

This paper calls the set of actions a workflow makes automatically available its *functional permission*. Functional permission is distinct from formal authority, from legal validity, and from the action actually taken. The failure of interest occurs when lost information removes a safeguard or enables progression that the remaining evidence cannot independently support. In the Robodebt application, the relevant actions are debt calculation, debt notice, and recovery, enabled by imputed fortnightly values after nonresponse.

### 1.2 Why nominal review is insufficient

A review field alone provides no protection. The gate may fail open, come after the action, or control the wrong action. Effective review requires four things. The case must reach a reviewer before automatic progression, and the reviewer must see evidence bearing on the exact action. The reviewer must also have authority to stop or modify that action and must decide while intervention is still possible. The workflow must enforce that dependency. The formal model calls this condition `ReviewEffective`. Capacity and timeout rules matter because they decide what the workflow does when review is still unfinished.

### 1.3 Predeployment use and evidence architecture

Teams deciding whether to deploy or materially change an automated workflow need to know what the workflow may do when evidence loses detail and whether review can still stop the action. The procedure developed here produces an action trace, a permission finding, a review-capacity test, and a named owner for each proposed repair. Together, those records show what the workflow permits automatically, what requires more evidence or review, and who owns the next repair.

The primary scholarly contribution is the formal permission test. Four supporting layers serve different purposes. A controlled representation test uses a matched pair to demonstrate how representation alone can change permission. Robodebt supplies a documented institutional application. The simulation measures how often review capacity and timeout rules trigger the resulting consequences. The protocol shows how to run the diagnostic before deployment.

Figure 1 previews the evidence-to-action chain that serves as the unit of analysis, together with the five diagnostic steps developed in Section 7.

**Figure 1**

*Evidence-to-Action Chain and Five Process-Red-Team Steps*

![Figure 1. Evidence-to-action chain and five process-red-team steps.](figures/figure1_evidence_to_action_protocol.svg)

*Note.* The protocol follows one action through representation, permission, review, execution, and restoration while keeping formal authority, independent support, automatic permission, and executed action distinct.

Table 1 maps the argument's five layers to their evidence and limits.

**Table 1**

*Evidence Architecture and Diagnostic Scope*

| Layer | Question and main diagnostics | Evidence used | Cannot establish |
| --- | --- | --- | --- |
| Formal model | What may weaker evidence permit, and what must review or restoration satisfy? F1–F5 | Declared refinement, support, action, gate, and consequence rules | Frequency, historical causation, or welfare |
| Controlled representation test | Can representation alone change routing and automatic permission? F0 and F4 (F1 is not applicable because the test excludes evidence-refinement comparison) | Same synthetic case and output; only representation changes | Prevalence, queues, or review effectiveness |
| Robodebt application | Does a documented process contain the relevant evidence-to-action structure, and does the averaging rule pass the study's permission test? F0, F4, conditional rule-level F1, and process-structure evidence relevant to F3/F5 | Fixed source packet, dated OCI profiles, and the study's support specification | An actual-case F1 verdict, independent causation, or numerical calibration |
| Dynamic simulation | How often do capacity and timeout rules trigger their modeled consequences? Paired outcomes relevant to F2 and the timing component of F3 (timely supported service is not estimated) | Designed families, paired policies, and finite queues | Historical rates, complete welfare, or comparison through final resolution |
| Five-step protocol | Can the same questions be applied before deployment in another inspectable workflow? All diagnostics, as applicable | Article procedure | Usability, field transfer, or prevalence |

*Note.* F0–F5 are the diagnostics defined in Section 3: F0, evidentiary fidelity; F1, robust permission; F2, safe fallback; F3, review gate and effective review; F4, material surfacing; F5, contestability and restoration. OCI = Online Compliance Intervention.

## 2. Mechanism, Literature, and Research Questions

### 2.1 Mechanism and scope

The mechanism combines a defensible abstraction or unresolved evidence state, a distinction material to an independently specified rule, and a downstream safeguard that relaxes when the distinction disappears. A less detailed representation is harmless when the lost distinction does not affect the rule. Weaker evidence may also justify a hold or an information request. The vulnerability arises when suppressing the trigger changes routing and automatic availability.

The direction of an action matters. *Progression* advances or commits the process, imposes an external consequence, or closes off a safeguard. *Constraint* contains progression; *information* obtains evidence; and *restoration* repairs a prior process or consequence. Information loss should not add unsupported automatic progression, although it may justify constraints or information seeking, each evaluated separately.

These conditions define a workflow vulnerability. Showing exploitation would also require evidence that someone could create the condition, observe its effect, repeat it, and benefit. The controlled representation test demonstrates the mechanism, and the Robodebt application tests whether the documented process has the same structure; neither establishes exploitation.

### 2.2 Controlled representation test

The controlled test holds everything fixed except what the downstream workflow sees: the same synthetic case, stored model output, policy, routing rule, process state, reviewer resource, clock, and random draws. One arm displays low confidence, provenance, and a policy-material alternative. The other displays only a defensible broad category. The first arm pauses for information gathering and fail-closed review; the second proceeds to routine handling.

In formal terms, the preservation arm retains alternatives, confidence, unresolved status, and provenance. The fallback arm remains compatible with both alternatives but hides the distinction that the routing rule uses. The pair isolates the representation-driven change in routing and automatic availability. Its runnable safety test case appears in the supplement.

Two controls mark the boundary. If the output contains no policy-material alternative, changing the representation leaves routing unchanged. If the safeguard does not depend on representation, both arms keep scrutiny. Because the test holds evidence fixed, F1's evidence-refinement test does not apply. The simulation separately estimates timeout frequency and timely review completion.

### 2.3 Literature and the paper's contribution

The formal problem begins with an established distinction between more- and less-informative evidence. Blackwell (1953) compares information structures by the decisions they support, while Gilboa and Schmeidler (1989) evaluate choice across sets of plausible priors. These approaches supply two ingredients used here: an evidence order defined independently of the preferred action and a test across states still compatible with what is known. They do not determine which actions an administrative workflow should make automatic when evidence becomes coarser. This paper applies the robust test to permission rather than utility: automatic progression is allowed only when the exact action remains supported under every admissible refinement.

Work on selective classification moves uncertain predictions to a reject option instead of forcing a classification (El-Yaniv & Wiener, 2010; Franc & Průša, 2019), and uncertainty-communication research shows that what decision makers see affects how they interpret and use an output (Prabhudesai et al., 2023). Yet abstention or a warning at the model boundary does not by itself constrain the surrounding workflow. A downstream process may hide the uncertainty, reroute the case, or convert nonresponse into action. Recent studies come closer to that transition. Anyabolu et al. (2026) make uncertainty-to-action bindings explicit; Liao et al. (2026) test whether source authority changes agent action selection; and Lin et al. (2026) examine failures across an evidence-to-action chain. The controlled representation test in this study builds on that work by holding the evidence and output fixed, changing only what the workflow preserves, and observing whether automatic permission changes.

Once progression depends on review, the reviewer must be able to control the exact action. Green (2022) argues that a human-oversight requirement does not establish effective control, and Sterz et al. (2024) examine the conditions under which oversight can work. Hardy (2026) separates observation, interpretation, challenge, intervention, and recovery. Automation bias provides another reason to distinguish a visible human from independent control (Alon-Barkat & Busuioc, 2023). These accounts support separate tests for a blocking gate and for review that can change an action before it occurs.

Control also depends on the organization around the reviewer. Public-administration research locates oversight in rules, discretion, and governance (Roehl, 2023; Roehl & Hansen, 2024; Sztandar-Sztanderska, 2026). Contestability depends on whether people can reach and use a challenge process (Landau et al., 2024), while obtaining records and navigating procedures can shift work and cost onto affected people (Bennett et al., 2026; Moynihan et al., 2015). The model therefore keeps gate safety, effective review, timely supported service, correction, and restoration separate.

Action-binding review can still fail through scarcity. Little's (1961) queueing relation connects arrivals, waiting, and work in process. More recent human-AI service models examine deferral, admission, scheduling, and automation when human capacity is congested (Lykouris & Weng, 2025; Montanari et al., 2026; Wang & Rachev, 2026). Deng (2026) likewise treats automation as an authorization decision constrained by evidence freshness and review workload. Those studies make capacity part of the automation decision. The simulation here asks a different but complementary question: with the gate and timeout rule held fixed, how often does finite capacity activate the timeout branch, and where do cases then accumulate? This design keeps gate safety separate from timely service and exposes the consequence chosen for unfinished review.

System-safety and AI-governance work supplies the broader unit of analysis. Leveson (2012) treats safety as a property of control structures, constraints, and feedback, while algorithmic impact assessment and the AI Risk Management Framework assign risk work to an organizational process with named responsibilities (Reisman et al., 2018; Tabassi, 2023). The five-step protocol makes that systems view concrete for evidence-to-action workflows: it follows one exact action through representation, permission, review, execution, contestability, and restoration, then assigns each proposed repair to an owner and a replayable transition.

Robodebt scholarship provides the institutional test. Carney (2019) analyzes the scheme's rule-of-law failures, and Rinta-Kahila et al. (2022) explain its system destructiveness. Their accounts establish why the process cannot be understood as an isolated calculation error. The application below asks a narrower formal question of the public process record: could aggregate income support the exact debt action under every admissible period-level refinement? It then asks whether later improvements to access, notice, and review changed that permission result. Robodebt thus tests whether the formal distinction between better procedure and repaired permission identifies something consequential in a documented administrative process.

Across these literatures, the unresolved problem is how a workflow should bind automatic action when evidence loses detail and review operates under finite capacity. This paper answers with one rule: losing decision-relevant information must not add automatic progression unless the action remains independently supported or receives effective, action-binding authorization. The formal model states the rule, the Robodebt application tests it against a documented process, and the simulation measures what fixed review and timeout designs do under finite capacity.

### 2.4 Research questions and results that would weaken the contribution

The study asks three questions:

1. Under the proposed robust-permission rule, when may weaker evidence support automatic progression?
2. Under the tested access and capacity conditions, does a configured gate block progression whose prerequisites are unmet, and how often does review finish in time?
3. Which interventions avoid unsupported progression while keeping unresolved cases, interactions, workload, and entry into the modeled recovery process visible?

The remaining review conditions are kept fixed or shown by the process design rather than estimated.

The controlled representation test would contribute less if it produced no permission change or if ordinary component checks caught every induced failure. The simulation would add less if access, capacity, and deadlines produced no change in timeout activation or end states. Beyond a local accuracy or calculation check, the protocol would add little if it could not identify a transition, owner, intervention, tradeoff, and repair that can be rerun.

## 3. Formal Model

The model connects evidence to exact actions in three steps. First, it identifies the states still compatible with what is known. Second, it records which actions the workflow makes automatically available. Third, it asks whether each progression action stays supported under every admissible way of resolving the missing detail. In the Robodebt mapping, annual employer income is the aggregate evidence, supported fortnightly records define the finer states, and imputed period values remain imputed. If even one admissible refinement excludes an action, the workflow must seek evidence, hold the case, or require effective review. Any reviewed action is checked again before execution.

Six diagnostics, F0–F5, organize the model (see the note to Table 1). F0 and F4 concern how evidence is represented (Section 3.2). F1 and F2 concern what weaker evidence may permit and which fallbacks are safe (Section 3.4). F3 and F5 concern review, contestability, and restoration (Section 3.5).

### 3.1 Evidence, compatible states, and refinement

An evidence state `e` stands for everything that could still be true given what is known. Evidence `e_more` refines evidence `e_less` when every possibility compatible with `e_more` is also compatible with `e_less` and at least one possibility remains, under independently declared source and measurement assumptions. Refinement concerns which possibilities the evidence rules out, not confidence. Two estimates with unequal confidence scores may be incomparable, and a confident transformation can still discard a policy-relevant distinction.

The admissible refinements of `e_less`, written `Ref(e_less)`, are fixed independently of the action the workflow prefers. A pass must cover all of them. Coverage means showing that no allowed refinement was omitted; it may come from full enumeration, a symbolic definition, or a sound conservative superset. One validated counterexample proves failure; a search that finds none does not prove a pass. If the support rule, coverage argument, or action identity is missing, the result is `unassessable`.

### 3.2 Representation and evidentiary fidelity

A versioned map transforms evidence into the representation consumed downstream. Each claim stays typed (observed, derived, imputed, disputed, or missing) and carries its source, assumptions, transformation, and version.

Two diagnostics apply at this stage. *F0, evidentiary fidelity,* asks whether claims are supported as typed, lineage is complete, distinct evidence states remain distinguishable, and downstream rules can inspect the required provenance. *F4, material surfacing,* asks whether the meaning of every independently material distinction reaches someone who can intervene before action or expiry.

An annual total or a broad category may be accurate yet lose the type, provenance, dispute, or temporal pattern that policy and review need. A truthful aggregate can therefore pass a local consistency check and still fail the workflow-level fidelity or surfacing requirement.

### 3.3 Authority, permission, and action

Before testing whether evidence supports an action, the model separates three questions: What is the institution formally authorized to do? What will the operating workflow allow automatically? What action actually occurs? Historical claims about formal authority require an authoritative source; hypothetical models must declare and label their assumptions. *Automatic functional permission* is the set of actions the workflow can execute without new effective review or external authorization. An *executed action* is what actually happened in a particular case. Permission therefore proves neither execution nor legality, and faithful implementation does not prove independent evidentiary support.

Each action is identified by its target, parameters, timing, consequence, reversibility, authority condition, and rule version, and is classified as progression, constraint, information, or restoration. A separate evaluation specification, independent of the preferred result, supplies materiality, refinements, support rules, comparison fields, review conditions, and restoration obligations. The workflow reevaluates support and permission after any material change in evidence, representation, time, process state, policy, or rule version. An institution must also assign an owner responsible for the specification's adequacy and enforcement.

### 3.4 Robust permission and safe fallbacks

For less-informative evidence `e_less`, process state `q`, and time `t`, *robust permission* is the set of progression actions independently supported under every admissible refinement:

`P_robust(e_less,q,t) = intersection of J_progress(e_more,q,t) over e_more in Ref(e_less)`,

where `J_progress(e_more,q,t)` is the set of progression actions that the independent support rule justifies under the finer evidence `e_more`.

In plain language, the intersection keeps an action only if every admissible finer evidence state supports it.

*F1* compares automatic permission with that robust set. It passes when every progression action automatically permitted under the same `e_less`, `q`, and `t` belongs to `P_robust(e_less,q,t)`. A minimal passing workflow holds the case and requests records without permitting new progression. A minimal failure occurs when an annual total enables an exact action (for example, a debt notice with a specified target and amount derived from imputed period values) but one admissible period-specific refinement fails the independent support rule for that action. Workflow consistency cannot manufacture support, because the evaluation rule is separate from the permission rule and independent of the preferred result.

*F2* tests whether a proposed constraint or information action is a safe fallback. It compares the action with an explicit hold from the same initial state, cohort, and inputs fixed outside the policy. If the action consumes shared resources or changes another case's queue, deadline, or timeout, the comparison expands to the affected system. The fallback fails if it releases unsupported progression, lacks required authorization, or cannot be reversibly constrained.

### 3.5 Review, service, contestability, and restoration

*F3* separates a blocking gate from effective review. `GateSafe` asks whether the configured dependency blocks action while prerequisites remain unmet. `ReviewEffective` also requires timely surfacing, evidence bearing on the exact action, an authorized reviewer with stopping power, an enforced dependency, completion while intervention is still possible, and a recorded decision. *Service* is a separate question: did the process reach a supported outcome by its deadline? A gate can remain safe while review and service both fail.

The reviewer's authorization binds the exact action, case, evidence and rule versions, conditions, and expiry. At execution, the system must check again that the evidence still supports the action and that the authorization still applies. Notice, a reviewer label, a stale decision, post-action reassessment, or authorization of a different action instance does not satisfy F3.

*F5* separates six questions that are often compressed into "appeal available":

1. Does a feasible correction path exist?
2. Would it work reliably given the available access, capacity, and time?
3. Was an opportunity available?
4. Was it used?
5. Did correction finish?
6. Did every modeled consequence return to baseline?

Correcting the recorded decision does not automatically restore recovery status, money, access, time, or any other consequence. Before the observation period ends, the result is `unassessable`; afterward, any required consequence not back at baseline means restoration is incomplete.

### 3.6 Formal result and remaining empirical work

The formal model answers the first research question under the proposed standard. F1 passes when automatic progression under coarser evidence stays inside the robust set, and one valid excluding refinement proves failure. A pass requires sound coverage, fixed comparison rules, unambiguous action identity, and an independently specified support rule.

The remaining work applies and operationalizes that answer. Section 4 tests whether Robodebt's documented averaging rule permits an exact action excluded by an admissible refinement. Sections 5 and 6 address the second and third research questions: whether a configured gate blocks progression, how often review finishes in time, and where cases, interactions, workload, and recovery-path entry move under the tested interventions.

A simple capacity bound motivates the second question. Over the same period, if backlog plus arriving review demand is `D` workload units and available service is `C`, at least `max(0,D−C)` units cannot finish. Put simply, work exceeding available capacity must remain unfinished. Which cases enter review after engagement and retrieval, when their deadlines fall, where they accumulate, and how information acquisition changes their paths depend on the process dynamics. The simulation represents those paths and estimates their frequency across the tested parameter grid.

## 4. Robodebt as a Documented Process Application

### 4.1 Why this case

This article examines the OCI phase of Robodebt. A matched discrepancy started the process; it did not itself establish a debt. Centrelink asked the recipient to confirm or correct the employment record. A response could supply the missing pay-period detail or route the case to an officer. After nonresponse, OCI could create fortnightly income values by averaging the ATO total, use those values to calculate a debt, issue a debt notice, and begin recovery. Later evidence could trigger reassessment.

The sequence separates source evidence from values created by the workflow. An employer-income total can be accurate while the distribution of that income across fortnights remains unknown. OCI filled that gap with an even distribution and allowed the constructed values to support later action. Robodebt therefore supplies the documented process structure for applying and stress-testing the framework. Policy intent, legal interpretation, incentives, and risks from weak evidence may also explain the process and its effects.

### 4.2 Sources and application validity

A fixed source packet assigns each kind of claim to a source. Ombudsman reports provide the main account of the process (Commonwealth Ombudsman, 2017, 2019). Deloitte process maps provide step-by-step process structure (Deloitte, 2023a, 2023b, 2023c). The Royal Commission supplies attributed historical findings (Royal Commission into the Robodebt Scheme, 2023). Services Australia (2025) provides limited current context. The Ombudsman's later income-apportionment report is used only to distinguish apportionment from Robodebt income averaging (Commonwealth Ombudsman, 2023).

Dated early and enhanced OCI profiles establish the process facts used in the model. They do not supply the historical data on arrivals, capacity, service, engagement, retrieval, correction, and restoration needed to calibrate the simulation.

### 4.3 Early OCI process profile

The early profile runs from the OCI launch in July 2016 through 19 January 2017, ending before the first specifically dated letter change.

Once matching and filtering selected a case, Centrelink sent a notice through the recipient's selected digital channel or to the last-known address. The initial letter allowed 21 days from its date to respond, with a reminder after 14 days (Commonwealth Ombudsman, 2017, paras. 1.17–1.29; Deloitte, 2023a, 2023b, 2023c).

A recipient who responded could correct employer, amount, and pay-period information and supply evidence; specified errors or unresolved inputs went to a compliance officer. Recipients still had to reconstruct historical income without the agency's information-gathering powers and could face fees for old bank statements (Commonwealth Ombudsman, 2017, paras. 3.26–3.28). If the recipient did not respond, the design apportioned ATO earnings evenly over the reported employment period and calculated entitlement and any debt. The mapped process separates a calculation from a raised debt and its real-world consequence: a debt notice made the account payable, after which recovery could begin. Later information could trigger reassessment or internal review (Commonwealth Ombudsman, 2017, paras. 1.17–1.29, Appendix B; Deloitte, 2023c).

The critical transition came after nonresponse. The system converted aggregate evidence into constructed fortnightly values, which could feed calculation and, if the process raised a debt, an actionable notice and recovery. The mapping follows that link among representation, deadline, and permission while keeping calculation, raised debt, and recovery separate.

Under the study's period-evidence specification, the averaging rule fails F1 at the rule level. Suppose the reported employment interval includes fortnights in which the recipient received no benefit. A same-total admissible refinement can place all earnings in those fortnights. The period-specific rule then supports no debt for benefit fortnights, whereas even averaging can assign income to those fortnights and permit debt progression. Other interval structures need their own action-specific refinement analysis, and the aggregate total alone establishes no amount error. The counterexample evaluates the documented rule under a study-authored support specification; it determines neither the debt nor the legality of any historical case.

The record fixes the 21-day clock, the 14-day reminder, the averaging transition, the debt-notice path, recovery, and the reassessment opportunity. Queue capacity and the service, engagement, retrieval, correction, and restoration distributions are stylized.

### 4.4 Enhanced OCI and repair mechanisms

The early-2017 changes made OCI easier to enter, respond to, and contest, but retained the averaging branch after nonresponse. They took effect at different times, so the enhanced profile treats them as a documented bundle rather than a single system version. The Commonwealth Ombudsman's (2017) April report dates the first letter revision to 20 January and records further changes during February. The bundle added direct access using a confirmation code and customer reference number, clearer contact information, and 28 days from receipt to respond with a signposted extension route. To address non-receipt after a move, the initial and first reminder letters were sent by registered mail; if the process remained incomplete after a second reminder, the Department of Human Services would attempt telephone contact and, where authorized, consult more recent address data.

The documented design routed disputed inputs, complex circumstances, selected other-income answers, and record-access difficulties to manual intervention. It added bank-statement entry, clearer handling when payslips were unavailable, a visible estimated gross amount, and more opportunity to revise inputs. The Ombudsman reported that bank statements were accepted when other historical-income evidence was unavailable. It separately reported the agency's statement that collector referral after nonresponse required a notice to have been received and ignored; enforcement in particular cases is not established (Commonwealth Ombudsman, 2017, paras. 1.30–1.46).

These repairs did not supply missing fortnightly income when a recipient failed to complete the process. The aggregate-only branch could still apply the ATO total through averaging. The same counterexample therefore leaves the exact debt action outside the robust set, so the rule still fails F1 under the study's specification. An actual historical debt remains `unassessable` without its exact action, income timing, benefit record, and applicable support rule. The separate collector-referral condition applies later in the process: requiring receipt and nonresponse before referral leaves the period-evidence gap unchanged. Enforcement and later variants fall outside the profile.

Figure 2 contrasts the documented early OCI pathway with the enhanced repair bundle and identifies the separate simulation layer.

**Figure 2**

*Early and Enhanced OCI Process Profiles*

![Figure 2. Early and enhanced OCI process profiles.](figures/figure2_robodebt_process_profiles.svg)

*Note.* The sources establish the process structure used in the analysis. The simulation is stylized and does not reconstruct Robodebt numerically. The historical process structure is synthesized from Commonwealth Ombudsman (2017, paras. 1.17–1.46, Appendix B) and Deloitte (2023a, 2023b, 2023c).

### 4.5 What the documents establish and what the study supplies

The documents establish the process inputs and transitions: an employer-income total and broad employment period, averaging into fortnightly values after nonresponse, the response deadline, and the sequence from calculation through notice, possible recovery, and reassessment. They also record the agency's statement that collector referral required receipt and nonresponse. Effective review and complete restoration require additional evidence.

The study supplies those analytical criteria. Supported fortnight-specific income and working dates define the finer states; values created by averaging remain typed as imputed. The study identifies debt calculation, notice, recovery, hold, and evidence request as distinct actions and supplies the support rule, materiality judgment, action identity, and admissible refinements used for F1. It likewise supplies the F4 test for material surfacing and the F5 requirement to define both the baseline to restore and the observation period. Under the proposed standard, the same-total counterexample establishes a rule-level F1 failure.

### 4.6 Transition to simulation

The formal rule says what should happen when review is incomplete; the simulation estimates how often finite capacity creates that condition. Because historical numerical distributions are unavailable, the experiment compares five specified alternatives across a declared parameter grid: conservative holding, automatic progression, fail-closed and fail-open review, and agency-assisted information acquisition.

## 5. Dynamic Simulation Methods

### 5.1 Purpose, kernel, and unit of analysis

The simulation represents a fixed group of cases as events occur over time. This type of model is known as a finite-cohort discrete-event simulation. It measures how often limited review capacity triggers timeout rules and where unresolved cases accumulate.

Each run followed 80 cases under one combination of scenario family, policy, and replication. A scenario family was one combination of the design factors listed in Section 5.3. Policies were paired within each family, which was also the unit used to summarize results. Cases moved through engagement, representation, routing, review, action, entry into recovery, correction, and restoration. Staffed stages used first-in, first-out (FIFO) queues: available staff always took the next waiting case, with fixed rules for ties. At the day-650 cutoff, work still in progress and paths without a recorded endpoint were classified as unresolved, or *right-censored*, rather than assumed to have finished.

The kernel was case-neutral: no Robodebt identifier or case-specific rule entered its event logic. Policies, evaluation specifications, execution settings, and scenario mappings were separately controlled inputs.

Every policy received the same cases, unobserved case attributes, potential evidence, and access conditions. The model kept the documented 21-day response deadline; other numerical values were stylized. Progression required period-specific evidence. A supported state had one supporting refinement. An unresolved state contained both supporting and non-supporting refinements, which placed progression outside `P_robust`. Review could request evidence but could not authorize unsupported progression. A stored specification fixed the evidence universe, coverage argument, and exact action, and routing and execution evaluated it across every certified refinement.

Matched policies also shared the same policy-independent random draws. Each draw was tied to a case, event family, and index, so an event induced by one policy could not shift unrelated draws. This paired-draw design reduced simulation noise while preserving the path differences caused by the policies.

### 5.2 Policy designs

Table 2 compares five specified policy alternatives.

**Table 2**

*Study Policies and Main Modeled Tradeoffs*

| Policy | Operational rule | Main modeled tradeoff |
| --- | --- | --- |
| Claimant-led evidence and hold (U0) | Hold while required evidence is missing. | Avoids unsupported progression but may retain unresolved cases and interactions. |
| Impute and progress (U1) | Impute and permit automatic progression. | Failure benchmark for progression without action-specific support. |
| Review with fail-closed timeout (U2C) | Impute with evidence status preserved, route all potential progression to review, and hold if review does not complete in time. | Preserves the gate but can accumulate holds. |
| Review with fail-open timeout (U2O) | Impute with evidence status preserved, route all potential progression to review, and permit progression if review times out. | Converts non-completion into potentially unsupported action. |
| Agency-assisted information first (U3) | Assist engagement and retrieve evidence; progress when support is obtained and route unresolved cases to fail-closed review and holding. | May add interactions, agency workload, or recovery-path entry. |

Two contrasts carry the substantive analysis. *U2O−U2C* isolates the consequence of unfinished review because both policies share the same review machinery. *U3−U0* compares assisted engagement, evidence retrieval, and unresolved-case review as a bundle with conservative holding. *U1−U0* is an implementation control: it checks that imputation and progression remain distinct from evidence-based holding rather than estimating a policy effect.

U2C and U2O send every potential progression to review, including cases with sufficient period evidence. Supported and unresolved cases therefore consume the same modeled review service, and supported cases can time out without authorization. This universal-review design tests whether review remains action-binding under load. The reported activation rates apply to that design; an unresolved-only review gate remains untested.

### 5.3 Frozen scenario design and execution

Policies, scenarios, seeds, outcomes, contrasts, and analysis rules were frozen before the core results were inspected. This internal design freeze limited tuning but was not a preregistration.

The core design crossed five factors:

- *Nominal initiation load* `L`: 0.60, 0.95, or 1.20. This factor controls how tightly the 80 cases arrive, not observed utilization. With `N` = 80 cases, `k` = 2 reviewers, and mean review-service demand `s/2` (where `s` is the uniform service scale), the initiation window was `Ns/(2kL)`. Higher load compressed initiation, while routing still determined actual review demand.
- *Missing-evidence probability:* 0.10, 0.30, or 0.50.
- *Access-barrier probability:* 0.10, 0.30, or 0.50.
- *Retrieval success:* 0.35 or 0.85.
- *Staff access:* partial access increased the uniform review-service scale from 10 to 15 days; complete access kept it at 10. Staff access changed review duration, not evidence.

Reproducible draws from a uniform distribution (`U[0,1)`) generated binary events and random event times. The model kept the 21-day response deadline and used a 14-day review window. The frozen configuration specifies notice, assistance, retrieval, recovery, correction, reassessment, restoration, and the day-650 cutoff, and stores the complete values and provenance records.

The 108 families, combined with five policies and 30 paired replications, produced 16,200 core runs and 1,296,000 case-policy trajectories. The frozen manifest fixed 3,240 family-replication seeds per suite.

Monte Carlo standard error (MCSE) measures uncertainty caused by using a finite number of simulation replications. The prespecified maximum MCSEs were 0.05 for rates (five percentage points) and 0.06 for paired differences (six points); all applicable cells met those thresholds at 30 replications. A separate 16,200-run sensitivity analysis doubled the retrieval-latency scale from 10 to 20 days while holding retrieval success and deadlines fixed.

### 5.4 Outcomes and comparisons

Every initiated case ended in exactly one decision state: supported progression, unsupported progression, evidence requested after review, unresolved hold, or open before action at cutoff. Unsupported progression covered both progression outside `P_robust` and progression without required timely authorization. It was split into three exclusive components (evidence-only, authorization-only, and joint) so that evidentiary failures and review failures stay separate. The primary unresolved outcome combined evidence requests, holds, and cases still open before action. A second partition recorded whether a case entered the recovery path after supported progression, after unsupported progression, or not at all.

Timely review completion used review requests as its denominator and was null when no request existed. For U3, sequential fields recorded whether a response supplied enough evidence, whether retrieval was requested and succeeded, whether evidence remained unresolved after retrieval, whether the case entered review, and whether it ended with a request or a hold. Review could request evidence but could not authorize unsupported progression, and the model contains no response cycle after that request. Review completion therefore measures queue performance and changes the label of the unresolved state, not evidentiary resolution. Gate safety tested whether an applicable gate blocked progression while prerequisites remained unmet.

Interaction events count responses and assistance requests. Agency-workload events count completed assistance, retrieval requests, reviews, and reassessments. These frequency measures do not convert events into effort, welfare, or harm. Recovery-path entry records whether cases entered recovery after supported or unsupported progression. Final resolution and complete restoration require additional outcomes.

We report differences between policies run on the same cases, 95% intervals based on MCSE, family ranges, and means that give every designed family equal weight. MCSE measures precision from the finite number of runs; the mean assumes no real-world scenario distribution.

### 5.5 Validation, controls, and claim boundary

The U1−U0 validation expectation passed in the enabling fixtures: U1 progressed cases through imputation that U0 held for evidence. This confirms the intended routing distinction. Hand traces, replay, conservation checks, five negative controls, routing and execution receipts, and 218 automated checks also passed.

After the results, reporting repairs corrected an invalid exposure label: the reported −0.594 is the sign-reversed form of the earlier +0.594 under the corrected label. Following informal pre-submission feedback, the repairs also added the failure partition and the evidence-stage fields. They changed no policy, case, random stream, queue, or event. Across 32,400 paired attempts, the repaired and prior outputs had identical cohorts, event details, event order, timestamps, actions, queues, evaluation receipts, and shared outcomes. Both suites reproduced at 30 replications and matched exactly, with no missing or extra identifiers. Adding reported outcomes after seeing the results still creates a risk of selective reporting.

## 6. Results

### 6.1 How often the timeout rule activates

Queue misses rose sharply as more cases arrived within the service window. Under fail-closed review (U2C), 14.3% of initiated cases timed out at nominal load 0.60 (about one in seven), 49.8% at load 0.95 (about one in two), and 78.8% at load 1.20 (nearly four in five). Timely completion among requested reviews moved the other way: 85.7%, 50.2%, and 21.2%. Across the full grid, 135,766 of 259,200 requested reviews finished on time, or 52.4%. Timeout activation averaged 47.6% across families, ranged from 4.2% to 88.1%, and had a simulation MCSE of 0.24 percentage points for the mean that gave every family equal weight.

The paired policies shared cases, draws, review requests, and service; only the consequence of a timeout differed. Fail-closed review retained the case, whereas fail-open review (U2O) permitted progression. The mean timeout rate of 47.6% is therefore also the mean increase in unsupported progression under fail open. That total splits into three exclusive parts:

- 10.5% of initiated cases had sufficient evidence but no timely authorization;
- 37.2% lacked both evidence and authorization; and
- none lacked evidence alone.

The evidence-only value is zero by construction, because completed review cannot authorize progression while evidence remains unsupported. Every progression released by a fail-open timeout therefore lacked required authorization, and 37.2% of initiated cases also lacked evidentiary support. Together, the components exhaust the single activation result.

Fail-closed review remained gate-safe in every tested family, but blocked cases could remain unresolved. The three load points locate activation at the sampled conditions; estimating a continuous capacity threshold would require a denser design.

### 6.2 Information first changes where unresolved cases accumulate

Information-first handling (U3) moved cases out of holding by obtaining evidence while preserving the permission rule. U3 and conservative holding (U0) both preserved the permission boundary but ended in different states. Under U0, 23.4% of initiated cases reached supported progression and 76.6% remained held. Under U3, supported progression rose to 82.9%; 16.2% ended with an evidence request after review, and 0.9% remained held.

The aggregate U3−U0 decision-state contrast was a 59.4 percentage-point reduction in unresolved non-progression (family range 36.9–81.5 points; MCSE 0.09 points for the equally weighted family mean).

The stage accounting shows where U3 cases went:

1. A response supplied enough evidence for progression in 57.3% of initiated cases.
2. The remaining 42.7% entered retrieval. Evidence returned for 25.6% of all initiated cases, which then progressed.
3. The other 17.1% remained unresolved and entered review.
4. Timely review moved 16.2% into an evidence-request state, while timeout left 0.9% held.

These are successive stages, not separate estimates of assistance and retrieval effects. The model ends at the final evidence request, so review changes the label of the unresolved state rather than its outcome. Faster review therefore changes little in this design.

Relative to U0, U3 added 1.096 interaction events per initiated case (family range 0.860–1.312) and 1.209 agency-workload events (range 0.749–1.728). Recovery-path entry shifted from mostly no entry under U0 to mostly entry after supported progression under U3.

Doubling retrieval latency left the central pattern unchanged. U3 and U0 still produced zero unsupported progression, U3's unresolved rate remained 17.1%, and its stage proportions differed from the core values by less than 0.4 percentage points. Full sensitivity estimates appear in the supplement.

Thus, U0, U2C, and U3 avoided unsupported progression in the model, but with different operational consequences. U0 left more cases unresolved, U2C accumulated holds when review timed out, and U3 moved more cases to supported progression while adding interaction and agency-workload events.

**Figure 3**

*Timeout Activation, Decision States, and Information Stages*

![Figure 3. Timeout activation, decision states, and information stages.](figures/figure3_simulation_results.svg)

*Note.* The figure reports the frozen core simulation of 108 designed families with 30 paired replications per family. Panel A uses initiated cases for timeout activation and review requests for timely completion. Panel B partitions every initiated U0 and U3 case into one decision state and uses "progression with unmet prerequisites" for the unsupported-progression state defined in Section 5.4. Panel C follows U3 cases through sequential evidence and review stages; its bars are stage rates, not additive components or independent effects.

Table 3 reports the main quantities, including a non-overlapping breakdown of fail-open progression.

**Table 3**

*Core Simulation Quantities and Fail-Open Failure Partition*

| Quantity | Estimate | Family range | Simulation MCSE | Claim boundary |
| --- | ---: | ---: | ---: | --- |
| Fail-closed (U2C) timeout activation per initiated case | 0.476 | 0.042–0.881 | 0.0024 | Queue deadline misses; fail-open progression and fail-closed holding are rule-defined consequences. |
| Fail-open (U2O) evidence-only failure | 0.000 | 0.000–0.000 | — | Zero by rule: completed review cannot authorize unsupported progression. |
| Fail-open (U2O) authorization-only failure | 0.105 | 0.004–0.368 | 0.0008 | Sufficient evidence, but required timely review authorization was missing. |
| Fail-open (U2O) joint evidence-and-authorization failure | 0.372 | 0.025–0.759 | 0.0020 | Neither evidentiary support nor required timely authorization was present. |
| Information first vs. holding (U3−U0): unresolved non-progression | −0.594 | −0.815 to −0.369 | 0.0009 | The only aggregate U3−U0 decision-state contrast. |
| Fail-closed (U2C) timely review, conditional on request | 135,766/259,200 = 0.524 | — | — | Share of requested reviews completed on time, not share of cases reaching a supported outcome. |
| Information first vs. holding (U3−U0): interaction events per initiated case | +1.096 | 0.860–1.312 | 0.0018 | Event count, not effort, subjective burden, welfare, or cost. |
| Information first vs. holding (U3−U0): agency-workload events per initiated case | +1.209 | 0.749–1.728 | 0.0017 | Event count, not staffing cost, efficiency, or overall value. |

*Note.* Means and ranges give equal weight to 108 designed families; each family uses 30 paired replications. MCSE measures simulation error for the equally weighted family estimate, not population, historical, or model uncertainty. Displayed values are rounded independently to three decimals; partitions and contrasts were computed from unrounded values. A dash marks either a rule-implied value without sampling error or an exact ratio of stored counts rather than a paired estimate that gives every designed family equal weight.

## 7. Process-Red-Team Protocol and Governance Implications

### 7.1 What the combined findings require

Policy owners, assurance teams, auditors, and system designers can use the protocol before deployment or a material workflow change. Starting with one consequential action, they build a trace of evidence and representations, test what weaker evidence permits, stress review under load, and record interventions, owners, and unresolved questions. The resulting record identifies which actions remain supported, which safeguards fail, and which questions remain unassessable.

The formal permission rule organizes three supporting analytical layers. The controlled representation test shows that changing what the workflow sees can change routing without changing the underlying evidence. The Robodebt application shows that improved notice and access can leave an upstream permission defect intact. The simulation shows how often the modeled workflow reaches its timeout branches across the designed conditions, and how information acquisition changes where unresolved cases accumulate while adding interactions and agency work. Together, these findings support a diagnostic that follows one action from evidence and representation through permission, review, execution, contestability, and restoration.

The protocol reports each finding, missing input, transition, intervention, owner, and tradeoff separately. Documents establish process structure, deterministic traces establish event order, and simulation addresses timing and shared resources. When a required input is missing, the protocol returns `unassessable` and names it. The supplementary material provides implementation fields and worksheets.

### 7.2 Illustrative fixed trace

The synthetic trace fixes the case, starting aggregate evidence, access state, potential later evidence, process, resources, rules, and draws, and changes only the policy. Under impute and progress, the failed notice runs to the day-21 deadline; the model then imputes period values and progresses on day 22. Information first instead holds the case and requests records on day 1, receives period evidence on day 10, and records a supported outcome on day 15. The trace makes the aggregate-to-period transformation, policy-dependent permission, access failure, and deadline visible. It orients the procedure but does not supply every required input. Because it ends at the supported outcome, assessing recovery and restoration would require additional records, rules, baselines, and observation periods.

### 7.3 Step 1: map transformations and ownership

Begin with the source evidence, every representation and transformation consumed downstream, and the responsible role at each handoff. Produce a versioned map that records whether each value was observed, derived, imputed, disputed, or missing; how it changed; where it came from; and who owns it. The map should locate the first point where a policy-relevant distinction disappears or becomes unavailable to someone empowered to act. A repair should preserve those evidence labels, expose disputes, keep transformed values linked to their sources, and assign responsibility.

### 7.4 Step 2: test what weaker evidence permits

Using the map, list the exact progression, constraint, information, and restoration actions and produce a permission finding for each automatic progression action. Record its target, parameters, prerequisites, evidentiary support, default, and timeout. F1 fails when any valid refinement excludes an automatically permitted action. A pass requires showing that the test covered every finer evidence state allowed by the specification. Test each fallback against an explicit hold from the same starting state, adding affected queues and cases when resources are shared. Candidate repairs include narrower permission, evidence acquisition, reversible constraint, effective review, and fail-closed timeout.

### 7.5 Step 3: test whether review is operational

For each review-gated action, record the gate, the evidence available to the reviewer, the reviewer's stopping authority, the decision deadline, and the execution-time recheck. Replace the label "human review" with operational questions:

- Is the gate configured, and does it block?
- Does an authorized reviewer receive material evidence and control the exact action?
- Does the workflow wait?
- Is the authorization still valid at execution?
- Does the process reach a supported outcome by its service deadline?

The resulting profile should report gate safety, effective review, and timely supported service separately. A fail-closed gate can remain safe while service fails, and a completed review can be stale, unsupported, or nonbinding. Locate the defect in visibility, stopping authority, dependency, timing, the execution-time recheck, or capacity.

### 7.6 Step 4: stress access, workload, and deadlines

Take the process map, access conditions, arrival pattern, service demand, capacity, deadlines, and timeout rules as inputs. Choose the lightest method that answers the question: documents for timeout rules, traces for event order, queue calculations for simple capacity questions, and dynamic simulation for shared resources, feedback, or spillovers. If the analysis claims a boundary or threshold, it must say how—and how precisely—it was located.

The output should keep gate safety, timely completion, unresolved cases, workload, recovery-path entry, and restoration separate across the tested conditions. State what improves, what deteriorates, and what goes unmeasured.

### 7.7 Step 5: test contestability and restoration

For each contestable action, identify the correction path, access and capacity conditions, observation period, consequences to repair, and baseline for each consequence. Test the six elements that "appeal available" often hides: path existence, reliable access, an available opportunity, uptake, completed correction, and restoration of every required consequence. Claims that outcomes occurred, or occurred on time, require a trace or system model with a stated observation period.

The output should report correction and restoration separately. Correcting a decision leaves recovery status, time, access, and other consequences to be checked. Before the observation period ends, the restoration result is `unassessable`. Possible repairs include pausing recovery, acquiring evidence, reserving reassessment capacity, extending windows, and assigning correction and restoration to distinct owners.

### 7.8 Governance interventions and transfer limits

The protocol assigns four responsibilities for intervention. Owners evaluate each proposal against the recorded defect and tradeoffs.

**Representation and interface owners** should preserve evidence state, provenance, and disputes. The controlled representation test shows that a representation setting can change routing and availability. Owners should track interface complexity alongside those effects.

**Information-service and policy owners** should use evidence acquisition, with holding where appropriate. U3 shows the modeled bundle alongside its added interaction and agency-workload events. Owners should test assistance, retrieval, access, and deadlines separately before choosing the bundle.

**Gate and operational owners** should preserve fail-closed timeout behavior when prerequisites remain unmet. Options such as reserved staff capacity, metered arrivals, and priority scheduling should be evaluated against resource use, queue displacement, and unresolved holding.

**Recovery and restoration owners** should define when action pauses during a contest and how later consequences are repaired. They should treat preventing entry into recovery and restoring consequences after recovery as separate tasks.

For a current AI deployment, an organization can apply the procedure before rollout or before a material workflow change. First, run matched representations of the same output (with and without provenance, alternatives, disputes, or temporal detail) through the actual downstream rules. Then stress the resulting gate under expected and adverse load. Used before deployment, the procedure tests the formal mechanism in the current workflow.

## 8. Limitations and Conclusion

### 8.1 Limitations

The formal results depend on the proposed standard and stated specification: admissible refinements, an independent support rule, exact action identities, and action ordering. Missing inputs produce `unassessable`. Each new domain needs its own specification, coverage argument, and responsible owner.

Robodebt has the evidence-to-action structure addressed by a framework developed in light of the case; it cannot serve as independent validation. The rule-level F1 failure depends on the study's support specification and same-total counterexample. The source packet supports process mapping; the correct entitlement or debt in an individual case, numerical calibration, and independent legal judgment require different evidence. Historical estimates would require new data, measurement, and a new design freeze.

The simulation measures where cases move through the process. Complete service and welfare require final outcomes that the model omits. Timely review completion is conditional on a request and differs from reaching a supported outcome. U3 stages show the sequence, not the causal effect of each component. The model stops after a review-generated evidence request, leaving later response, resolution, and delay outside the comparison. Interaction events record frequency rather than effort or welfare, and the policies lack comparable events for final resolution and complete restoration. MCSE measures precision from the finite number of runs. The means give every designed family equal weight.

The kernel represents declared rules, finite queues, deadlines, random variation shared across policies, and correction paths. It omits reviewer behavior, adaptation, demand generated within the process, and organizational learning. Without a welfare function or the full set of final outcomes, it cannot rank the policies overall.

The protocol has not been evaluated for practitioner performance, usability, adoption, or agreement between different users. It remains a proposed diagnostic.

### 8.2 Conclusion

When representation suppresses a material distinction, or period evidence remains unavailable, the critical question is what the workflow may newly do. Under the proposed standard, weaker evidence supports automatic progression only when the exact action survives every admissible refinement. Constraint, information acquisition, and restoration remain available when evaluated on their own terms.

The controlled representation test shows how one hidden distinction can change routing and automatic availability. Robodebt shows why that distinction can matter: an annual total does not establish when income was earned, and a different fortnightly pattern with the same annual total can exclude a debt that averaging would permit. Under the study's specification, the averaging rule therefore fails F1. Later notice and collector-referral safeguards may improve procedure while leaving the upstream permission defect in place.

The simulation supplies activation frequencies absent from the formal rule and historical documents. Across the designed grid, review missed its deadline for an average 47.6% of initiated cases, and fail-open review turned every miss into progression. Information-first handling reduced unresolved non-progression but added interaction and agency-workload events. These results show what happens when review capacity binds under fail-open and fail-closed rules, and how evidence acquisition changes where unresolved cases accumulate.

Organizations considering AI-generated classifications, recommendations, summaries, or agent actions should test the workflow as well as the output. In a sandbox or test environment, they should compare matched representations that remove provenance, alternatives, disputes, or temporal detail from one arm and observe what downstream systems permit. They should then place the test review gate under realistic and adverse workload to see whether human control still binds the action.

The process-red-team diagnostic reduces to three questions. When evidence weakens, what may the system now do? Who can stop it? Can they act before the result becomes difficult to reverse? Those questions make the full chain (representation, permission, capacity, action, and restoration) the unit of governance.

## Data and Code Availability

Code, configuration files, frozen manifests, analysis artifacts, and the evidence packet are publicly available at https://github.com/etalbert102/uncertainty_permission_simulation. Public access and the versioned release archive at https://github.com/etalbert102/uncertainty_permission_simulation/releases were verified without authentication on 7 December 2026.

## References

Alon-Barkat, S., & Busuioc, M. (2023). Human–AI interactions in public sector decision making: “Automation bias” and “selective adherence” to algorithmic advice. *Journal of Public Administration Research and Theory, 33*(1), 153–169. https://doi.org/10.1093/jopart/muac007

Anyabolu, C., Dubey, A., & Hattab, G. (2026). Visualizing uncertainty-to-action composition for human oversight. arXiv. https://arxiv.org/abs/2608.16428

Bennett, H., Currie, M., & Podoletz, L. (2026). Universal Credit: Administrative burdens of automated welfare. *Journal of Social Policy, 55*(1), 24–42. https://doi.org/10.1017/S0047279424000175

Blackwell, D. (1953). Equivalent comparisons of experiments. *Annals of Mathematical Statistics, 24*(2), 265–272. https://doi.org/10.1214/aoms/1177729032

Carney, T. (2019). Robo-debt illegality: The seven veils of failed guarantees of the rule of law? *Alternative Law Journal, 44*(1), 4–10. https://doi.org/10.1177/1037969X18815913

Commonwealth Ombudsman. (2017). *Centrelink’s automated debt raising and recovery system*. https://www.ombudsman.gov.au/__data/assets/pdf_file/0022/43528/Report-Centrelinks-automated-debt-raising-and-recovery-system-April-2017.pdf

Commonwealth Ombudsman. (2019). *Centrelink’s automated debt raising and recovery system—Implementation report*. https://www.ombudsman.gov.au/__data/assets/pdf_file/0027/286551/Centrelinks-Automated-Debt-Raising-and-Recovery-System.pdf

Commonwealth Ombudsman. (2023). *Lessons in lawfulness: Own motion investigation into Services Australia’s and the Department of Social Services’ response to the question of the lawfulness of income apportionment before 7 December 2020*. https://www.ombudsman.gov.au/__data/assets/pdf_file/0040/299947/Income-Apportionment-Lawfulness.pdf

Deloitte. (2023a). *2B. Identity matching—OCI and EIC*. https://robodebt.royalcommission.gov.au/publications/deloitte-robodebt-process-maps

Deloitte. (2023b). *3B. Income matching—OCI*. https://robodebt.royalcommission.gov.au/publications/deloitte-robodebt-process-maps

Deloitte. (2023c). *4B. Debt calculation and notification—OCI baseline*. https://robodebt.royalcommission.gov.au/publications/deloitte-robodebt-process-maps

Deng, J. (2026). When can fraud operations authorize automation? A decision-support framework for fresh audit evidence and review workload. arXiv. https://arxiv.org/abs/2608.08577

El-Yaniv, R., & Wiener, Y. (2010). On the foundations of noise-free selective classification. *Journal of Machine Learning Research, 11*, 1605–1641. https://jmlr.org/papers/v11/el-yaniv10a.html

Franc, V., & Průša, D. (2019). On discriminative learning of prediction uncertainty. In K. Chaudhuri & R. Salakhutdinov (Eds.), *Proceedings of the 36th International Conference on Machine Learning* (Vol. 97, pp. 1963–1971). PMLR. https://proceedings.mlr.press/v97/franc19a.html

Gilboa, I., & Schmeidler, D. (1989). Maxmin expected utility with non-unique prior. *Journal of Mathematical Economics, 18*(2), 141–153. https://doi.org/10.1016/0304-4068(89)90018-9

Green, B. (2022). The flaws of policies requiring human oversight of government algorithms. *Computer Law & Security Review, 45*, Article 105681. https://doi.org/10.1016/j.clsr.2022.105681

Hardy, K. (2026). From human oversight to effective control: A comparative documentary framework for high-impact AI systems. *Design+*. Advance online publication. https://doi.org/10.36922/DP026290034

Landau, S., Dempsey, J. X., Kamar, E., & Bellovin, S. M. (2024). *Recommendations for government development and use of advanced automated systems to make decisions about individuals*. Stanford Center for International Security and Cooperation. https://cisac.fsi.stanford.edu/publication/recommendations-government-development-and-use-advanced-automated-systems-make

Leveson, N. (2012). *Engineering a safer world: Systems thinking applied to safety*. MIT Press.

Liao, J., Huang, Q., Qian, R., Mao, X., Cheng, J., Cui, K., Li, Y., Sun, J., & Hou, Y. (2026). Auditing provenance sensitivity in LLM agent action selection. arXiv. https://arxiv.org/abs/2607.20827

Lin, H., Cao, S., Luo, Z., Chai, W., Lee, M.-L., & Hsu, W. (2026). From evidence to action: How tool-using agents fail. arXiv. https://arxiv.org/abs/2610.07753

Little, J. D. C. (1961). A proof for the queuing formula: L = λW. *Operations Research, 9*(3), 383–387. https://doi.org/10.1287/opre.9.3.383

Lykouris, T., & Weng, W. (2025). Learning to defer in congested systems: The AI-human interplay. arXiv. https://arxiv.org/abs/2402.12237

Montanari, G., Scarsini, M., & Perchet, V. (2026). Learning when to automate: Queue control in human-AI service systems. arXiv. https://arxiv.org/abs/2607.06017

Moynihan, D. P., Herd, P., & Harvey, H. (2015). Administrative burden: Learning, psychological, and compliance costs in citizen–state interactions. *Journal of Public Administration Research and Theory, 25*(1), 43–69. https://doi.org/10.1093/jopart/muu009

Prabhudesai, S., Yang, L., Asthana, S., Huan, X., Liao, Q. V., & Banovic, N. (2023). Understanding uncertainty: How lay decision-makers perceive and interpret uncertainty in human-AI decision making. In *Proceedings of the 28th International Conference on Intelligent User Interfaces* (pp. 379–396). Association for Computing Machinery. https://doi.org/10.1145/3581641.3584033

Reisman, D., Schultz, J., Crawford, K., & Whittaker, M. (2018). *Algorithmic impact assessments: A practical framework for public agency accountability*. AI Now Institute. https://ainowinstitute.org/publications/algorithmic-impact-assessments-report-2

Rinta-Kahila, T., Someh, I., Gillespie, N., Indulska, M., & Gregor, S. (2022). Algorithmic decision-making and system destructiveness: A case of automatic debt recovery. *European Journal of Information Systems, 31*(3), 313–338. https://doi.org/10.1080/0960085X.2021.1960905

Roehl, U. B. U. (2023). Automated decision-making and good administration: Views from inside the government machinery. *Government Information Quarterly, 40*(4), Article 101864. https://doi.org/10.1016/j.giq.2023.101864

Roehl, U. B. U., & Hansen, M. B. (2024). Automated, administrative decision-making and good governance: Synergies, trade-offs, and limits. *Public Administration Review, 84*(6), 1184–1199. https://doi.org/10.1111/puar.13799

Royal Commission into the Robodebt Scheme. (2023). *Report of the Royal Commission into the Robodebt Scheme*. https://robodebt.royalcommission.gov.au/publications/report

Services Australia. (2025). *Automation and artificial intelligence strategy 2025–27*. https://www.servicesaustralia.gov.au/sites/default/files/2025-05/automation-and-ai-strategy-2025-27.pdf

Sterz, S., Baum, K., Biewer, S., Hermanns, H., Lauber-Rönsberg, A., Meinel, P., & Langer, M. (2024). On the quest for effectiveness in human oversight: Interdisciplinary perspectives. In *Proceedings of the 2024 ACM Conference on Fairness, Accountability, and Transparency* (pp. 2495–2507). Association for Computing Machinery. https://doi.org/10.1145/3630106.3659051

Sztandar-Sztanderska, K. (2026). How context matters: Human oversight of automated decision-making systems in welfare administration. *Journal of European Social Policy, 36*(3), 255–269. https://doi.org/10.1177/09589287251358069

Tabassi, E. (2023). *Artificial intelligence risk management framework (AI RMF 1.0)*. National Institute of Standards and Technology. https://doi.org/10.6028/NIST.AI.100-1

Wang, Z., & Rachev, S. T. (2026). Operating imperfect AI: Reliability drift and human congestion. arXiv. https://arxiv.org/abs/2601.22295
