# Business Rule Constraint Matrix
<!-- search-anchor: business rules, constraint matrix, operation constraints, AI reasoning, 业务规则 -->

## 🤖 AI Quick Reference
| Dimension | Key Information |
|-----------|-----------------|
| Document scope | Explicit operation constraints from evidence |
| Core value | Prevents unsupported yes/no answers when evidence is absent |

## Operation precondition matrix

| Operation | State requirement | Hardware constraint | Billing constraint | Quota constraint | Other constraints | Confidence |
|-----------|------------------|--------------------|--------------------|------------------|-------------------|------------|
| — | [UNVERIFIED] | [UNVERIFIED] | [UNVERIFIED] | [UNVERIFIED] | No explicit business-rule evidence was provided | AMBIGUOUS |

## AI reasoning rules quick reference

1. State check → 2. Type check → 3. Hardware check → 4. Billing check → 5. Quota check → 6. Mutual exclusion check.

> K4 business-rule validation is deferred: this deterministic manifest contains no standardised questions or product-rule corpus. Do not infer constraints from component names.
