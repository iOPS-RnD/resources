# Norwegian demo UCs: information items grouped by kind

Every information item from section 5 of `N-UC1` … `N-UC5`, with its original name and definition (copied verbatim), grouped into sections of similar items. Each item appears once. The identifier `UCx-INFOyy` combines the use case number and the item's `INFO-yy` id.

<!-- markdown-toc start - Don't edit this section. Run M-x markdown-toc-refresh-toc -->
**Table of Contents**

- [Norwegian demo UCs: information items grouped by kind](#norwegian-demo-ucs-information-items-grouped-by-kind)
    - [1. Scenario, study and run definition](#1-scenario-study-and-run-definition)
    - [2. Measurement streams](#2-measurement-streams)
    - [3. Grid model and semantic mapping](#3-grid-model-and-semantic-mapping)
    - [4. Operating state](#4-operating-state)
    - [5. Limits, constraints and expected behaviour](#5-limits-constraints-and-expected-behaviour)
    - [6. Control resources and flexibility](#6-control-resources-and-flexibility)
    - [7. Input validation and data quality](#7-input-validation-and-data-quality)
    - [8. Provenance and simulation metadata](#8-provenance-and-simulation-metadata)
    - [9. Events, alarms and assessment results](#9-events-alarms-and-assessment-results)
    - [10. Recommendations and coordination messages](#10-recommendations-and-coordination-messages)
    - [11. Review and authorisation](#11-review-and-authorisation)
    - [12. Controlled validation instructions](#12-controlled-validation-instructions)
    - [13. Validation outcomes](#13-validation-outcomes)
    - [14. KPI, audit and reproducibility records](#14-kpi-audit-and-reproducibility-records)

<!-- markdown-toc end -->


## 1. Scenario, study and run definition

What is to be run: scope, inputs selected, configuration and acceptance criteria.

- **UC2-INFO01** *SCOPF study request*: Study identifier, grid area, operating horizon, selected objective, requested outputs, initiator and timestamp.
- **UC2-INFO05** *Contingency set and security criterion*: Agreed N-1 or other contingency definitions, monitored elements and acceptance/security criteria.
- **UC2-INFO07** *Optimisation configuration*: Objective function, penalty weights, solver settings, tolerances, time limit and algorithm/configuration version.
- **UC4-INFO01** *Coordination scenario definition*: Boundary scope, operating condition, injected event, required information, validation criteria and expected outcome.
- **UC5-INFO01** *End-to-end demonstration request*: Scenario ID, purpose, scope, selected UC functions, expected outcome, acceptance criteria, initiator and timestamp.

## 2. Measurement streams

PMU time series and other input streams, whether live, replayed or synthetic.

- **UC1-INFO01** *PMU time-series data*: Voltage and current phasors, frequency, rate of change of frequency and related time-synchronised measurement channels, including timestamps and quality flags where available.
- **UC1-INFO06** *Synthetic event stream*: PMU-like data and scenario parameters for controlled event injection.
- **UC1-INFO08** *Replay stream*: Delayed historical PMU data delivered continuously through the streaming interface as if live.
- **UC3-INFO01** *PMU time-series data*: Time-synchronised voltage/current phasors, frequency, RoCoF and quality indicators used for event detection.
- **UC5-INFO03** *Scenario input streams and states*: PMU measurements, operating snapshots, network/protection status, model data and replicated DSO information with timestamps and quality.

## 3. Grid model and semantic mapping

Versioned network models and mappings of measurements and objects to common identifiers.

- **UC1-INFO02** *Grid context*: Grid objects, topology, operating condition and measurement-to-component mappings.
- **UC2-INFO02** *Versioned network model*: CIM/CGMES-aligned or mapped network model containing topology, connectivity, equipment parameters and model identifiers/version.
- **UC3-INFO03** *Grid and protection context*: Affected assets, topology/model version, protection-zone mapping, settings references and expected protection (primary/backup) behaviour.
- **UC4-INFO03** *TSO–DSO boundary and semantic mapping*: Common identifiers and mappings for TSO, DSO and boundary objects, measurements, units and model versions.
- **UC5-INFO05** *Common grid and provenance context*: Scenario, grid assets, model version, dataset source, simulation flag, service/software versions and common identifiers.

## 4. Operating state

Snapshots of the grid state: flows, voltages, switching and protection status.

- **UC2-INFO04** *Operating snapshot and forecast data*: Timestamped active/reactive power, voltage and status values; schedules and forecasts where used; source, units, and data version.
- **UC3-INFO02** *Protection event and CB status*: Relay event, trip flags, CB position, disturbance record reference or simulated protection indication.
- **UC4-INFO02** *Replicated DSO state package*: Simulated distribution measurements, topology/status, limits, operating envelope, flexibility capability and event information.
- **UC4-INFO05** *TSO operating state and context*: Time-aligned PMU or SCADA-derived measurements, topology, limits, flows, voltages and relevant interface values.
- **UC4-INFO06** *Combined TSO–DSO view*: Time-aligned transmission and replicated distribution state associated with a common boundary and grid context.

## 5. Limits, constraints and expected behaviour

Operational limits and the expected response of the system or protection.

- **UC2-INFO03** *Operational limits and mappings*: Thermal ratings, voltage limits, transformer and generator bounds, controllability flags, etc.
- **UC3-INFO05** *Expected protection response*: Expected clearing/isolation sequence, timing limits, blocking conditions and backup logic applicable to the event.

## 6. Control resources and flexibility

Resources that can be dispatched, and the DSO's answer on what is feasible.

- **UC2-INFO06** *Control-resource definition*: Available generators, reactive-power devices, transformer taps, topology actions and represented flexibility with bounds, ramp rates, priorities and costs where applicable.
- **UC4-INFO14** *DSO activation acknowledgement*: Acceptance, rejection or modified offer, including feasible quantity, applicable operating envelope, reason code and expected activation time.

## 7. Input validation and data quality

Checks of completeness, time alignment, identifiers, units and topology.

- **UC1-INFO03** *Data-quality report*: Missing data, timestamp issues, bad values and channel-quality status.
- **UC2-INFO08** *Input-validation report*: Completeness, consistency, mapping, unit, timestamp, topology and limit checks with errors, warnings and required corrections.
- **UC5-INFO04** *End-to-end input-validation report*: Data completeness, time alignment, mappings, topology/model consistency, access and interface status.

## 8. Provenance and simulation metadata

Where data, models and software versions came from, and whether data is simulated.

- **UC1-INFO09** *Provenance record*: Source dataset, grid and channel mappings, algorithm and configuration versions, result, and review status.
- **UC2-INFO09** *Validated SCOPF input package*: References to the approved model/data versions, contingency sets, controls and optimisation configuration(s) used for the run.
- **UC2-INFO13** *Solver and execution report*: Run identifier, timestamps, solver status, convergence/infeasibility diagnostics, execution time, model size, number of contingencies and software versions.
- **UC4-INFO04** *Simulation and provenance metadata*: Simulation flag, source, scenario ID, timestamp, quality, dataset version and generator/software version.
- **UC5-INFO02** *Integrated configuration baseline*: Workflow, security roles, model/mapping, algorithm and software/configuration versions.

## 9. Events, alarms and assessment results

Detected events, violations and the results of analysing them.

- **UC1-INFO04** *Analytic indicators*: Mode frequency, damping, amplitude, ROCOF, voltage-stability indicators and confidence levels.
- **UC1-INFO07** *Operator alarm*: Event type, timestamp, severity, affected channels or area, and supporting evidence.
- **UC2-INFO10** *Base-case power-flow result*: Convergence status, bus voltages, branch/transformer flows, losses, limit margins and initial violations.
- **UC2-INFO11** *Contingency assessment result*: Per-contingency convergence and security status, violated constraints, overload/voltage magnitude, margins and criticality ranking.
- **UC3-INFO04** *Disturbance classification*: Event type, location/zone estimate, severity, timestamp, etc.
- **UC3-INFO06** *Protection performance assessment*: Observed versus expected response, identified gaps, uncertainty and need for backup/corrective response.
- **UC4-INFO08** *Coordination event*: Affected interface, condition, severity, information gap and required coordination workflow.
- **UC5-INFO06** *Wide-area analytic result*: Oscillation modes, damping, voltage-stability indicators, affected area and analytic diagnostics.
- **UC5-INFO07** *Integrated event record*: Event type, severity, time, affected grid assets, quality and selected workflow.
- **UC5-INFO08** *Security assessment result*: SCOPF constraints/margins, protection-response assessment or TSO-DSO/flexibility coordination assessment.

## 10. Recommendations and coordination messages

Proposed actions, how they are presented, and the requests sent to other parties.

- **UC2-INFO12** *SCOPF recommendation*: Recommended setpoints/actions, before/after values, expected violation reduction, security margins, objective value and ranked alternatives where available.
- **UC3-INFO07** *Coordinated response recommendation*: Proposed action(s), affected assets, timing, rationale, constraints, and expected system impact.
- **UC4-INFO07** *Coordination assessment result*: Voltage/loading/security margins, operating-envelope status, candidate actions and potential effects.
- **UC4-INFO10** *Coordination message*: Information request, operating-envelope proposal, voltage/reactive-power coordination request or recommended preventive action.
- **UC4-INFO13** *Flexibility activation request*: Service type, boundary or location, direction, requested active/reactive power, start time, duration, ramp limits, response deadline, scenario ID and simulation status.
- **UC5-INFO09** *Integrated recommendation package*: Proposed action, expected system effect, ranked alternatives, limits, safety constraints and diagnostics.
- **UC5-INFO10** *Operator decision-support view*: Combined event, grid context, supporting evidence, recommendation, limitations, provenance and workflow status.

## 11. Review and authorisation

Decisions by the operator, engineer or (replicated) DSO on a recommendation or request.

- **UC2-INFO14** *Operator review record*: Review timestamp(s), assessment comments, identified limitations and accepted/rejected/returned records.
- **UC3-INFO08** *Authorisation record*: Accept, reject, modify or block decision with reviewer identity, timestamp and comments.
- **UC4-INFO09** *Operator review record*: Assessment comments, limitations, evidence reviewed and accepted/rejected/returned status.
- **UC4-INFO11** *Replicated DSO response*: Acknowledgement, acceptance/rejection, requested data, revised limits or simulated action result.
- **UC5-INFO11** *Operator review and authorisation record*: Accept, reject, modify or recalculate decision, reviewer, timestamp, comments and conditions.

## 12. Controlled validation instructions

Approved actions sent to simulation, HIL or replicated services.

- **UC3-INFO09** *Approved test action*: Authorised simulated trip, block or corrective action with test target, validity period and safety constraints.
- **UC4-INFO15** *Flexibility dispatch instruction*: Simulated resource identifier, active/reactive-power setpoint or envelope, activation start, duration, ramp rate and control mode.
- **UC5-INFO12** *Controlled validation instruction*: Approved simulated action or setpoint, test target, initial state, validity, safety constraints and expected response.

## 13. Validation outcomes

Observed results of validation, compared with what was expected.

- **UC1-INFO05** *Validation result*: Detection outcome, reviewer decision and performance metrics.
- **UC2-INFO15** *Simulation/HIL validation result if applicable*: Applied recommendation, resulting voltages/flows/margins, detected events or alarms, deviations from expected effect and replay configuration.
- **UC3-INFO10** *Post-action validation result*: System/protection response, clearing time, selectivity,  unintended trips and potential deviations.
- **UC4-INFO16** *Flexibility activation monitoring data*: Activation status, baseline, setpoint, measured active/reactive power, delivered flexibility, timestamp, quality and limiting conditions.
- **UC4-INFO17** *Flexibility delivery verification*: Requested versus delivered flexibility, response time, tracking error, completeness, acceptance status and any non-delivery reason.
- **UC4-INFO18** *Post-activation TSO-DSO assessment*: Updated boundary voltages, flows, loading or stability indicators, predicted versus observed effect, operator conclusion and follow-up recommendation.
- **UC5-INFO13** *Observed validation response*: Post-action measurements, component/service status, alarms, activations, trips and technical outcomes.
- **UC5-INFO14** *Expected-versus-observed assessment*: Prediction errors, resulting margins, stability/selectivity, congestion relief or flexibility delivery and acceptance status.

## 14. KPI, audit and reproducibility records

Stored evidence of a run: KPI values, the full trail and versions used.

- **UC2-INFO16** *KPI and reproducibility record*: Calculated UC/DT2 KPI values, acceptance status and complete model/data/software provenance.
- **UC3-INFO11** *Protection audit and KPI record*: Records from inputs through recommendation, authorisation, action and outcome, including configuration/software versions and KPI values.
- **UC4-INFO12** *Audit, KPI and reproducibility record*: Complete exchange trail, processing times, KPI values and model/data/software provenance.
- **UC5-INFO15** *End-to-end KPI record*: Workflow success,availability, exchange reliability, semantic/metadata coverage and technical-effectiveness values.
- **UC5-INFO16** *Audit and reproducibility package*: Complete message and decision trail, errors, diagnostics and references to model, data, mapping, software and configuration versions.
