# Architecture Risks and Impact Analysis
<!-- search-anchor: architecture risk, blast radius, impact surface, 架构风险, 影响范围 -->

## 🤖 AI Quick Reference
| Dimension | Key Information |
|-----------|-----------------|
| Document scope | Deterministic structural impact indicators |
| Core value | Estimates direct graph impact without claiming runtime failure probability |

## Component risk level summary

| Component | Risk level | Blast radius | Notes |
|-----------|------------|--------------|-------|
| oxlint-plugin-teamai | 🟢 low | 0 direct dependent(s) | 0 extracted manifest edge(s); runtime availability is unverified |
| packages | 🟡 medium | 1 direct dependent(s) | 1 extracted manifest edge(s); runtime availability is unverified |
| scripts | 🟡 medium | 0 direct dependent(s) | 2 extracted manifest edge(s); runtime availability is unverified |
| src | 🟡 medium | 1 direct dependent(s) | 1 extracted manifest edge(s); runtime availability is unverified |

## Limits

These levels are structural indicators from extracted edges, not production SLO, failure-rate, or transitive blast-radius measurements.
