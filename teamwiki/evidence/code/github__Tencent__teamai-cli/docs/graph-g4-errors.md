# Error Code Component Map
<!-- search-anchor: error code, error mapping, InvalidParameter, 错误码, 故障排查 -->

## 🤖 AI Quick Reference
| Dimension | Key Information |
|-----------|-----------------|
| Document scope | Explicit error-code ownership evidence |
| Core value | Routes troubleshooting without guessing ownership |

## Error code range allocation

| Error code range/prefix | Owning component | Confidence | Evidence |
|-------------------------|------------------|------------|----------|
| RepoNotFoundError | src | EXTRACTED | src/providers/cnb/index.ts |
| RepoNotFoundError | src | EXTRACTED | src/providers/gitcode/index.ts |
| RepoNotFoundError | src | EXTRACTED | src/providers/github/index.ts |
| RepoNotFoundError | src | EXTRACTED | src/providers/gitlab/index.ts |
| RepoNotFoundError | src | EXTRACTED | src/providers/tgit/index.ts |
| AppServerError | src | EXTRACTED | src/codex-trust.ts |
| NotInitializedError | src | EXTRACTED | src/config.ts |
| TeamConfigNotFoundError | src | EXTRACTED | src/config.ts |
| UnreadableProjectConfigError | src | EXTRACTED | src/config.ts |
| INFERRED | src | EXTRACTED | src/deep-enrich.ts |
| LIMIT_FAILURES | oxlint-plugin-teamai | EXTRACTED | oxlint-plugin-teamai/failure-codes.js |
| JUDGE_FAILURES | oxlint-plugin-teamai | EXTRACTED | oxlint-plugin-teamai/failure-codes.js |
| KNOWN_FAILURE_CODES | oxlint-plugin-teamai | EXTRACTED | oxlint-plugin-teamai/failure-codes.js |
| CANCEL_FAILED | oxlint-plugin-teamai | EXTRACTED | oxlint-plugin-teamai/failure-codes.js |
| KNOWN_FAILURE_CODES | oxlint-plugin-teamai | EXTRACTED | oxlint-plugin-teamai/rules/workflow-failure-codes.js |

## External → internal mapping

No external-to-internal mapping is inferred without explicit evidence.
