# TwinSeal
TwinSeal: Patient-Guided Adaptive Authorization and Verifiable Privacy Exposure Accounting for Digital Health Twins

Research project: TwinSeal
Research domain: Digital Health Twins · Privacy-Preserving AI · Cybersecurity · Adaptive Authorization · Verifiable Data Governance
Project duration: 12 months
Proposed funding: Open Science Foundation – Verifiable Privacy for Digital Health Twins (2026)

1. Overview

Personal digital health twins are creating new opportunities for personalized healthcare by integrating longitudinal health records, wearable-device measurements, physiological observations, medical histories, and AI-generated predictions. By continuously processing and updating personal health information, these systems can support health monitoring, personalized recommendations, risk prediction, and more informed healthcare decisions.

However, the continuous collection, computation, derivation, and sharing of personal health information introduce fundamental privacy challenges. A patient's information may pass through multiple applications, computational services, AI models, and healthcare stakeholders. Even when individual disclosures are authorized, combining information released at different times can reveal sensitive attributes that were never explicitly disclosed. Furthermore, conventional access-control mechanisms provide limited support for preserving patient-defined privacy obligations across derived results or accounting for what individual recipients can infer from accumulated disclosures.

TwinSeal addresses this challenge by investigating a patient-centered framework for adaptive, verifiable, and lifetime privacy protection in personal digital health twins.

The central research idea is to move beyond static access permissions and isolated data-protection decisions toward continuous privacy governance that follows personal health information throughout its lifecycle. TwinSeal combines cryptographic data provenance and authorization, a patient-guided adaptive AI authorization agent, and recipient-aware cumulative privacy exposure accounting. These mechanisms are complemented by verifiable evidence of authorized operations and information disclosures.

The ultimate objective is to give individuals meaningful and persistent control over how their health information is accessed, processed, derived, and shared, while investigating the trade-off between privacy protection and the usefulness of personalized health intelligence.

2. The Research Problem

Existing privacy and access-control approaches generally focus on whether a user or application is authorized to access a particular dataset or resource. However, personal digital health twins introduce a more complex situation in which information is continuously transformed and reused.

TwinSeal investigates four interconnected research challenges.

2.1 Privacy obligations across data derivation and reuse

Health information is rarely used only in its original form. A digital health twin may generate risk scores, predictions, behavioral indicators, health summaries, and other derived results. These outputs may subsequently be stored, shared, or processed independently of their original data.

Consequently, controlling access to the original records is insufficient if derived information can be reused without respecting the patient's original authorization and privacy conditions.

A fundamental challenge is therefore to ensure that privacy policies, authorization conditions, and data provenance remain associated with information as it evolves through successive computational operations.

2.2 Patient authorization at scale

Patients should be able to decide how their personal health information is used. However, requiring explicit approval for every access request, computation, or disclosure is impractical.

Moreover, patient preferences are not necessarily static. Individuals may approve certain uses, reject others, and change their decisions as their health circumstances, expectations, and understanding of privacy risks evolve.

The challenge is to provide adaptive authorization that learns individual preferences and reduces unnecessary intervention while preserving the patient's ultimate authority.

2.3 Cumulative and recipient-dependent privacy exposure

A disclosure that appears harmless in isolation may become sensitive when combined with previously disclosed information.

For example, a recipient who already knows a patient's age range and activity patterns may infer additional health conditions from a subsequently disclosed prediction or health summary. Similarly, several individually low-risk disclosures may collectively reveal information that the patient never intended to share.

The resulting exposure depends not only on the information being released but also on the recipient's prior knowledge, previously received information, and ability to combine different disclosures.

TwinSeal therefore investigates privacy exposure as a cumulative and recipient-dependent phenomenon rather than treating every disclosure as an independent event.

2.4 Verifiable privacy enforcement

Patients need more than a statement that their information is protected. They should be able to inspect which operations were authorized, what information was processed or disclosed, under which conditions, and how those actions affected their privacy exposure.

This introduces a further challenge: providing verifiable evidence of authorization and information flows, including investigating how to establish that relevant operations and disclosures have not been silently omitted from the evidence presented to the patient.

3. TwinSeal: Proposed Research Framework

TwinSeal investigates four complementary mechanisms that jointly support patient-controlled privacy throughout the lifetime of a personal digital health twin.

3.1 Patient-Bound Privacy Capsules

Core idea: Privacy and authorization obligations should follow health information, including its derived results.

TwinSeal introduces the concept of Patient-Bound Privacy Capsules: cryptographically protected metadata logically associated with original health data and information derived from it.

A privacy capsule is intended to preserve:

A cryptographic commitment or fingerprint identifying the associated data.

The patient's authorization and applicable privacy policies.

Permitted operations and purposes.

Authorized recipients and relevant usage conditions.

Authorization validity and expiry conditions.

Data provenance and links to the source information.

The derivation relationships connecting original data to subsequent results.

Relevant privacy exposure and disclosure state.

The capsule does not necessarily contain the underlying health information. It can accompany or securely reference the information while preserving its associated authorization and provenance metadata.

Novel research direction: Privacy and authorization inheritance.

When an authorized computation generates a new health result, the resulting information should retain verifiable links to its source data and the authorization conditions under which it was produced.

For example, if a digital health twin generates a health-risk prediction from several patient records, the prediction should not become an unrestricted information asset simply because it is a new output. Its subsequent use should remain subject to the applicable patient-defined privacy obligations.

TwinSeal will investigate how these obligations can be propagated, combined, and verified across successive computational operations, including cases in which derived results are reused without directly accessing the original records.

This mechanism aims to address an important limitation of conventional access control: protecting the original data does not necessarily protect the information that can be derived from them.

3.2 Patient-Guided Adaptive AI Authorization Agent

Core idea: An intelligent agent should represent the patient's privacy preferences without becoming an independent authority over the patient's information.

TwinSeal introduces a Patient-Guided Adaptive Authorization Agent (PGAAA) to assist individuals in managing recurring and evolving authorization requests.

The agent will learn from:

Explicit patient approvals and rejections.

Previously established privacy preferences.

The purposes and contexts of previous requests.

The privacy consequences of earlier disclosures.

Changes in the patient's authorization decisions over time.

When a new request is received, the agent will consider its context, including the requester, intended purpose, requested data, computational operation, AI model, generated output, recipient, and relevant privacy exposure history.

Based on this information, it will determine whether the request falls within the patient's established preferences and delegated authorization boundaries.

The agent will be able to handle familiar and low-risk recurring requests autonomously within strictly defined limits. Novel, ambiguous, sensitive, or potentially high-risk requests will be escalated to the patient for explicit consideration.

Critical security principle: Adaptation must never override patient authority.

The agent will operate under hard patient-defined constraints, including permitted purposes, restricted data categories, authorized recipients, and exposure limits. Cryptographic authorization and deterministic policy enforcement will constrain the agent's decisions. AI will support request interpretation and preference learning, but it will not independently grant unrestricted access or expand its delegated authority.

TwinSeal will investigate how an adaptive agent can reduce the burden of repetitive authorization decisions while preserving patient control, transparency, and the ability to revise or revoke delegated permissions.

3.3 Recipient-Aware Privacy Exposure Engine

Core idea: Privacy risk depends on what a particular recipient can infer from a new disclosure, given everything that recipient already knows or has received.

TwinSeal introduces a recipient-aware privacy exposure engine to estimate the additional sensitive information that may become inferable when health information is disclosed or processed.

Unlike conventional sensitivity scoring, which primarily evaluates individual data items, this mechanism considers the cumulative information revealed through successive releases.

Its analysis will consider:

The recipient's existing knowledge, represented through an explicit or experimentally controlled knowledge profile.

All previous disclosures made to that recipient.

Correlations among health attributes.

Information revealed through combinations of individually less-sensitive attributes.

Derived health predictions, risk scores, and other computational outputs.

AI-generated summaries, explanations, and textual descriptions.

The additional information that can be inferred from a proposed new release.

For example, disclosing a patient's activity statistics may appear relatively harmless. However, when combined with previously shared physiological measurements and health predictions, the information may allow a recipient to infer a sensitive health condition.

The engine will therefore investigate the marginal privacy exposure introduced by each new disclosure and how that exposure contributes to the recipient's cumulative information.

Potential approaches include information-theoretic privacy measures, Bayesian inference and vulnerability analysis, and empirical inference attacks. Their suitability and accuracy will be evaluated rather than assuming that a single sensitivity score adequately captures privacy leakage.

The estimated exposure will be compared against patient-defined privacy constraints. Depending on the result, a proposed operation or disclosure may proceed, require additional patient authorization, or be denied.

Novel research direction: Recipient-dependent, longitudinal privacy exposure accounting.

TwinSeal aims to investigate how privacy exposure evolves for an individual over time, taking into account not only what is disclosed but also to whom it is disclosed and what the recipient may infer by combining successive releases.

3.4 Verifiable Execution and Disclosure Evidence

Core idea: Patients should be able to verify how their information was used, not merely trust that access policies were respected.

TwinSeal will investigate mechanisms for generating verifiable evidence associated with authorized operations and disclosures.

Such evidence should enable patients to inspect:

Which data were accessed or processed.

Which operation or computational purpose was declared.

Which authorization permitted the operation.

Which derived results were generated.

Whether information was disclosed and to which recipient.

How the operation affected the patient's privacy exposure state.

The evidence will preserve links to relevant privacy capsules and authorization decisions, allowing patients to trace information flows across successive operations.

Tamper-evident records alone are not sufficient to demonstrate that all relevant operations have been recorded. Consequently, TwinSeal will also investigate mechanisms for strengthening evidence completeness, potentially through an independently verifiable execution reference mechanism and externally witnessed log checkpoints.

The objective is to make authorization, execution, and disclosure histories independently inspectable and verifiable, while identifying the trust assumptions and limitations of the proposed mechanisms.

4. Research Novelty and Expected Contributions

TwinSeal's novelty lies in investigating the interaction of adaptive patient authorization, privacy-obligation propagation, and recipient-aware cumulative exposure accounting within a unified personal health-twin privacy framework.

Its main expected research contributions are:

Privacy-obligation inheritance for derived health information: A cryptographic provenance and authorization mechanism that maintains patient-defined privacy conditions across original data, computational operations, and derived results.

Patient-guided adaptive authorization: An AI-assisted authorization agent that learns individual privacy preferences and previous disclosure consequences, while operating under cryptographically enforced delegation boundaries and explicit patient authority.

Recipient-aware cumulative privacy exposure: A privacy accounting approach that estimates the additional sensitive information a particular recipient can infer from successive disclosures, considering prior knowledge, correlated attributes, derived predictions, and AI-generated text.

Verifiable privacy-operation evidence: Mechanisms that allow patients to inspect and verify authorization decisions, computational operations, and information disclosures, while investigating the completeness of the resulting evidence.

Privacy–utility characterization: An empirical investigation of how patient-defined privacy restrictions affect the availability, analytical accuracy, and personalization of digital health intelligence.

These contributions are intended to move digital health twin privacy beyond isolated access decisions and static protection mechanisms toward adaptive, longitudinal, and individually verifiable privacy governance.

5. Research Questions and Hypotheses

The project is guided by the following overarching research question:

How can digital health twins provide patient-controlled, adaptive, and verifiable privacy throughout the lifetime of personal health data, from storage and computation to derived results and information sharing?

The research will investigate the following questions:

RQ1 – Privacy inheritance: How can patient-defined authorization and privacy obligations be cryptographically associated with original health data and propagated to derived results across successive computational operations?

RQ2 – Adaptive authorization: To what extent can an AI agent learn individual privacy preferences and reduce repetitive authorization decisions without exceeding patient-defined delegation boundaries?

RQ3 – Cumulative exposure: How accurately can recipient-aware exposure estimation identify the additional sensitive information inferable from successive and correlated health-data disclosures?

RQ4 – Verifiability: How can patients independently inspect and verify authorized operations and disclosures, and what mechanisms are needed to strengthen the completeness of the evidence?

RQ5 – Privacy–utility trade-off: How do increasingly restrictive privacy policies affect analytical accuracy, data availability, and the usefulness of personalized health insights?

The central hypothesis is that integrating these mechanisms can reduce unauthorized or excessive information exposure while maintaining useful personalized health intelligence and meaningful patient control.

6. Threat Model and Privacy Objectives

TwinSeal focuses on protecting an individual's personal health information throughout its lifecycle, including original records, computational inputs, derived results, and disclosed information.

6.1 Adversaries and threats

The research considers the following threats:

Unauthorized data access: Applications, users, or services attempt to access health information without valid patient authorization.

Over-privileged or compromised authorization agents: An agent may make inappropriate decisions, be manipulated by malicious requests, or attempt to operate beyond the authority delegated by the patient.

Unauthorized reuse of derived information: A recipient may reuse a prediction, summary, or other derived result in ways that violate the authorization conditions associated with its source information.

Cumulative inference attacks: A recipient may combine multiple disclosures, correlated attributes, derived predictions, or AI-generated explanations to infer sensitive information that was not explicitly disclosed.

Incomplete or manipulated evidence: Relevant operations or disclosures may be omitted, altered, or misrepresented in the records presented to the patient.

6.2 Privacy objectives

TwinSeal aims to investigate mechanisms supporting:

Patient-defined authorization and delegation.

Provenance and privacy-obligation preservation.

Restriction of unauthorized operations and reuse.

Awareness of cumulative and recipient-dependent information exposure.

Verifiable evidence of authorized operations and disclosures.

Patient visibility and control over evolving privacy decisions.

TwinSeal does not assume that all information leakage can be eliminated. Instead, it investigates how exposure can be estimated, constrained by patient-defined policies, and made more transparent and verifiable.

The threat model and resulting guarantees will explicitly identify trust assumptions, including the capabilities and limitations of computational services, enforcement mechanisms, and recipients.

7. Methodology and Research Plan

The project will follow an iterative design, implementation, and experimental evaluation methodology.

Stage 1 – Privacy model and policy foundations

Define the individual health-twin lifecycle, relevant actors, adversarial capabilities, authorization policies, privacy constraints, and data-derivation relationships. Formalize the information and authorization properties that the proposed mechanisms should preserve.

Stage 2 – Privacy capsules and authorization inheritance

Develop the cryptographic representation of patient-bound privacy capsules. Investigate how source provenance, permitted purposes, recipients, and authorization conditions can be associated with derived information and propagated through successive operations.

Stage 3 – Adaptive authorization agent

Develop the patient-guided authorization agent and its preference-learning mechanism. Investigate request interpretation, recurring-request classification, bounded autonomous decisions, escalation policies, and the enforcement of hard patient-defined constraints.

Stage 4 – Recipient-aware exposure estimation

Develop the privacy exposure engine and investigate suitable information-theoretic and inference-based approaches. Model recipient knowledge and successive disclosures to estimate marginal and cumulative exposure.

Stage 5 – Verifiable evidence and integrated prototype

Integrate the mechanisms into a runnable TwinSeal prototype. Generate evidence linking authorization decisions, computational operations, derived results, and disclosures. Investigate mechanisms for detecting or preventing omissions in the evidence.

Stage 6 – Experimental validation

Evaluate the integrated framework against relevant baselines using controlled privacy attacks, longitudinal disclosure scenarios, and personalized health-twin workloads. Analyze privacy protection, patient intervention requirements, verification properties, computational overhead, and analytical utility.

8. Experimental Evaluation

TwinSeal will be evaluated using synthetic longitudinal health-twin profiles and suitable publicly available datasets. Synthetic data will be particularly important for constructing controlled patient profiles, correlated health attributes, recipient knowledge states, and disclosure histories.

The evaluation will compare TwinSeal with conventional access-control mechanisms, audit-log approaches, and privacy-accounting baselines. Where appropriate, individual mechanisms will also be evaluated through ablation experiments to identify their respective contributions.

8.1 Privacy and authorization evaluation

Evaluate:

Out-of-policy authorization decisions.

Unauthorized or excessive access attempts.

Correct enforcement of patient-defined constraints.

Adaptive authorization accuracy.

Escalation of unfamiliar or sensitive requests.

Resistance to attempts to manipulate or exceed delegated authority.

8.2 Privacy exposure evaluation

Evaluate:

Success rates of attribute-inference and reconstruction attacks.

Accuracy and calibration of exposure estimates.

Detection of additional information revealed by successive disclosures.

Effects of recipient prior knowledge and correlated attributes.

Exposure arising from derived predictions and AI-generated textual outputs.

8.3 Verifiability evaluation

Evaluate:

Verification of authorization and operation evidence.

Consistency of provenance and derivation links.

Detection of altered or omitted evidence under the defined threat model.

Verification overhead and evidence-generation costs.

8.4 Patient control and utility evaluation

Evaluate:

Number of authorization requests requiring explicit patient intervention.

Accuracy of the agent's preference adaptation.

Frequency of inappropriate autonomous decisions.

False blocking of legitimate operations.

Analytical accuracy and usefulness of health-twin outputs under different privacy policies.

8.5 Privacy–utility trade-off

A central evaluation objective is to establish whether stronger privacy protection comes at the expense of useful health intelligence.

The experiments will investigate how different patient-defined authorization and exposure constraints affect data availability, analytical accuracy, personalization, and the ability to generate useful health insights.

Rather than assuming that privacy can be maximized without consequences, TwinSeal will characterize the trade-offs and identify conditions under which patient-controlled privacy can be maintained without unnecessarily restricting legitimate health-twin functionality.

9. Data, Ethics, and Open Science

The project will use a combination of:

Publicly available health-related datasets.

Appropriately licensed datasets, if additional data are required.

Synthetic longitudinal health-twin profiles generated for controlled experimentation.

Synthetic profiles will model realistic health attributes, correlations, derived predictions, and successive disclosures. They will support reproducible privacy and inference experiments without requiring identifiable patient records.

All datasets will be selected based on documented provenance, licensing conditions, and suitability for the intended research. Restricted datasets will be securely stored and accessed only by authorized project members. The project will minimize the use of identifiable personal information.

The research protocol will be submitted to the Lebanese American University Institutional Review Board (LAU IRB) before any research activity involving human participants or identifiable personal health data begins. Such activities will proceed only after the required ethical approval or determination has been obtained.

The project will follow open-science principles. The public repository will provide the prototype, experimental scripts, configuration files, and documentation needed to reproduce the main experiments using synthetic and openly available data, subject to applicable licensing and ethical restrictions.

10. Expected Outcomes

The expected outcomes of TwinSeal include:

A conceptual and technical framework for patient-controlled, adaptive, and verifiable privacy in personal digital health twins.

A prototype implementation of patient-bound privacy capsules and privacy-obligation inheritance.

A patient-guided adaptive authorization agent with bounded delegation and preference learning.

A recipient-aware privacy exposure engine for estimating marginal and cumulative information leakage.

A verifiable evidence mechanism for inspecting authorization, computation, and disclosure histories.

A reproducible experimental environment based on synthetic and public health-related data.

An empirical assessment of privacy protection, verification, patient intervention burden, computational overhead, and privacy–utility trade-offs.

Open-source software and research publications documenting the framework and experimental findings.

11. Scope and Research Boundaries

TwinSeal focuses primarily on privacy during computation and information sharing, supported by cryptographic provenance and authorization mechanisms associated with data storage and derivation.

The project is not intended to develop a new medical foundation model, replace healthcare providers, or build a complete commercial digital health twin platform. It focuses on the privacy governance mechanisms needed to make existing and future personal health twins more trustworthy.

The research will prioritize individual-level privacy rather than institutional or cohort-level data governance. Its experimental design will use public and synthetic data so that the main prototype and results can be independently reproduced.

The project will also distinguish between cryptographic integrity, authorization enforcement, and evidence completeness. These are related but different properties, and the framework will not claim that tamper-evident records alone prove that all operations have been recorded.

The proposed framework will investigate measurable privacy protection under explicit threat-model assumptions rather than promise the elimination of all possible information leakage.

12. Project Roadmap

The proposed project duration is 12 months.

Period

Main activities

Months 1–2

Threat model, privacy requirements, policy foundations, dataset preparation, and baseline definition

Months 3–4

Privacy capsules, cryptographic provenance, and authorization inheritance

Months 5–6

Patient-guided adaptive authorization agent and bounded delegation

Months 7–8

Recipient-aware exposure estimation and inference experiments

Months 9–10

Verifiable evidence mechanisms and integration of the prototype

Months 11–12

Experimental evaluation, reproducibility, documentation, and research dissemination

The implementation will be iterative, allowing findings from individual mechanisms to inform the integrated framework.

13. Open-Source Development and Reproducibility

TwinSeal is intended to be developed as an open research artefact.

The repository will progressively include:

Source code for the privacy capsule and provenance mechanisms.

Authorization policies and patient preference models.

The adaptive authorization agent.

Recipient-aware privacy exposure estimation modules.

Verifiable execution and disclosure evidence components.

Synthetic health-twin data generators.

Experimental configurations and evaluation scripts.

Baselines, benchmarks, and ablation experiments.

Installation instructions and reproducibility documentation.

The prototype will be designed to run on public or synthetic data without requiring access to identifiable patient records or proprietary healthcare infrastructure.

AI-assisted development may be used for selected research and software-engineering tasks. All generated code and research outputs will be reviewed and validated by the research team.

The repository will document dependencies, execution instructions, experimental assumptions, and applicable software and dataset licences. Publicly released artefacts will use an appropriate open-source licence.

14. Broader Impact

Digital health twins are expected to become increasingly important in personalized healthcare, continuous health monitoring, and AI-supported medical decision-making. However, their long-term adoption depends not only on the accuracy of their predictions but also on individuals' ability to understand and control how their personal information is used.

TwinSeal investigates a privacy model in which patients are not merely data owners granting isolated permissions. Instead, they become active participants in continuously governing the use, transformation, and disclosure of their personal health information.

By combining adaptive authorization, privacy-obligation inheritance, recipient-aware exposure accounting, and verifiable evidence, TwinSeal aims to contribute toward a new generation of privacy-aware digital health twins in which personalization and individual privacy can be considered together.

The long-term vision is simple: personal health intelligence should evolve with the individual, while privacy protection and patient authority evolve with it.

15. Project Status

TwinSeal is a proposed research project under development. The concepts, mechanisms, and evaluation objectives described in this repository define the intended research direction. Specific technical designs, algorithms, implementation choices, and experimental findings will be refined and documented as the research progresses.

No experimental results or performance guarantees are claimed at this stage.
