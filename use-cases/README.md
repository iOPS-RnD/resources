# Inno4Grid Norwegian Use Cases and Info Items

This folder includes Inno4Grid Norwegian use cases and corresponding Information Items.
We hope the same are relevant to the pSWAMP project.
- They are described according to the IEC 62559 USE CASE template, which is also used
  by the EC Joint Research Centre (JRC) Smart Electricity Systems / Smart Grids (SES) Use Case Repository at https://ses.jrc.ec.europa.eu/index.php/use-cases/ .
- Date: 2026-12-29
- They use markdown (`.md`) and were extracted from Excel using the script [xl2md.py](xl2md.py)

## Use Cases

- [N-UC1-Detection_v5.md](N-UC1-Detection_v5.md)
- [N-UC2-Optimal_power_flow_v5.md](N-UC2-Optimal_power_flow_v5.md)
- [N-UC3-Protection_v5.md](N-UC3-Protection_v5.md)
- [N-UC4-TSO_DSO_coordination_v5.md](N-UC4-TSO_DSO_coordination_v5.md)
- [N-UC5-End-to-end_WAMPAC_demonstration_v6.md](N-UC5-End-to-end_WAMPAC_demonstration_v6.md)

## Info Items

[shared-info-grouped.md](shared-info-grouped.md) extracts all info items from all use cases (`UCx-INFOyy`) and groups them into categories:

1. Scenario, study and run definition
2. Measurement streams
3. Grid model and semantic mapping
4. Operating state
5. Limits, constraints and expected behaviour
6. Control resources and flexibility
7. Input validation and data quality
8. Provenance and simulation metadata
9. Events, alarms and assessment results
10. Recommendations and coordination messages
11. Review and authorisation
12. Controlled validation instructions
13. Validation outcomes
14. KPI, audit and reproducibility records

[shared-info-table.md](shared-info-table.md) is similar but also adds an abstracted "data item" `Dzz` for each category.
- For some categories I find this ok, eg Measurement Streams includes PMU and other input streams:
  "PMU time-series data, Synthetic event stream, Replay stream, Scenario input streams and states".
  These are pretty similar, modulo a flag or provenance bit to distinguish between live, replayed or synthetic.
- But for other categories I find such unification too aggressive.

