# UC-NO-02 — Real -time Security constrained optimal power flow

## 1. DESCRIPTION OF THE USE CASE

### 1.1 Use Case Identification

**Use Case ID:** UC-NO-02

**Use Case Name:** Real -time Security constrained optimal power flow

**Tool Name:**

Security-Constrained Optimal Power Flow (SCOPF) decision-support module integrated with the cloud-based WAMPAC/R&D platform (RNDP).

**Project / Demonstrator:** INNO4GRID – DT2: Implementation of a WAMPAC system applied to T&D systems in Norway.

**Country / Demonstration Area:** Norway – selected transmission-grid areas and representative historical, synthetic and simulation-based operating cases.

**Area / Domain(s) / Zone(s):**

Area: electrical energy system.  
Domains: transmission-system operation, operational planning and TSO–DSO coordination where relevant.  
Zones: field/process data sources, operation/control-centre functions and cloud R&D platform.

### 1.2 Version Management

**Version No.:** 1

**Date:** 2026-11-11

**Author(s):** Statnett / Norwegian demonstrator partners

**Approval Status:** Initial draft for partner review

### 1.3 Scope and Objectives

**Scope:**

This use case specifies the preparation, execution and validation of security-constrained optimal power flow for selected Norwegian transmission-grid operating conditions.  
The SCOPF evaluates the base-case system and an agreed N-1 contingency set, detects thermal and voltage-limit violations, and identifies feasible preventive or corrective actions while respecting network, generation, voltage, reactive-power and controllability constraints.  
Initial validation is performed with versioned offline models and historical or synthetic operating snapshots.  
The implementation is designed for integration with the p-SWAMP/RNDP microservice environment and later near-real-time operator decision support.

**Objective(s):**

1. Establish feasible operating points that satisfy power-balance, equipment and operational-security constraints.  
2. Detect and quantify thermal, voltage and other modelled violations in the base-case network and under agreed N-1 contingencies.  
3. Optimise and rank technically feasible preventive or corrective actions, including active-power redispatch, reactive-power control, transformer tap changes, topology actions and represented flexibility (if applicable).  
4. Provide operators with recommendations, binding constraints, solver status and traceable input/model versions.  
5. Demonstrate interoperable deployment, reproducibility and scalability in the Norwegian DT2 WAMPAC environment.

**Related Business Case(s):**

BUC-03: Provide wide-area T&D situational awareness for grid stability.  
BUC-04: Detect and mitigate emerging grid-security and stability disturbances.

**Problem / Expected Added Value:**

Increasing renewable generation, changing power-flow patterns and constrained grid capacity create more operating situations in which security constraints and available control resources must be assessed jointly.  
Sequential manual studies may be too slow or may overlook interactions between contingencies and remedial actions.  
The SCOPF module provides a repeatable method to screen operating states, identify binding constraints, compare feasible actions and support secure and efficient use of the existing grid.  
It also provides structured inputs and outputs for p-SWAMP HMI, alarm, contingency-management and preventive/mitigating-action functions.

### 1.4 Narrative of the Use Case

**Short Description:**

An operator or planning engineer selects a versioned grid model, operating snapshot(s), objective and contingency set.  
The RNDP platform validates the inputs and invokes the SCOPF module.  
The module solves the intact case, evaluates the agreed N-1 security constraints, optimises feasible control actions and returns recommended setpoints or actions, remaining margins, binding constraints and diagnostics.  
Results are reviewed in the HMI and can be replayed or validated in simulation/HIL before any operational use.

**Complete Description:**

The use case begins when Statnett defines the study scope and selects a network-model version, topology, operating snapshot(s) or forecast, equipment limits, contingency list, available control resources and optimisation objective.  
The RNDP platform retrieves and harmonises these inputs, performs completeness and consistency checks and records the dataset versions used.  
The SCOPF module first solves and validates the base case network operating state.  
It then evaluates the agreed N-1 contingencies and formulates an optimisation problem that represents power balance, network equations, equipment ratings, voltage limits, generator bounds, and any relevant control costs or priorities.  
Depending on the selected scope, candidate actions can include active-power redispatch, reactive-power adjustments, transformer tap changes, topology changes and activation of represented flexibility (if applicable).  
The module returns a feasible recommended operating point (if applicable), together with the objective value, recommended actions, expected impact, remaining security margins, binding constraints, contingency status, solver status and model/input traceability.  
The platform presents these results through the HMI and stores them for comparison and reproducibility. The operator remains responsible for assessment and approval. For demonstrator validation, selected cases are replayed or tested in simulation/HIL and compared with agreed acceptance criteria; no automatic operational control is performed by this use case.

### 1.5 Key Performance Indicators (KPI)

| KPI ID | KPI Name | Description | Related Objective |
|---|---|---|---|
| KPI#2.6 / UC2-KPI-01 | Secure recommendation and alarm coverage | For each agreed contingency-validation case, the SCOPF shall identify all modelled critical thermal/voltage violations and publish the corresponding status. <br>UC-level target: 100% of critical modelled violations detected in valid agreed cases. | Objectives 1–4 |
| UC2-KPI-02 | Feasible secure-solution success rate | Percentage of valid agreed test cases for which the SCOPF converges and returns a solution satisfying all modelled base case and contingency constraints. <br>Proposed target: ≥90%; infeasible cases shall return diagnostics. | Objectives 1–3 |
| UC2-KPI-03 | Calculation time and computational scalability | Elapsed time from validated input availability to published SCOPF result, reported with model size, number of contingencies and solver configuration. <br>The result supports the DT2 scalability/replicability assessment in KPI#2.8; | Objectives 1, 4 and 5 |
| KPI#2.8 / UC2-KPI-04 | Replicability and operational benefit | Demonstrate repeatable deployment and execution across the agreed DT2 test configurations and quantify improvement against a defined baseline, such as reduced violations, losses, redispatch cost or control effort. Contribution shall be documented for the DT2 scalability/replicability ratio target. | Objectives 3–5 |

### 1.6 Use Case Conditions

#### Assumptions

| ID | Assumption |
|---|---|
| A-01 | The selected network models, topology and equipment parameters are sufficiently complete and validated for power-flow and contingency analysis. |
| A-02 | Operational limits and contingency definitions reflect the agreed demonstrator scope and study purpose. |
| A-03 | The available control variables and flexibility resources (if applicable) are represented with technically meaningful bounds and costs or priorities where required. |
| A-04 | The SCOPF result is advisory and is reviewed by qualified personnel before further or future use. |

#### Prerequisites

| ID | Prerequisite |
|---|---|
| PRE-01 | An approved network model, operating snapshot(s) and topology are available in supported formats. |
| PRE-02 | Thermal, voltage, generation, transformer and other relevant operational limits are well defined. |
| PRE-03 | The agreed contingency list and security criterion, such as N-1, are documented. |
| PRE-04 | The SCOPF solver, model mappings and validation test cases are configured and version controlled. |
| PRE-05 | Users have authenticated, role-based access to the RNDP and SCOPF results. |

## 3. TECHNICAL DETAILS

### 3.1 Actors

| Actor ID | Actor Name | Actor Type | Description / Responsibility |
|---|---|---|---|
| ACT-01 | Statnett (STAT) | System Operator | Defines the operational study scope, provides network and operating data, reviews SCOPF recommendations and leads demonstrator validation. |
| ACT-02 | SINTEF | Research organisation | Supports optimisation methods and validates SCOPF formulations, constraints and results. |
| ACT-03 | NTNU | University / research organisation | Supports algorithm validation and laboratory or simulation-based testing where applicable. |
| ACT-04 | RISE | Research organisation | Leads development of the tool, contributes to method assessment, interoperability and validation activities where assigned. |
| ACT-05 | AUTICON | Technology provider / system integrator | Supports deployment, interfaces and integration of the SCOPF module with the demonstrator platform. |
| ACT-06 | ONTO | Technology provider | Supports semantic grid-model context, knowledge-graph services and explainable user interaction where used. |
| ACT-07 | Statkraft (STKR) | Producer | Provides the perspective and specifications of generation or flexibility resources and their operational constraints where represented. |
| ACT-08 | Cloud-based WAMPAC platform - Statnett RND | Logical actor | Hosts input datasets and services, initiates SCOPF execution, stores results and presents recommendations to users. |
| ACT-09 | SCOPF module | Logical actor | Validates optimisation inputs, formulates and solves the security-constrained optimal power-flow problem and returns recommendations and diagnostics. |
| ACT-10 | Network-model repository | Logical actor | Provides versioned network models, topology, equipment parameters, limits and mappings. |
| ACT-11 | Operational-database source | Logical actor | Provides operating snapshots, forecasts, schedules and relevant measurement-derived values. |
| ACT-12 | Simulation / HIL environment | Logical actor | Generates controlled operating conditions and contingency cases for validation of SCOPF recommendations. |
| ACT-13 | p-SWAMP/NEWEPS | Logical actor | Provides stability and control-room relevant information where integration with the Norwegian demonstrator is included. |

### 3.2 Applicable Standards & External References

| Ref. ID | Reference | Type | Relevance / Link |
|---|---|---|---|
| STD-01 | IEC 61970 / IEC 61968 CIM and ENTSO-E CGMES profiles | Information model / interoperability | Supports consistent exchange and identification of network models, topology, equipment parameters, limits and model versions between repositories, platform services and the SCOPF module. |
| STD-02 | IEEE C37.118.2 and relevant PMU data conventions | Measurement-data interface | Applicable where synchrophasor-derived operating snapshots or validation measurements are used; supports timestamped channels, measurement units, quality indicators and source traceability. |

## 4. STEP-BY-STEP ANALYSIS OF USE CASE

### 4.1 Scenario Overview - 3 scenarios

| Scenario ID | Scenario Name | Description | Primary Actor | Trigger | Precondition | Postcondition |
|---|---|---|---|---|---|---|
| SCN-01 | Prepare and validate SCOPF study case | Statnett defines the study objective and selects versioned network, operational and contingency inputs. RNDP retrieves, maps and validates the data before execution. | ACT-01 Statnett | A new study request, scheduled validation run is initiated. | Approved model, data sources, limits, contingency set and user access are available. | A traceable and validated SCOPF input package is available or validation issues are reported if any. |
| SCN-02 | Execute base-case power system and N-1 security-constrained optimisation | The SCOPF module validates the base-case grid, evaluates the agreed contingency set and optimises feasible preventive or corrective actions subject to the modelled constraints. | ACT-09 SCOPF module | Validated input package is released for computation. | SCN-01 completed successfully and solver/configuration version is available. | A secure recommended solution, or an explicit infeasibility/failure diagnosis, is stored with run metadata. |
| SCN-03 | Review, explain and validate recommendations | RNDP publishes the result to the HMI. Statnett reviews actions, constraint margins and diagnostics; selected cases are replayed or validated in simulation/HIL and recorded against KPIs. | ACT-01 Statnett | SCOPF run is completed and results are available. | SCN-02 has produced a result package with traceability metadata. | Recommendation is accepted for demonstrator evidence, rejected with comments, or returned for revised inputs; KPI evidence is stored. |

### 4.2 Scenario Steps

| Step | Scenario | Activity | Description | Producer | Receiver | Info ID(s) |
|---|---|---|---|---|---|---|
| STEP-01 | SCN-01 | Problem definition | Statnett defines the purpose, grid area, operating horizon, security criterion, contingency set, available control resources, optimisation objective and required outputs. | ACT-01 Statnett | ACT-08 RNDP platform | INFO-01, INFO-05, INFO-06, INFO-07 |
| STEP-02 | SCN-01 | Network topology defined | The approved network-model repository provides the selected topology, equipment parameters, operational limits and model-version information to the RNDP platform. | ACT-10 Network-model repository | ACT-08 RNDP platform | INFO-02, INFO-03 |
| STEP-03 | SCN-01 | Operational data made available | The operational-database source provides the selected operating snapshot, forecasts or schedules, including timestamps, units, quality indicators, provenance and dataset version. | ACT-11 Operational-data source | ACT-08 RNDP platform | INFO-04 |
| STEP-04 | SCN-01 | SCOPF module established | RNDP checks completeness, identifiers, units, timestamps, topology consistency, limits and model-data compatibility. | ACT-08 RNDP platform | ACT-01 Statnett / ACT-09 SCOPF module | INFO-08, INFO-09 |
| STEP-05 | SCN-02 | Solving the base case grid | The SCOPF module solves the base-case power flow and identifies initial thermal, voltage or other modelled operational-limit violations. | ACT-09 SCOPF module | ACT-08 RNDP platform | INFO-10 |
| STEP-06 | SCN-02 | SCOPF solutions made available | The SCOPF module evaluates the agreed N-1 contingency set and records violated constraints, security margins and critical contingencies. | ACT-09 SCOPF module | ACT-08 RNDP platform | INFO-11 |
| STEP-07 | SCN-02 | Calculation of preventive or mitigation actions | The module combines the optimisation objective, network and security constraints and available (controllable) resources, then calculates feasible preventive or corrective actions. | ACT-09 SCOPF module | ACT-08 RNDP platform | INFO-06, INFO-07, INFO-09, INFO-12 |
| STEP-08 | SCN-02 | Recommended actions are made available for review | The SCOPF module and RNDP publish the recommended actions, expected effects, binding constraints, contingency status, objective value, solver status, diagnostics and execution metadata. | ACT-09 SCOPF module / ACT-08 RNDP platform | ACT-01 Statnett | INFO-12, INFO-13 |
| STEP-09 | SCN-03 | Evaluation of mitigation actions | Statnett assesses the technical plausibility, operational relevance and completeness of the recommendations. | ACT-01 Statnett | ACT-08 RNDP platform | INFO-14 |
| STEP-10 | SCN-03 | HIL verification (if applicable) | For selected cases (if applicable), RNDP transfers the initial state and recommended actions to the simulation/HIL environment, which applies the actions and returns resulting flows, voltages, security margins and event status. | ACT-08 RNDP platform / ACT-12 Simulation / HIL environment | ACT-08 RNDP platform | INFO-09, INFO-12, INFO-15 |
| STEP-11 | SCN-03 | HIL results evaluation (if applicable) | RNDP compares the simulated or HIL-observed effects with the SCOPF prediction and the agreed acceptance criteria, documenting deviations and limitations. | ACT-08 RNDP platform | ACT-01 Statnett | INFO-15, INFO-16 |
| STEP-12 | SCN-03 | Storing results including KPI values | RNDP stores KPI results, baseline comparisons, acceptance status, review outcome and the associated model, data, software and respective versions. | ACT-08 RNDP platform | ACT-01 Statnett | INFO-16 |

## 5. INFORMATION EXCHANGED

| Information ID | Name | Description | Related Step(s) |
|---|---|---|---|
| INFO-01 | SCOPF study request | Study identifier, grid area, operating horizon, selected objective, requested outputs, initiator and timestamp. | STEP-01 |
| INFO-02 | Versioned network model | CIM/CGMES-aligned or mapped network model containing topology, connectivity, equipment parameters and model identifiers/version. | STEP-02 |
| INFO-03 | Operational limits and mappings | Thermal ratings, voltage limits, transformer and generator bounds, controllability flags, etc. | STEP-02 |
| INFO-04 | Operating snapshot and forecast data | Timestamped active/reactive power, voltage and status values; schedules and forecasts where used; source, units, and data version. | STEP-03 |
| INFO-05 | Contingency set and security criterion | Agreed N-1 or other contingency definitions, monitored elements and acceptance/security criteria. | STEP-01 |
| INFO-06 | Control-resource definition | Available generators, reactive-power devices, transformer taps, topology actions and represented flexibility with bounds, ramp rates, priorities and costs where applicable. | STEP-01, STEP-07 |
| INFO-07 | Optimisation configuration | Objective function, penalty weights, solver settings, tolerances, time limit and algorithm/configuration version. | STEP-01, STEP-07 |
| INFO-08 | Input-validation report | Completeness, consistency, mapping, unit, timestamp, topology and limit checks with errors, warnings and required corrections. | STEP-04 |
| INFO-09 | Validated SCOPF input package | References to the approved model/data versions, contingency sets, controls and optimisation configuration(s) used for the run. | STEP-04, STEP-07, STEP-10 |
| INFO-10 | Base-case power-flow result | Convergence status, bus voltages, branch/transformer flows, losses, limit margins and initial violations. | STEP-05 |
| INFO-11 | Contingency assessment result | Per-contingency convergence and security status, violated constraints, overload/voltage magnitude, margins and criticality ranking. | STEP-06 |
| INFO-12 | SCOPF recommendation | Recommended setpoints/actions, before/after values, expected violation reduction, security margins, objective value and ranked alternatives where available. | STEP-07, STEP-08, STEP-10 |
| INFO-13 | Solver and execution report | Run identifier, timestamps, solver status, convergence/infeasibility diagnostics, execution time, model size, number of contingencies and software versions. | STEP-08 |
| INFO-14 | Operator review record | Review timestamp(s), assessment comments, identified limitations and accepted/rejected/returned records. | STEP-09 |
| INFO-15 | Simulation/HIL validation result if applicable | Applied recommendation, resulting voltages/flows/margins, detected events or alarms, deviations from expected effect and replay configuration. | STEP-10, STEP-11 |
| INFO-16 | KPI and reproducibility record | Calculated UC/DT2 KPI values, acceptance status and complete model/data/software provenance. | STEP-11, STEP-12 |
