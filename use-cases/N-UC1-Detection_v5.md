# UC-NO-01 — Wide-area detection of inter-area oscillations and voltage-stability risks

## 1. DESCRIPTION OF THE USE CASE

### 1.1 Use Case Identification

**Use Case ID:** UC-NO-01

**Use Case Name:** Wide-area detection of inter-area oscillations and voltage-stability risks

**Tool Name:** Cloud-based WAMPAC platform with open-source oscillation-detection and voltage-stability algorithms.

**Project / Demonstrator:** INNO4GRID – DT2: Implementation of a WAMPAC system applied to T&D systems in Norway.

**Country / Demonstration Area:**

Norway - selected areas and datasets of the Norwegian transmission grid, with the DSO side represented through replicated or simulated communication streams.

**Area / Domain(s) / Zone(s):**

Area: electrical energy system;
Domain: transmission, with contextual T&D data where applicable;
Zones: process, field, station and operation;
Functions: PMU data ingestion, analytics, event detection, visualisation and operator notification.

### 1.2 Version Management

**Version No.:** 0.1

**Date:** 2026-11-11

**Author(s):** Statnett / Norwegian demo partners.

**Approval Status:** Working draft - ready for partner review

### 1.3 Scope and Objectives

**Scope:**

This use case covers the acquisition and replay of existing Statnett synchrophasor measurements, their contextualisation with grid-model information, and the execution of algorithms that detect inter-area oscillations and assess voltage-stability conditions.
Initial validation uses historical PMU data. Virtual or synthetic data supports controlled event injections and demonstration.
Near-real-time delivery is a later step, using delayed data replayed as live.

**Objective(s):**

1. Detect inter-area oscillations accurately and early.
2. Identify deteriorating voltage-stability conditions and provide interpretable indicators.
3. Validate open-source WAMPAC algorithms using real historical PMU streams and controlled synthetic events.
4. Present alarms, event classifications and supporting context to the operator through the WAMPAC HMI.

**Related Business Case(s):**

BUC-03: Provide wide-area T&D situational awareness for grid stability.
BUC-04: Detect and mitigate emerging grid-stability disturbances.

**Problem / Expected Added Value:**

Increasing inverter-based generation, changing transfer patterns and lower inertia can make dynamic behaviour harder to observe using conventional SCADA alone.
High-resolution PMU analytics can reveal oscillatory modes and voltage-stability deterioration earlier, while the cloud platform allows scalable validation across many streams.

### 1.4 Narrative of the Use Case

**Short Description:**

The platform ingests and replays PMU measurements, runs oscillation and voltage-stability algorithms, and presents detected events, indicators and contextual information to the operator.

**Complete Description:**

More than 150 existing PMU streams are made available through the Statnett R&D platform.
Historical measurements are the primary validation source. Synthetic or virtual streams are used to inject well-defined events without exposing operational data in public demonstrations. Algorithms developed by the Nordic research partners estimate oscillatory modes, damping and voltage-stability indicators, correlate results with grid objects using CIM/CGMES-oriented mappings, and create alarms or analytic results.
NEWEPS is considered both an actor and a potential information source. The HMI presents the event, affected measurements or grid area, confidence or severity information and relevant procedures. Near-real-time replay is introduced after historical-data validation; it does not imply immediate operational deployment.

### 1.5 Key Performance Indicators (KPI)

| KPI ID | KPI Name | Description | Related Objective |
|---|---|---|---|
| KPI-01 | Inter-area oscillation detection accuracy | Percentage of labelled or expert-reviewed oscillation events correctly detected under historical and simulated test conditions. Target: >95% detection accuracy. Report true detections, missed detections and false alarms separately | All |
| KPI-02 | Detection-alert response time | Time from the defined event onset, or from availability of the minimum required analysis window, to generation of the detection alert. Target: <1 s, excluding any unavoidable algorithm observation window where applicable. | All |
| KPI-03 | Missed alarms in controlled-event validation | Number of known inter-area oscillation or voltage-stability events in the agreed historical, synthetic or HIL validation dataset for which the WAMPAC detection algorithms fail to generate the expected detection/alarm. Target: missed-event rate ≤5% across the agreed validation dataset and  ≤1% missed high-severity events. | All |
| KPI-04 | PMU data-stream coverage and quality | Proportion of selected PMU streams successfully ingested, time-aligned, quality-checked and mapped to grid context. Proposed target: ≥95% stream availability, ≥95% valid samples, and ≥ 95% successfully mapped streams, subject to confirmation by Statnett and the algorithm partners. | All |

### 1.6 Use Case Conditions

#### Assumptions

| ID | Assumption |
|---|---|
| A-01 | Existing PMU measurements and timestamps are sufficiently accurate for the selected analyses. |
| A-02 | Historical data contains representative normal and disturbed operating conditions, supplemented by synthetic events where needed. |
| A-03 | Grid-model and measurement-to-component mappings can be made available at a Graph Database at an appropriate level of detail. |
| A-04 | Near-real-time replay can be treated as an integration test and not as an operational control-room service. |

#### Prerequisites

| ID | Prerequisite |
|---|---|
| PRE-01 | Authorised access to selected Statnett PMU data in the R&D platform. |
| PRE-02 | Ingestion and quality-control pipeline for historical and replayed PMU streams. |
| PRE-03 | Validated versions of the oscillation-detection and voltage-stability algorithms. |
| PRE-04 | Authentication and role-based access to the WAMPAC (RNDP) platform. |
| PRE-05 | Agreed event labels or expert-review process for performance evaluation. |

## 3. TECHNICAL DETAILS

### 3.1 Actors

| Actor ID | Actor Name | Actor Type | Description / Responsibility |
|---|---|---|---|
| ACT-01 | Statnett (STAT) | System Operator | Hosts the Norwegian demonstrator and R&D cloud platform; provides PMU data, grid context and operational expertise. |
| ACT-02 | SINTEF | Research organisation | Develops open-source WAMPAC algorithms, including methods for inter-area oscillation analysis, congestion management contributing to their integration and validation. |
| ACT-03 | NTNU | University / research organisation | Develops open-source WAMPAC algorithms for voltage stability, flexibility activation and congestion management providing the smart-grid laboratory and control-room replica used for testing and validation. |
| ACT-04 | RISE | Research organisation | Contributes to the development and validation of the open-source WAMPAC algorithms for the Norwegian demonstration. Develops open-source WAMPAC algorithms, including methods for congestion management and flexibility activation. |
| ACT-05 | AUTICON | Technology provider / system integrator | Deploys the WAMPAC system, supports HMIs between Statnett cloud-based solutions and third parties, and integrates the open-source algorithms into Statnett’s R&D platform. |
| ACT-06 | ONTO | Technology provider | Develops the knowledge-graph technology and the LLM-based human-machine interface for the WAMPAC platform. |
| ACT-07 | Statkraft (STKR) | Producer | Follows the demonstration activities and provides industry specifications and user perspectives regarding the management of renewable-energy flexibility. |
| ACT-08 | Cloud-based WAMPAC platform - Statnett RND | Logical actor | Central integration and analytics environment hosted on Statnett’s R&D cloud platform. It receives synchrophasor data, executes real-time analytics and supports monitoring, event detection, decision support and selected protection/control functions. |
| ACT-09 | Open-source WAMPAC algorithm suite | Logical actor | Processes synchrophasor data to detect inter-area oscillations, assess voltage stability, support congestion management and flexibility activation, and evaluate backup-protection functions. |
| ACT-10 | Phasor Measurement Unit (PMU) | Device | Provides high-resolution, time-synchronised electrical measurements from selected grid nodes for wide-area monitoring and analysis. |
| ACT-11 | Phasor Data Concentrator (PDC) | Logical actor | Collects and concentrates PMU data streams for communication to the WAMPAC platform. |
| ACT-12 | HIL test environment | Logical actor | Generates realistic grid disturbances and supports hardware-in-the-loop validation of WAMPAC monitoring, protection and control functions before or alongside operational demonstrations. |
| ACT-13 | p-SWAMP | Logical actor | p-SWAMP is part of the Norwegian demo infrastructure, as a common information system for stability monitoring and Control Room applications in the Nordic transmission grid, focusing on Sweden and Norway. |

### 3.2 Applicable Standards & External References

| Ref. ID | Reference | Type | Relevance / Link |
|---|---|---|---|
| STD-01 | IEEE C37.118.2 and relevant PMU data conventions |  | Applicable where synchrophasor-derived operating snapshots or validation measurements are used; supports timestamped channels, measurement units, quality indicators and source traceability. |
| STD-02 | IEC 61970 / IEC 61968 CIM and ENTSO-E CGMES profiles | Information model / interoperability | Supports consistent exchange and identification of network models, topology, equipment parameters, and model versions between repositories and RNDP modules. |
| STD-03 | HTTPS/TLS and authenticated APIs | Security and interface specification | Secure transport and controlled access to cloud services and interfaces. |

## 4. STEP-BY-STEP ANALYSIS OF USE CASE

### 4.1 Scenario Overview - 3 scenarios

| Scenario ID | Scenario Name | Description | Primary Actor | Trigger | Precondition | Postcondition |
|---|---|---|---|---|---|---|
| SCN-01 | Historical-data validation | Run algorithms over selected historical PMU periods and compare results with known or expert-reviewed events. | ACT-02 - SINTEF | Validation process starts. | Data, mappings and algorithm version are available. | Performance results and reviewed event outputs are stored. |
| SCN-02 | Synthetic event injection | Replay virtual PMU-like data containing a controlled oscillation or voltage-stability condition. | ACT-08 - Cloud-based WAMPAC platform - Statnett RND | Test event is configured. | Synthetic stream and scenario description are available. | Expected event is detected and displayed. |
| SCN-03 | Near-real-time replay | Replay delayed PMU data as live to test continuous ingestion and notification. | ACT-01 - Statnett (STAT) | Replay service starts. | Authentication and streaming interface are operational. | Continuous analytics and alarms are demonstrated. |

### 4.2 Scenario Steps

| Step | Scenario | Activity | Description | Producer | Receiver | Info ID(s) |
|---|---|---|---|---|---|---|
| STEP-01 | SCN-01 | Select validation period | Choose historical periods, channels and grid context for analysis. | ACT-01 - Statnett (STAT) | ACT-02 - SINTEF; ACT-03 - NTNU; ACT-08 - Cloud-based WAMPAC platform - Statnett RND | INFO-01, INFO-02 |
| STEP-02 | SCN-01 | Ingest and quality-check data | Load PMU streams, check completeness, time alignment and channel mappings. | ACT-11 - Phasor Data Concentrator (PDC) | ACT-08 - Cloud-based WAMPAC platform - Statnett RND | INFO-01, INFO-02, INFO-03 |
| STEP-03 | SCN-01 | Execute analytics | Estimate oscillatory modes and voltage-stability indicators. | ACT-09 - Open-source WAMPAC algorithm suite | ACT-08 - Cloud-based WAMPAC platform - Statnett RND | INFO-04 |
| STEP-04 | SCN-01 | Review detection result | Compare output with labels, engineering judgement and relevant grid context. | ACT-02 - SINTEF; ACT-01 - Statnett (STAT); ACT-04-RISE,ACT-06- ONTO, ACT-03-NTNU | ACT-08 - Cloud-based WAMPAC platform - Statnett RND | INFO-05 |
| STEP-05 | SCN-02 | Inject controlled event | Publish synthetic PMU-like measurements for the configured scenario. | ACT-12 - HIL test environment | ACT-08 - Cloud-based WAMPAC platform - Statnett RND | INFO-06 |
| STEP-06 | SCN-02 | Notify operator | Display alarm, event classification, affected channels and supporting indicators. | ACT-08 - Cloud-based WAMPAC platform - Statnett RND | ACT-01 - Statnett (STAT) | INFO-07 |
| STEP-07 | SCN-03 | Replay delayed stream | Deliver delayed measurements continuously as if live. | ACT-12 - HIL test environment | ACT-08 - Cloud-based WAMPAC platform - Statnett RND | INFO-08 |
| STEP-08 | SCN-03 | Store traceable result | Store input references, algorithm version, result and review status. | ACT-08 - Cloud-based WAMPAC platform - Statnett RND | ACT-01 - Statnett (STAT) | INFO-09 |

## 5. INFORMATION EXCHANGED

| Information ID | Name | Description | Related Step(s) |
|---|---|---|---|
| INFO-01 | PMU time-series data | Voltage and current phasors, frequency, rate of change of frequency and related time-synchronised measurement channels, including timestamps and quality flags where available. | STEP-01, STEP-02 |
| INFO-02 | Grid context | Grid objects, topology, operating condition and measurement-to-component mappings. | STEP-01, STEP-02 |
| INFO-03 | Data-quality report | Missing data, timestamp issues, bad values and channel-quality status. | STEP-02 |
| INFO-04 | Analytic indicators | Mode frequency, damping, amplitude, ROCOF, voltage-stability indicators and confidence levels. | STEP-03 |
| INFO-05 | Validation result | Detection outcome, reviewer decision and performance metrics. | STEP-04 |
| INFO-06 | Synthetic event stream | PMU-like data and scenario parameters for controlled event injection. | STEP-05 |
| INFO-07 | Operator alarm | Event type, timestamp, severity, affected channels or area, and supporting evidence. | STEP-06 |
| INFO-08 | Replay stream | Delayed historical PMU data delivered continuously through the streaming interface as if live. | STEP-07 |
| INFO-09 | Provenance record | Source dataset, grid and channel mappings, algorithm and configuration versions, result, and review status. | STEP-08 |
