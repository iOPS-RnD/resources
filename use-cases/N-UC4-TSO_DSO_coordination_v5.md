# UC-NO-04 — TSO/DSO coordination using a replicated DSO

## 1. DESCRIPTION OF THE USE CASE

### 1.1 Use Case Identification

**Use Case ID:** UC-NO-04

**Use Case Name:** TSO/DSO coordination using a replicated DSO

**Tool Name:**

Cloud-based WAMPAC coordination functions with replicated DSO communication streams and CIM/OpenModel-based interoperability.

**Project / Demonstrator:** INNO4GRID – DT2: Implementation of a WAMPAC system applied to T&D systems in Norway.

**Country / Demonstration Area:**

Norway – selected transmission-grid areas, with the distribution-system side represented through replicated or simulated communication streams.

**Area / Domain(s) / Zone(s):**

Area: electrical energy system.  
Domains: transmission and distribution. Zones: process, station, operation and enterprise. Functions: cross-boundary monitoring, semantic mapping, information exchange, coordinated voltage-control assessment and operator decision support.

### 1.2 Version Management

**Version No.:** 1.1

**Date:** 2026-11-17

**Author(s):** Statnett / Norwegian demonstrator partners

**Approval Status:** Initial draft for partner review

### 1.3 Scope and Objectives

**Scope:**

This use case specifies TSO-DSO information exchange, coordinated operational assessment and simulated flexibility activation when no DSO partner is directly connected to the Norwegian demonstrator. The DSO role, including its access to distribution-connected flexibility resources, is replicated using simulation, or synthetic data streams. The use case validates data interfaces, semantic mappings, time alignment, provenance, coordination logic and the end-to-end request, activation, monitoring and verification workflow. It does not incorporate operational integration with an actual DSO or automatic field control.

**Objective(s):**

1. Define the minimum DSO information required for selected TSO-DSO coordination situations.  
2. Exchange TSO and replicated DSO measurements, events, operational limits, network context and flexibility capability through interoperable interfaces.  
3. Map transmission and distribution data to consistent grid and measurement semantics.  
4. Detect coordination needs and assess voltage, congestion, flexibility or disturbance conditions near the TSO-DSO interface.  
5. Request and simulate DSO flexibility activation, including acknowledgement, dispatch, monitoring and verification.  
6. Demonstrate a reusable and traceable interface pattern that can later be connected to a real DSO endpoint.

**Related Business Case(s):**

BUC-03: Provide wide-area T&D situational awareness for grid stability.  
BUC-04: Detect and mitigate emerging grid-security and stability disturbances.

**Problem / Expected Added Value:**

Distributed generation, storage and flexible demand increasingly influence transmission-system security, while TSO and DSO decisions can affect each other across the interface. Without consistent models, operating limits and activation workflows, coordination may be delayed or based on incomplete information. The replicated-DSO setup allows INNO4GRID and p-SWAMP to validate the technical workflow, common semantics, operator decision support and DSO flexibility activation before a real DSO connection is available.

### 1.4 Narrative of the Use Case

**Short Description:**

A replicated DSO publishes simulated measurements, topology, constraints and available flexibility. The RNDP/WAMPAC platform combines this with TSO data, detects a cross-boundary need and supports an operator decision. When flexibility is selected, the TSO sends a simulated activation request to the replicated DSO, which dispatches an eligible resource, returns monitoring data and confirms the resulting grid impact. The complete coordination and activation chain is stored for KPI evaluation.

**Complete Description:**

The use case begins when a predefined coordination scenario is initiated. A replicated DSO data stream produces distribution-side measurements, topology status, operating limits, flexibility availability and event information. Every message is labelled as simulated and includes source, timestamp, scenario, quality and version metadata. The OpenModel/CIM-oriented metadata service maps DSO objects, measurements and flexibility resources to common identifiers and the relevant transmission-distribution boundary. The RNDP platform retrieves time-aligned TSO PMU or SCADA-derived values and creates a combined T&D view. Coordination analytics assess whether additional information, reactive-power or voltage-control coordination, congestion relief or another preventive action is required. If flexibility activation is recommended, the control-room operator sends an activation request specifying the service, location, direction, requested active/reactive power, start time, duration, ramp limits and response deadline. The replicated DSO validates the request against local constraints, accepts or rejects it, and, when accepted, dispatches a simulated flexibility resource. Activation status and monitoring values are returned to RNDP, which evaluates delivery and the effect on the TSO-DSO boundary condition. The complete exchange, mappings, timestamps, activation outcome and KPI evidence are stored. The workflow remains advisory and simulated; no automatic field control or live DSO dispatch is performed.

### 1.5 Key Performance Indicators (KPI)

| KPI ID | KPI Name | Description | Related Objective |
|---|---|---|---|
| KPI#2.8 / UC4-KPI-01 | Scalability and replicability ratio | Assess the WAMPAC solution and replicated DSO coordination workflow against the Norwegian-demo scalability and replicability framework. (Grant Agreement target: ratio > 0.85/1). | Objectives 1, 2, 3 and 6 |
| UC4-KPI-02 | Metadata completeness | Share of valid coordination messages containing all mandatory metadata fields: source, timestamp, scenario/context, data quality/status, operational/simulation status, and version/provenance. Target: 100%. | Objectives 2, 3 and 5 |
| KPI#2.7 / UC4-KPI-03 | TSO-DSO coordination and flexibility activation performance | Measure successful, timely and traceable processing of coordination and flexibility-activation messages. Report data-exchange reliability, activation acknowledgement, simulated delivery against the requested setpoint or envelope, response time and expert-assessed grid impact. Target for TSO-DSO data exchange reliability: > 90% during stress-test simulations. Activation-specific thresholds are to be agreed during validation planning. | Objectives 4-6 |

### 1.6 Use Case Conditions

#### Assumptions

| ID | Assumption |
|---|---|
| A-01 | A representative DSO network state, flexibility portfolio and communication behaviour can be simulated without a live DSO connection. |
| A-02 | Replicated DSO datasets contain no unauthorised operationally sensitive third-party data. |
| A-03 | Common asset, boundary, measurement and flexibility-resource mappings can be established for the selected scenarios. |
| A-04 | Users can clearly distinguish replicated DSO data and simulated activations from operational TSO information in the HMI and audit trail. |

#### Prerequisites

| ID | Prerequisite |
|---|---|
| PRE-01 | Defined coordination scenarios, mandatory DSO information elements and flexibility activation parameters. |
| PRE-02 | Replicated DSO data stream and simulated flexibility-resource model. |
| PRE-03 | CIM/OpenModel-aligned mappings and stable identifiers for relevant TSO, DSO and boundary objects. |
| PRE-04 | Secure authenticated interfaces to RNDP/WAMPAC services. |
| PRE-05 | Agreed provenance, simulation labelling, activation acknowledgement and verification rules. |

## 3. TECHNICAL DETAILS

### 3.1 Actors

| Actor ID | Actor Name | Actor Type | Description / Responsibility |
|---|---|---|---|
| ACT-01 | Statnett (STAT) | System Operator / TSO | Defines coordination scenarios, provides TSO data and grid context, reviews coordinated assessments and leads demonstrator validation. |
| ACT-02 | SINTEF | Research organisation | Implements and integrates WAMPAC algorithms and services in RNDP and supports laboratory and end-to-end validation, including implementation of algorithms developed by NTNU. |
| ACT-03 | NTNU | University / research organisation | Develops and adapts WAMPAC algorithms, particularly voltage-stability methods for TSO-DSO applications, and supports smart-grid laboratory, control-room replica and simulation/HIL validation. |
| ACT-04 | RISE | Research organisation | Develops and validates preventive and corrective adaptive-control methods and smart system protection schemes, contributing simulation expertise and technical validation in coordination with NTNU and SINTEF. |
| ACT-05 | AUTICON | Technology provider / system integrator | Deploys interfaces and integrates replicated DSO streams and coordination services with RNDP. |
| ACT-06 | ONTO | Technology provider | Supports knowledge-graph services, semantic mappings and explainable operator interaction. |
| ACT-07 | Statkraft (STKR) | Producer | Provides the perspective of generation and flexibility resources whose operation may affect TSO–DSO coordination. |
| ACT-08 | Cloud-based WAMPAC platform - Statnett RND | Logical actor | Ingests TSO and replicated DSO data, validates and time-aligns inputs, executes coordination analytics, presents results and stores evidence. |
| ACT-09 | Replicated DSO actor | Logical actor / simulated organisation | Represents DSO operational behaviour; produces and receives simulated measurements, constraints and coordination messages. |
| ACT-10 | Replicated DSO data stream generator | Logical actor | Generates or replays distribution network state, measurements, events, operating ranges and flexibility information. |
| ACT-11 | CIM/OpenModel metadata service | Logical actor | Maps TSO, DSO and boundary objects to common identifiers, semantics and model versions. |
| ACT-12 | TSO data source | Logical actor | Provides PMU, SCADA-derived or model-based transmission measurements, topology and operating context. |
| ACT-13 | Control-room operator | Human role | Reviews the combined T&D view, assesses coordination needs and approves or rejects proposed messages or actions. |
| ACT-14 | Replicated DSO operator | Simulated role | Reviews the DSO-side request, validates local feasibility and accepts, rejects or modifies the simulated flexibility activation. |
| ACT-15 | Replicated flexibility resource | Logical actor | Represents controllable demand, generation, storage or reactive-power capability that can be dispatched within a defined operating envelope (simulated DER portfolio). |
| ACT-16 | Flexibility activation service | Logical actor | Validates activation parameters, applies the simulated setpoint or operating envelope, tracks activation status and produces monitoring evidence. |

### 3.2 Applicable Standards & External References

| Ref. ID | Reference | Type | Relevance / Link |
|---|---|---|---|
| STD-01 | IEC 61970 / IEC 61968 CIM and ENTSO-E CGMES profiles | Information model / interoperability | Common identification and exchange of transmission, distribution and boundary-network models, topology, equipment and operating context. |
| STD-02 | IEEE C37.118.2 and relevant PMU data conventions | Measurement-data interface | Timestamped transmission measurements, units, quality indicators and source traceability where PMU streams are used. |
| STD-03 | IEC 61850 where applicable | Substation information model / interface | Candidate mapping for distribution or substation measurements, status information and control-related semantics. |
| STD-04 | HTTPS/TLS, authenticated APIs and Kafka-compatible streaming interfaces | Security / transport | Secure controlled exchange of messages and event streams between replicated DSO services and RNDP. |

## 4. STEP-BY-STEP ANALYSIS OF USE CASE

### 4.1 Scenario Overview - 3 scenarios

| Scenario ID | Scenario Name | Description | Primary Actor | Trigger | Precondition | Postcondition |
|---|---|---|---|---|---|---|
| SCN-01 | Prepare and publish replicated DSO state | Generate, label, validate and map simulated DSO measurements, topology, operating limits and event information. | ACT-09 Replicated DSO actor | A coordination scenario is initiated. | Data stream generator, mappings, interfaces and scenario definition are available. | A validated and traceable replicated DSO information package is available within RNDP. |
| SCN-02 | Detect and assess cross-boundary coordination need | Combine TSO and replicated DSO information and assess a voltage, congestion or disturbance condition at the TSO–DSO boundary. | ACT-08 WAMPAC platform | Relevant TSO or replicated DSO data changes or an event is injected. | Both data sources are time-aligned and mapped to a common boundary context. | A coordination event and affected interface are identified initiating an action if required. |
| SCN-03 | Exchange and validate coordinated response | The operator reviews the combined assessment and sends an information request, operating-envelope proposal or recommended action through the replicated DSO interface. | ACT-13 Control-room operator | A coordination event is confirmed. | A reviewed assessment and a defined recipient/workflow are available. | A simulated DSO response and complete audit/KPI record are stored. |
| SCN-04 | Activate and verify DSO flexibility | Issue a simulated flexibility request to the replicated DSO, dispatch an eligible resource, monitor delivery and assess the effect on the TSO-DSO boundary condition. | ACT-13 Control-room operator | The coordinated assessment identifies a need that can be addressed by distribution-connected flexibility. | A feasible flexibility capability and activation envelope are available, and the operator has approved the request. | The simulated activation is acknowledged, executed and verified, with monitoring and KPI evidence stored. |

### 4.2 Scenario Steps

| Step | Scenario | Activity | Description | Producer | Receiver | Info ID(s) |
|---|---|---|---|---|---|---|
| STEP-01 | SCN-01 | Configure coordination scenario | Statnett selects the TSO–DSO boundary, operating condition, injected event, required DSO information, validation criteria and expected outputs. | ACT-01 Statnett | ACT-08 WAMPAC platform | INFO-01 |
| STEP-02 | SCN-01 | Generate replicated DSO state | The replicated DSO data stream generator creates distribution measurements, topology/status, limits, operating limits and event information. | ACT-10 Replicated DSO data generator | ACT-09 Replicated DSO actor | INFO-02 |
| STEP-03 | SCN-01 | Validate and map DSO information | The metadata service checks that the required information is present and maps DSO assets, measurements and the TSO-DSO boundary point to identifiers that can be consistently understood by both systems. | ACT-11 CIM/OpenModel metadata service | ACT-08 WAMPAC platform | INFO-02, INFO-03 |
| STEP-04 | SCN-01 | Apply simulation and provenance labels | The message is marked as replicated/simulated and enriched with scenario, source, quality, timestamp and version metadata. | ACT-11 CIM/OpenModel metadata service | ACT-08 WAMPAC platform | INFO-04 |
| STEP-05 | SCN-02 | Retrieve TSO state and context | The TSO data source provides time-aligned transmission measurements, topology, limits and relevant interface values. | ACT-12 TSO data source | ACT-08 WAMPAC platform | INFO-05 |
| STEP-06 | SCN-02 | Create combined T&D view | RNDP aligns TSO and DSO timestamps and assembles the common boundary state and network context. | ACT-08 WAMPAC platform | ACT-08 WAMPAC platform | INFO-06 |
| STEP-07 | SCN-02 | Assess coordination condition | Coordination analytics evaluate voltage, loading, security margins, operating limits and the effect of candidate TSO/DSO actions. | ACT-08 WAMPAC platform | ACT-13 Control-room operator | INFO-07 |
| STEP-08 | SCN-02 | Identify information gap or coordination need | The platform identifies the affected interface, severity, missing information and whether coordinated action or further analysis is needed. | ACT-08 WAMPAC platform | ACT-13 Control-room operator | INFO-08 |
| STEP-09 | SCN-03 | Review coordinated assessment | The operator reviews the evidence, traceability, constraints and expected effects. | ACT-13 Control-room operator | ACT-08 WAMPAC platform | INFO-09 |
| STEP-10 | SCN-03 | Send coordination message | The operator/platform sends an information request, operating-envelope proposal or recommended action to the replicated DSO. | ACT-13 Control-room operator / ACT-08 WAMPAC platform | ACT-09 Replicated DSO actor | INFO-10 |
| STEP-11 | SCN-03 | Return simulated DSO response | The replicated DSO acknowledges the message and returns acceptance, rejection, requested data or a revised constraint/operating envelope. | ACT-09 Replicated DSO actor | ACT-08 WAMPAC platform | INFO-11 |
| STEP-12 | SCN-03 | Store KPI and reproducibility evidence | RNDP stores messages, mappings, timestamps, model/data/software versions, processing times, operator outcome and KPI values. | ACT-08 WAMPAC platform | ACT-01 Statnett | INFO-12 |
| STEP-13 | SCN-04 | Prepare activation request | RNDP converts the approved coordination need into an activation request specifying service type, location, direction, requested active/reactive power, start time, duration, ramp limits, response deadline and simulation status. | ACT-08 WAMPAC platform | ACT-13 Control-room operator | INFO-13 |
| STEP-14 | SCN-04 | Send simulated flexibility activation request | The operator reviews the request and sends the approved activation message to the replicated DSO. | ACT-13 Control-room operator | ACT-09 Replicated DSO actor | INFO-13 |
| STEP-15 | SCN-04 | Accept, reject or modify activation | The replicated DSO checks local network limits, resource availability and operating envelope, then acknowledges, rejects or proposes a modified activation. | ACT-14 Replicated DSO operator | ACT-08 WAMPAC platform | INFO-14 |
| STEP-16 | SCN-04 | Execute simulated activation | For an accepted request, the flexibility activation service dispatches the simulated flexibility resource according to the agreed setpoint or operating envelope. | ACT-16 Flexibility activation service | ACT-15 Replicated flexibility resource | INFO-15 |
| STEP-17 | SCN-04 | Return activation monitoring data | The simulated resource returns activation status, measured active/reactive power, baseline, setpoint, timestamp, quality and limiting conditions. | ACT-15 Replicated flexibility resource | ACT-08 WAMPAC platform | INFO-16 |
| STEP-18 | SCN-04 | Evaluate activation outcome | RNDP compares requested and delivered flexibility, checks response time and evaluates the resulting voltage, loading or stability effect at the TSO-DSO boundary. Results are stored in the audit and KPI record. | ACT-08 WAMPAC platform | ACT-01 Statnett | INFO-17, INFO-18 |

## 5. INFORMATION EXCHANGED

| Information ID | Name | Description | Related Step(s) |
|---|---|---|---|
| INFO-01 | Coordination scenario definition | Boundary scope, operating condition, injected event, required information, validation criteria and expected outcome. | STEP-01 |
| INFO-02 | Replicated DSO state package | Simulated distribution measurements, topology/status, limits, operating envelope, flexibility capability and event information. | STEP-02, STEP-03 |
| INFO-03 | TSO–DSO boundary and semantic mapping | Common identifiers and mappings for TSO, DSO and boundary objects, measurements, units and model versions. | STEP-03 |
| INFO-04 | Simulation and provenance metadata | Simulation flag, source, scenario ID, timestamp, quality, dataset version and generator/software version. | STEP-04 |
| INFO-05 | TSO operating state and context | Time-aligned PMU or SCADA-derived measurements, topology, limits, flows, voltages and relevant interface values. | STEP-05 |
| INFO-06 | Combined TSO–DSO view | Time-aligned transmission and replicated distribution state associated with a common boundary and grid context. | STEP-06 |
| INFO-07 | Coordination assessment result | Voltage/loading/security margins, operating-envelope status, candidate actions and potential effects. | STEP-07 |
| INFO-08 | Coordination event | Affected interface, condition, severity, information gap and required coordination workflow. | STEP-08 |
| INFO-09 | Operator review record | Assessment comments, limitations, evidence reviewed and accepted/rejected/returned status. | STEP-09 |
| INFO-10 | Coordination message | Information request, operating-envelope proposal, voltage/reactive-power coordination request or recommended preventive action. | STEP-10 |
| INFO-11 | Replicated DSO response | Acknowledgement, acceptance/rejection, requested data, revised limits or simulated action result. | STEP-11 |
| INFO-12 | Audit, KPI and reproducibility record | Complete exchange trail, processing times, KPI values and model/data/software provenance. | STEP-12 |
| INFO-13 | Flexibility activation request | Service type, boundary or location, direction, requested active/reactive power, start time, duration, ramp limits, response deadline, scenario ID and simulation status. | STEP-13, STEP-14 |
| INFO-14 | DSO activation acknowledgement | Acceptance, rejection or modified offer, including feasible quantity, applicable operating envelope, reason code and expected activation time. | STEP-15 |
| INFO-15 | Flexibility dispatch instruction | Simulated resource identifier, active/reactive-power setpoint or envelope, activation start, duration, ramp rate and control mode. | STEP-16 |
| INFO-16 | Flexibility activation monitoring data | Activation status, baseline, setpoint, measured active/reactive power, delivered flexibility, timestamp, quality and limiting conditions. | STEP-17 |
| INFO-17 | Flexibility delivery verification | Requested versus delivered flexibility, response time, tracking error, completeness, acceptance status and any non-delivery reason. | STEP-18 |
| INFO-18 | Post-activation TSO-DSO assessment | Updated boundary voltages, flows, loading or stability indicators, predicted versus observed effect, operator conclusion and follow-up recommendation. | STEP-18 |
