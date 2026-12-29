# UC-NO-05 — End-to-end WAMPAC system demonstration

## 1. DESCRIPTION OF THE USE CASE

### 1.1 Use Case Identification

**Use Case ID:** UC-NO-05

**Use Case Name:** End-to-end WAMPAC system demonstration

**Tool Name:**

Integrated cloud-based WAMPAC/RNDP platform combining wide-area monitoring, stability detection, security-constrained optimisation, coordinated protection and TSO-DSO coordination functions.

**Project / Demonstrator:** INNO4GRID – DT2: Implementation of a WAMPAC system applied to T&D systems in Norway.

**Country / Demonstration Area:**

Norway – Statnett R&D cloud platform, selected transmission-grid datasets, replicated DSO streams, and simulation/HIL environments when applicable.

**Area / Domain(s) / Zone(s):**

Area: electrical energy system.  
Domains: transmission and contextual distribution-system operation.  
Zones: process, field, station, operation and enterprise.  
Functions: data ingestion, semantic contextualisation, event detection, decision support, optimisation, coordinated protection, flexibility coordination, operator interaction and validation.

### 1.2 Version Management

**Version No.:** 1

**Date:** 2026-11-17

**Author(s):** Statnett / Norwegian demonstrator partners

**Approval Status:** Initial draft for partner review

### 1.3 Scope and Objectives

**Scope:**

This use case demonstrates the complete WAMPAC chain across the Norwegian demonstrator, integrating the capabilities defined in N-UC1 to N-UC4. It covers acquisition and replay of PMU, grid-model, operational and replicated DSO data; data-quality and semantic validation; wide-area detection; security-constrained assessment and optimisation; coordinated protection or TSO-DSO response; operator review; controlled simulation/HIL execution where applicable; evaluation via KPIs, audit and provenance capture. The current demonstrator remains advisory and test-environment based and does not imply automatic operational field control.

**Objective(s):**

1. Integrate the Norwegian WAMPAC components into a traceable end-to-end workflow.  
2. Demonstrate ingestion, validation, contextualisation and routing of PMU data streams, grid-model, operational and replicated DSO information.  
3. Initiate and execute the appropriate analytics and decision-support functions from N-UC1 to N-UC4.  
4. Present alarms, recommendations, constraints and the respective information to authorised users.  
5. Validate selected recommendations in simulation or HIL (where applicable) and assess technical effectiveness.  
6. Quantify end-to-end latency, reliability, scalability, reproducibility and operator usability.

**Related Business Case(s):**

BUC-03: Provide wide-area T&D situational awareness for grid stability.  
BUC-04: Detect and mitigate emerging grid-security and stability disturbances.

**Problem / Expected Added Value:**

The individual algorithms and interfaces provide value only when they operate as a common system. Inconsistent identifiers, timestamps, quality flags, model versions, etc.rs can prevent correct end-to-end operation even when each component works independently.  
This use case demonstrates the integrated WAMPAC chain, identifies potential interface and orchestration gaps, and provides reproducible evidence that monitoring, assessment, recommendation, validation and operator interaction can function effectivelly on Statnett’s RNDP.

### 1.4 Narrative of the Use Case

**Short Description:**

A configured grid-security scenario is initiated using historical replay, synthetic data or a controlled simulation/HIL case. RNDP ingests and validates the required data, creates a time-aligned and semantically consistent grid context, executes wide-area detection and routes the result to the relevant assessment function. SCOPF, coordinated protection or TSO-DSO coordination services produce recommendations. An authorised user reviews the evidence and approves controlled validation. The observed outcome is compared with the expected effect and all data, messages, configurations, decisions and KPI evidence are stored.

**Complete Description:**

The end-to-end demonstration begins when Statnett chooses an agreed scenario, dataset and acceptance criteria. PMU/PDC streams, network models, operating snapshots, protection status and replicated DSO information are acquired or replayed through authenticated interfaces. RNDP performs data-quality, timestamp, identifier, topology and model-version checks and associates all inputs with a common scenario and track records. The WAMPAC analytics detect an oscillation, voltage-stability risk, congestion, contingencies, protection-relevant event or TSO-DSO coordination need. The orchestration layer invokes the relevant module: oscillation/voltage-stability analytics, SCOPF, coordinated protection, or replicated DSO/flexibility coordination. Results are combined into operators' notifications incorporating the event, affected grid assets, severity,  potential binding constraints, recommended actions, expected impact, limitations and traceability. The authorised operator or engineer accepts, rejects or requests revisions. Accepted recommendations are applied only in the controlled simulation/HIL or replicated environment where applicable. RNDP then evaluates the observed response against the prediction and acceptance criteria and records end-to-end latency, data-exchange reliability, module status, operator decision, technical outcome, versions and KPI values. Failure at any interface or module produces a diagnostic report and fail-safe workflow state; no automatic operational field control is assumed.

### 1.5 Key Performance Indicators (KPI)

| KPI ID | KPI Name | Description | Related Objective |
|---|---|---|---|
| KPI#2.8 / UC5-KPI-01 | End-to-end scalability and replicability | Assess repeatable deployment and execution of the integrated WAMPAC workflow across agreed DT2 scenarios and configurations. Grant Agreement target: scalability/replicability ratio: >0.85/1. | Objectives 1, 2 and 6 |
| UC5-KPI-02 | End-to-end workflow success rate | Share of valid agreed demonstration cases completing ingestion, validation, analytics, recommendation, operator review and evidence storage without unhandled failure. Proposed target: >=90%; failed cases shall return traceable diagnostics. | Objectives 1-5 |
| KPI#2.7 / UC5-KPI-04 | Interoperability, traceability and TSO-DSO exchange reliability | Measure successful semantic mapping, metadata completeness, model/data/software provenance and reliable message exchange across the integrated chain. For TSO-DSO stress-test simulations, target data-exchange reliability: >90%; metadata and audit-record completeness target: >90% for valid demonstration runs. | Objectives 2, 5 and 6 |

### 1.6 Use Case Conditions

#### Assumptions

| ID | Assumption |
|---|---|
| A-01 | The selected UC1-UC4 functions and interfaces are available in version-controlled configurations. |
| A-02 | Historical, synthetic, and simulated sources are clearly distinguished from operational data. |
| A-03 | A common scenario identifier, time basis and grid asset mapping can be maintained across modules. |
| A-04 | Operator review and validation are sufficient for the current demonstrator; automatic operational actuation is excluded. |

#### Prerequisites

| ID | Prerequisite |
|---|---|
| PRE-01 | Approved end-to-end scenarios, expected outcomes and acceptance criteria. |
| PRE-02 | Authenticated access to RNDP, source data, analytic modules and simulation/HIL services (where applicable). |
| PRE-03 | Validated network-model, PMU, operational, protection and replicated DSO inputs required by the respective scenarios. |
| PRE-04 | Configured orchestration, semantic mappings, event routing, logging and fail-safe/error handling. |
| PRE-05 | Agreed partner roles for execution, operator review, technical validation and KPI assessment. |

## 3. TECHNICAL DETAILS

### 3.1 Actors

| Actor ID | Actor Name | Actor Type | Description / Responsibility |
|---|---|---|---|
| ACT-01 | Statnett (STAT) | System Operator / TSO | Defines scenarios and acceptance criteria, provides data and grid expertise, hosts the RNDP and leads operator review and demonstrator validation. |
| ACT-02 | SINTEF | Research organisation | Implements and integrates WAMPAC algorithms and services in RNDP and supports laboratory and end-to-end validation, including implementation of algorithms developed by NTNU. |
| ACT-03 | NTNU | University / research organisation | Develops and adapts WAMPAC algorithms, particularly voltage-stability methods for TSO-DSO applications, and supports smart-grid laboratory, control-room replica and simulation/HIL validation. |
| ACT-04 | RISE | Research organisation | Develops and validates preventive and corrective adaptive-control methods and smart system protection schemes, contributing simulation expertise and technical validation in coordination with NTNU and SINTEF. |
| ACT-05 | AUTICON | Technology provider / system integrator | Deploys and integrates services, HMIs, interfaces, workflow orchestration and monitoring in RNDP. |
| ACT-06 | ONTO | Technology provider | Provides knowledge-graph, semantic-context and explainable human-machine interaction capabilities. |
| ACT-07 | Statkraft (STKR) | Producer / flexibility stakeholder | Provides user perspective and specifications for generation and flexibility-related recommendations. |
| ACT-08 | Cloud-based WAMPAC platform - Statnett RNDP | Application / system | Hosts data pipelines and services, orchestrates workflows, presents results and stores audit/KPI evidence. |
| ACT-09 | PMU/PDC and operational data sources | Device / logical actor | Provide time-synchronised measurements, quality flags, operating snapshots and relevant status information. |
| ACT-10 | Network-model and semantic-context | Logical actor | Provide versioned grid models, mappings, identifiers, topology and cross-module semantic context. |
| ACT-11 | Open-source WAMPAC algorithm suite | Logical actor | Executes oscillation detection, voltage-stability assessment and other wide-area analytics. |
| ACT-12 | SCOPF module | Logical actor | Evaluates base-case and contingency security and produces feasible preventive or corrective recommendations. |
| ACT-13 | Coordinated protection module | Logical actor | Assesses protection response and produces selective backup or corrective recommendations. |
| ACT-14 | Replicated DSO and flexibility services | Logical actor / simulated organisation | Provide DSO state, constraints, coordination responses and simulated flexibility activation. |
| ACT-15 | Control-room operator / protection engineer | Human role | Reviews evidence and recommendations and authorises, rejects or modifies controlled validation actions. |
| ACT-16 | Simulation / RTDS / HIL environment | Device / system | Executes approved controlled scenarios or actions and returns measured system response. |

### 3.2 Applicable Standards & External References

| Ref. ID | Reference | Type | Relevance / Link |
|---|---|---|---|
| STD-01 | IEEE C37.118.2 and relevant PMU data conventions | Measurement-data interface | Time-synchronised phasor data, timestamps, quality and source traceability. |
| STD-02 | IEC 61970 / IEC 61968 CIM and ENTSO-E CGMES profiles | Information model / interoperability | Common grid-object, topology, model-version and boundary context across services. |
| STD-03 | IEC 61850 and IEC 60255 where applicable | Substation/protection information and testing | Protection events, CB status, controlled test interfaces and protection-performance considerations. |
| STD-04 | HTTPS/TLS, authenticated APIs and Kafka-compatible streaming | Security / transport | Controlled service access and exchange of data, events, commands and results. |

## 4. STEP-BY-STEP ANALYSIS OF USE CASE

### 4.1 Scenario Overview - 3 scenarios

| Scenario ID | Scenario Name | Description | Primary Actor | Trigger | Precondition | Postcondition |
|---|---|---|---|---|---|---|
| SCN-01 | Configure and validate end-to-end demonstration | Select a scenario and establish a complete, validated and traceable input path across the required sources and services. | ACT-01 Statnett | An agreed demonstration run is initiated. | Required services, datasets, mappings and acceptance criteria are available. | A validated end-to-end run configuration is released or blocking issues are reported. |
| SCN-02 | Detect and assess grid-security conditions | Ingest/replay data, execute wide-area analytics, identify a condition and route it to the appropriate assessment module. | ACT-08 RNDP | Validated scenario execution is launched. | SCN-01 completed successfully. | Traceable events and (technically) assessed recommendations are available. |
| SCN-03 | Operator review and controlled response | Present results and explanations; the authorised user accepts, rejects or modifies the proposed controlled action. | ACT-15 Operator / engineer | A set of recommendations is published. | Evidence, limitations and safety constraints are available. | An authorised decision and (if approved) a controlled instruction are stored. |
| SCN-04 | Validate outcome and record demonstrator evidence | Execute approved actions in simulation/HIL or replicated services, assess expected versus observed effects and store KPI evidence. | ACT-16 Simulation / HIL | A controlled validation is authorised. | Test interface and acceptance criteria are available. | Technical outcome, diagnostics, audit trail and KPI records are complete. |

### 4.2 Scenario Steps

| Step | Scenario | Activity | Description | Producer | Receiver | Info ID(s) |
|---|---|---|---|---|---|---|
| STEP-01 | SCN-01 | Define demonstration run | Statnett selects the scenario, source datasets, functions, expected outcomes, acceptance criteria and user roles. | ACT-01 Statnett | ACT-08 RNDP | INFO-01 |
| STEP-02 | SCN-01 | Upload configuration and versions | RNDP collects workflow, models, mapping, algorithms, interfaces and security configurations. | ACT-08 RNDP | ACT-10 Context services | INFO-02 |
| STEP-03 | SCN-01 | Acquire or replay input data | PMU/PDC, operational, protection and replicated DSO sources publish the required scenario data. | ACT-09 Data sources / ACT-14 Replicated DSO | ACT-08 RNDP | INFO-03 |
| STEP-04 | SCN-01 | Validate and contextualise inputs | RNDP checks quality, time alignment, identifiers, topology and provenance creating a common context. | ACT-08 RNDP / ACT-10 Context services | ACT-01 Statnett | INFO-04, INFO-05 |
| STEP-05 | SCN-02 | Execute wide-area detection | The algorithm suite computes oscillation, voltage-stability or other configured indicators and identifies an event. | ACT-11 Algorithm suite | ACT-08 RNDP | INFO-06 |
| STEP-06 | SCN-02 | Classify and route event | RNDP associates affected assets, severity invoking the configured assessment workflow. | ACT-08 RNDP | ACT-12 SCOPF / ACT-13 Protection / ACT-14 DSO services | INFO-07 |
| STEP-07 | SCN-02 | Perform security assessment | The selected module evaluates constraints, contingencies, protection response or TSO-DSO coordination conditions. | ACT-12 / ACT-13 / ACT-14 | ACT-08 RNDP | INFO-08 |
| STEP-08 | SCN-02 | Generate recommendation | The module publishes actions, anticipated effects, limitations and diagnostics. | ACT-12 / ACT-13 / ACT-14 | ACT-15 Operator / engineer | INFO-09 |
| STEP-09 | SCN-03 | Present integrated operator view | RNDP presents the event, grid context, evidence, recommendation, versions and workflow status. | ACT-08 RNDP | ACT-15 Operator / engineer | INFO-10 |
| STEP-10 | SCN-03 | Review and decide | The authorised user accepts, rejects, modifies or requests recalculation and records comments if any. | ACT-15 Operator / engineer | ACT-08 RNDP | INFO-11 |
| STEP-11 | SCN-03 | Prepare controlled validation | For an accepted recommendation, RNDP creates a safe test instruction and validation configuration. | ACT-08 RNDP | ACT-16 Simulation / HIL | INFO-12 |
| STEP-12 | SCN-04 | Execute controlled action | The simulation/HIL or replicated service applies the approved action and produces response measurements and status. | ACT-16 Simulation / HIL / ACT-14 DSO services | ACT-08 RNDP | INFO-13 |
| STEP-13 | SCN-04 | Assess expected versus observed effect | RNDP evaluates stability, security margins, selectivity, congestion relief or flexibility delivery against acceptance criteria. | ACT-08 RNDP | ACT-01 Statnett / ACT-15 Reviewer | INFO-14 |
| STEP-14 | SCN-04 | Calculate end-to-end KPIs | The platform calculates workflow success, reliability, mapping/metadata completeness, availability and technical effectiveness. | ACT-08 RNDP | ACT-01 Statnett | INFO-15 |
| STEP-15 | SCN-04 | Store reproducibility and audit evidence | RNDP stores complete data, messages, configurations, decisions, results and version references, including failures and diagnostics. | ACT-08 RNDP | ACT-01 Statnett | INFO-16 |

## 5. INFORMATION EXCHANGED

| Information ID | Name | Description | Related Step(s) |
|---|---|---|---|
| INFO-01 | End-to-end demonstration request | Scenario ID, purpose, scope, selected UC functions, expected outcome, acceptance criteria, initiator and timestamp. | STEP-01 |
| INFO-02 | Integrated configuration baseline | Workflow, security roles, model/mapping, algorithm and software/configuration versions. | STEP-02 |
| INFO-03 | Scenario input streams and states | PMU measurements, operating snapshots, network/protection status, model data and replicated DSO information with timestamps and quality. | STEP-03 |
| INFO-04 | End-to-end input-validation report | Data completeness, time alignment, mappings, topology/model consistency, access and interface status. | STEP-04 |
| INFO-05 | Common grid and provenance context | Scenario, grid assets, model version, dataset source, simulation flag, service/software versions and common identifiers. | STEP-04 |
| INFO-06 | Wide-area analytic result | Oscillation modes, damping, voltage-stability indicators, affected area and analytic diagnostics. | STEP-05 |
| INFO-07 | Integrated event record | Event type, severity, time, affected grid assets, quality and selected workflow. | STEP-06 |
| INFO-08 | Security assessment result | SCOPF constraints/margins, protection-response assessment or TSO-DSO/flexibility coordination assessment. | STEP-07 |
| INFO-09 | Integrated recommendation package | Proposed action, expected system effect, ranked alternatives, limits, safety constraints and diagnostics. | STEP-08 |
| INFO-10 | Operator decision-support view | Combined event, grid context, supporting evidence, recommendation, limitations, provenance and workflow status. | STEP-09 |
| INFO-11 | Operator review and authorisation record | Accept, reject, modify or recalculate decision, reviewer, timestamp, comments and conditions. | STEP-10 |
| INFO-12 | Controlled validation instruction | Approved simulated action or setpoint, test target, initial state, validity, safety constraints and expected response. | STEP-11 |
| INFO-13 | Observed validation response | Post-action measurements, component/service status, alarms, activations, trips and technical outcomes. | STEP-12 |
| INFO-14 | Expected-versus-observed assessment | Prediction errors, resulting margins, stability/selectivity, congestion relief or flexibility delivery and acceptance status. | STEP-13 |
| INFO-15 | End-to-end KPI record | Workflow success,availability, exchange reliability, semantic/metadata coverage and technical-effectiveness values. | STEP-14 |
| INFO-16 | Audit and reproducibility package | Complete message and decision trail, errors, diagnostics and references to model, data, mapping, software and configuration versions. | STEP-15 |
