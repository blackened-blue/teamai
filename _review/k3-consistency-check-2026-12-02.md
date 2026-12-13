# K3 Cross-Document Consistency Check, second run (2026-12-02)

Scope: Level 1 only, the Upstream and Downstream rows of the AI Quick Reference tables in documents 01 to 13. Level 2 (call descriptions in the body) was not compared.

Method: each component's downstream row that names another component (`C<n>`) must be matched by that component's upstream row naming it back, and the reverse. A script parsed the rows by their `C<n>` ids. It checks which components are named, not how the call is made, so method conflicts (RPC vs MQ) are not checked.

## Contradictions (must fix)

None. No pair where one document says A calls B and the other says B calls A in the opposite direction was found.

## Omissions (recommended additions): 50

One-sided references. Examples:
- C1 (`13_CLI_Core_Design.md`) lists C2, C3, C5, C8 and C12 downstream; `07`, `08`, `10`, `09` and `01` do not list C1 upstream.
- C10 (`05_Runtimes_Design.md`) lists C12 downstream and C1 upstream; `01` does not list C10 and `13` does not list C10.
- C9 (`04_Tool_Adapters_Design.md`) lists C1, C2, C3, C4 and C8 in both directions; `13`, `07`, `08`, `12` and `09` do not list C9 back.
- C6 (`03_Git_Providers_Design.md`) lists C1, C2, C3 and C4 upstream; `13`, `07`, `08` and `12` do not list C6 downstream.
- C7 (`06_Codebase_Knowledge_Design.md`) lists C1, C2, C3, C6, C12 downstream; `13`, `07`, `08`, `03` and `01` do not list C7 back.

The count is 50 one-sided references: 34 downstream claims with no matching upstream line, and 16 upstream claims with no matching downstream line. These are recommended additions, not errors, following Step 3B of the skill. They were not applied in this pass.

## G1 matrix deviations

Not checked in this pass. The G1 matrix was regenerated earlier (`graph/G1_...`); a row-by-row comparison with the upstream and downstream rows is still to do.

## Statistics

- Contradictions: 0
- Omissions: 50 (recommended additions)
- G1 deviations: not checked
- Consistency rate: not computed (50 one-sided references out of the claimed component pairs)

## Notes

- Earlier run (2026-11-28, `k3-consistency-check.md`) found 2 notes on Runtimes and Tool adapters. Both are still true.
- The graph documents G1 to G9 pass the K3 requirements checked here: G5 has 40 scenario blocks (required at least 10); G6 has 189 triples, each with a confidence label and a score (required at least 100).
