# UC-NO-03 — Protection response and coordination

## 1. DESCRIPTION OF THE USE CASE

### 1.1 Use Case Identification

**Use Case ID:** UC-NO-03

**Use Case Name:** Protection response and coordination

**Tool Name:**

Cloud-based WAMPAC platform with detection and decision-support functions for smart coordinated protection schemes and coordinated resilient backup protection.

**Project / Demonstrator:** INNO4GRID – DT2: Implementation of a WAMPAC system applied to T&D systems in Norway.

**Country / Demonstration Area:**

Norway – selected transmission-grid areas and datasets, with protection response validated using historical replay, simulation and later RTDS/HIL where available.

**Area / Domain(s) / Zone(s):**

Area: electrical energy system;  
Domain: transmission, with contextual T&D data where applicable;  
Zones: process, field, station and operation;

### 1.2 Version Management

**Version No.:** 1

**Date:** 16/11/2026

**Author(s):** Statnett / Norwegian demo partners.

**Approval Status:** Working draft - ready for partner review

### 1.3 Scope and Objectives

**Scope:**

This use case covers detection of protection-relevant disturbances, assessment of primary-protection performance or gaps, selection of a coordinated backup response, and validation of the response in simulation or a later RTDS/HIL stage. The baseline is advisory and decision-support oriented. Operational automatic actuation is not assumed.

**Objective(s):**

1. Detect conditions requiring coordinated or backup protection.  
2. Assess whether the expected primary protection action occurred and identify potential protection gaps.  
3. Generate a technically justified response recommendation for operator or protection-engineer review.  
4. Validate selectivity, timing and system impact in simulation or HIL.  
5. Define a secure and fail-safe path toward future closed-loop operation.

**Related Business Case(s):**

BUC-03: Provide wide-area T&D situational awareness for grid stability.  
BUC-04: Detect and mitigate emerging grid-stability disturbances.

**Problem / Expected Added Value:**

Conventional backup protection can be slow or insufficiently coordinated when it relies mainly on local CT/VT measurements. Wide-area synchrophasor and protection-status information can improve disturbance discrimination and support a faster, more selective response. The use case adds value by combining PMU-based detection, network context, coordinated protection logic, engineering review and traceable validation.

### 1.4 Narrative of the Use Case

**Short Description:**

The WAMPAC platform detects a protection-relevant event, evaluates the observed primary-protection response, determines a coordinated backup or corrective response and presents it for operator or protection-engineer review. The selected response is initially validated through simulation or a relevant HIL environment if applicable.

**Complete Description:**

PMU measurements, event indications, circuit breaker (CB) or relay status where available, and network-model context are processed to identify faults, abnormal separation, overhead or unit trips and other conditions that may require coordinated protection. The platform classifies the event and compares the observed clearing or isolation with expected primary-protection behaviour. If a gap is detected, the coordinated protection module prepares a recommendation, including affected assets, proposed isolation, blocking or corrective action, timing constraints, etc. A protection engineer or authorised operator reviews the recommendation. Approved actions are applied only in a simulation or HIL environment during the current phase. The resulting stability, selectivity and unintended-disconnection risks are assessed and recorded. Future field actuation requires an approved closing-the-loop design which is out of scope here.

### 1.5 Key Performance Indicators (KPI)

| KPI ID | KPI Name | Description | Related Objective |
|---|---|---|---|
| KPI#2.5 / UC3-KPI-01 | Protection-event detection performance | Assess the ability of the protection analytics to correctly and rapidly identify the agreed fault and contingency scenarios. Target: 100% detection of staged events requiring an alarm, zero missed alarms, and fault-event detection time <100 ms in applicable HIL/simulation tests. False alarms shall be recorded and minimised. | Objectives 1–2 |
| UC3-KPI-02 | Response selectivity | Percentage of test cases where the recommended response isolates the necessary asset or area while avoiding unnecessary disconnection. Report unintended trips and overreach/underreach cases. | Objectives 2–4 |
| UC3-KPI-03 | Latency | Elapsed time from availability of the required measurements/status information to publication of the coordinated response recommendation, reported by scenario and configuration. | Objectives 1 and 3 |

### 1.6 Use Case Conditions

#### Assumptions

| ID | Assumption |
|---|---|
| A-01 | Protection-relevant PMU signatures can be distinguished from data-quality problems and normal switching events. |
| A-02 | Protection status, CB status or equivalent simulated event information can be represented in the RNDP environment when operational distance or differential relay integration is unavailable. |
| A-03 | The initial demonstration may stop at recommendation, simulated actuation or approved test-environment actuation. |

#### Prerequisites

| ID | Prerequisite |
|---|---|
| PRE-01 | Validated detection functions from N-UC1 or equivalent trusted event inputs. |
| PRE-02 | Protection scenarios and expected primary/backup behaviour agreed with Statnett protection experts. |
| PRE-03 | A simulation or HIL environment able to represent faults, trips, protection actions and system response. |

## 3. TECHNICAL DETAILS

### 3.1 Actors

| Actor ID | Actor Name | Actor Type | Description / Responsibility |
|---|---|---|---|
| ACT-01 | Statnett (STAT) | System Operator | Hosts the Norwegian demonstrator and R&D cloud platform; provides PMU data, grid context and operational expertise. |
| ACT-02 | SINTEF | Research organisation | Implements and integrates WAMPAC algorithms and services in RNDP and supports laboratory and end-to-end validation, including implementation of algorithms developed by NTNU. |
| ACT-03 | NTNU | University / research organisation | Develops and adapts WAMPAC algorithms, particularly voltage-stability methods for TSO-DSO applications, and supports smart-grid laboratory, control-room replica and simulation/HIL validation. |
| ACT-04 | RISE | Research organisation | Develops and validates preventive and corrective adaptive-control methods and smart system protection schemes, contributing simulation expertise and technical validation in coordination with NTNU and SINTEF. |
| ACT-05 | AUTICON | Technology provider / system integrator | Deploys the WAMPAC system, supports HMIs between Statnett cloud-based solutions and third parties, and integrates the open-source algorithms into Statnett’s R&D platform. |
| ACT-06 | WAMPAC platform (RNDP) | Logical actor | R&D platform and workflow orchestrator. Receives data, executes analytics, stores evidence and presents recommendations and alarms. |
| ACT-07 | PMU / PDC data source | Device | Measurement source. Provides high-resolution, time-synchronised electrical measurements and quality indicators. |
| ACT-08 | Protection-status source | Logical actor | Protection-event source. Provides relay events, CB status, disturbance records or simulated protection indications. |
| ACT-09 | Coordinated protection module | Logical actor | Decision-support logic. Assesses primary response and computes selective backup or corrective recommendations. |
| ACT-10 | Control-room operator | Human actor / operational role | Primary operational user. Reviews alarms, root causes and recommended actions. |
| ACT-11 | Protection engineer | Human actor / operational role | Defines, reviews and validates protection logic, scenarios and response behaviour. |
| ACT-12 | Simulation / RTDS / HIL environment | Device | Controlled validation environment. Applies approved test actions and returns system and protection response. |

### 3.2 Applicable Standards & External References

| Ref. ID | Reference | Type | Relevance / Link |
|---|---|---|---|
| STD-01 | IEEE C37.118.2 and relevant PMU data conventions |  | Synchrophasor measurements, quality and PMU/PDC data exchange. |
| STD-02 | IEC 61850 | Information model / interoperability | Exchange of protection events, CB status and future test/control interfaces (if applicable) |
| STD-03 | IEC 60255 series | Security and interface specification | Protection relay behaviour, testing and performance considerations. |
| STD-04 | IEC 61970/61968 CIM and ENTSO-E CGMES |  | Identifies grid objects, topology, model versions and assets affected by recommendations. |

## 4. STEP-BY-STEP ANALYSIS OF USE CASE

### 4.1 Scenario Overview - 3 scenarios

| Scenario ID | Scenario Name | Description | Primary Actor | Trigger | Precondition | Postcondition |
|---|---|---|---|---|---|---|
| SCN-01 | Detect protection-relevant event | Detection of events related to system protection schemes | ACT-06 WAMPAC platform | Required streams, quality checks and event logic are available. | Event is classified and passed to protection assessment. | A traceable and validated SCOPF input package is available or validation issues are reported (if any). |
| SCN-02 | Assess protection and recommend coordinated response | System protection schemes | ACT-09 Coordinated protection module | Protection logic, expected behaviour and affected assets are configured. | Recommendation, timing, etc., are presented for review. | A recommended solution, or an explicit infeasibility/failure diagnosis, is stored with run metadata. |
| SCN-03 | Validate response in simulation / HIL | Validation; response candidate is approved for test. | ACT-11 Protection Engineer | Test model, interface, safety constraints are available. | Effectiveness, latency, and audit evidence are documented. | Recommendation is accepted for demonstrator evidence, rejected with comments, or returned for revised inputs; KPI evidence is stored. |

### 4.2 Scenario Steps

| Step | Scenario | Activity | Description | Producer | Receiver | Info ID(s) |
|---|---|---|---|---|---|---|
| STEP-01 | SCN-01 | Prepare protection-relevant measurements | RNDP processes PMU measurements, quality flags, relevant protection/breaker status and model context. | ACT-07 PMU/PDC and ACT-08 Protection-status source | ACT-06 WAMPAC platform | INFO-01, INFO-02, INFO-03 |
| STEP-02 | SCN-01 | Protection-relevant event detected | Detection of event type, affected area and severity. | ACT-06 WAMPAC platform | ACT-09 Coordinated protection module | INFO-04 |
| STEP-03 | SCN-02 | Establish expected primary and backup protection response | The module retrieves configured protection logic, expected clearing/isolation and relevant constraints. | ACT-06 WAMPAC platform | ACT-09 Coordinated protection module | INFO-03, INFO-05 |
| STEP-04 | SCN-02 | Compare observed and expected response | Observed fault clearing, CB status and post-event measurements are compared with expected behaviour to identify a protection issue/gap. | ACT-09 Coordinated protection module | ACT-11 Protection engineer | INFO-06 |
| STEP-05 | SCN-02 | Determine selective backup/corrective action | The module proposes isolation, blocking or corrective action, timing, affected assets, and protection logic. | ACT-09 Coordinated protection module | ACT-10 Operator / ACT-11 Protection engineer | INFO-07 |
| STEP-06 | SCN-02 | Review before action | The reviewer accepts, rejects, modifies or blocks the recommendation for controlled testing. | ACT-11 Protection engineer | ACT-13 Protection/control test interface | INFO-08 |
| STEP-07 | SCN-03 | Implementation in controlled environment | The test interface applies the approved trip, block or corrective control action to the simulator or HIL model. | ACT-13 Protection/control test interface | ACT-12 Simulation/RTDS/HIL | INFO-09 |
| STEP-08 | SCN-03 | Evaluate selectivity and resilience | The platform checks fault clearing, unintended disconnections and differences from the expected response, then stores the full audit trail. | ACT-12 Simulation/RTDS/HIL and ACT-06 WAMPAC platform | ACT-10 Operator / ACT-11 Protection engineer | INFO-10, INFO-11 |

## 5. INFORMATION EXCHANGED

| Information ID | Name | Description | Related Step(s) |
|---|---|---|---|
| INFO-01 | PMU time-series data | Time-synchronised voltage/current phasors, frequency, RoCoF and quality indicators used for event detection. | STEP-01 |
| INFO-02 | Protection event and CB status | Relay event, trip flags, CB position, disturbance record reference or simulated protection indication. | STEP-01, STEP-04 |
| INFO-03 | Grid and protection context | Affected assets, topology/model version, protection-zone mapping, settings references and expected protection (primary/backup) behaviour. | STEP-01, STEP-03 |
| INFO-04 | Disturbance classification | Event type, location/zone estimate, severity, timestamp, etc. | STEP-02 |
| INFO-05 | Expected protection response | Expected clearing/isolation sequence, timing limits, blocking conditions and backup logic applicable to the event. | STEP-03 |
| INFO-06 | Protection performance assessment | Observed versus expected response, identified gaps, uncertainty and need for backup/corrective response. | STEP-04 |
| INFO-07 | Coordinated response recommendation | Proposed action(s), affected assets, timing, rationale, constraints, and expected system impact. | STEP-05 |
| INFO-08 | Authorisation record | Accept, reject, modify or block decision with reviewer identity, timestamp and comments. | STEP-06 |
| INFO-09 | Approved test action | Authorised simulated trip, block or corrective action with test target, validity period and safety constraints. | STEP-07 |
| INFO-10 | Post-action validation result | System/protection response, clearing time, selectivity,  unintended trips and potential deviations. | STEP-08 |
| INFO-11 | Protection audit and KPI record | Records from inputs through recommendation, authorisation, action and outcome, including configuration/software versions and KPI values. | STEP-08 |
