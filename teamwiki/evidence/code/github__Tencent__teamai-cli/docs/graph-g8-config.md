# Core Config Parameter Index
<!-- search-anchor: config parameters, config index, config changes, 配置参数, 配置变更 -->

## 🤖 AI Quick Reference
| Dimension | Key Information |
|-----------|-----------------|
| Document scope | Explicit configuration references from component evidence |
| Core value | Locates config references while leaving defaults and effect mode unverified |

## Config parameter table

| Config item | Owning component | Default | Affected behavior | Change risk | Effect mode |
|-------------|------------------|---------|-------------------|-------------|-------------|
| process.env.TEAMAI_CACHE_DIR | src | — | Extracted config reference | AMBIGUOUS | unknown |
| process.env.TEAMAI_CACHE_MAX_BYTES | src | — | Extracted config reference | AMBIGUOUS | unknown |
| process.env.GIT_AUTHOR_NAME | src | — | Extracted config reference | AMBIGUOUS | unknown |
| process.env.GITCODE_TOKEN | src | — | Extracted config reference | AMBIGUOUS | unknown |
| process.env.TEAMAI_SKIP_AST | src | — | Extracted config reference | AMBIGUOUS | unknown |
| process.env.TEAMAI_API_TOKEN | src | — | Extracted config reference | AMBIGUOUS | unknown |
| process.env.CLAUDE_CODE_AUTO_COMPACT_WINDOW | src | — | Extracted config reference | AMBIGUOUS | unknown |
| process.env.CODEBUDDY_AUTO_COMPACT_WINDOW | src | — | Extracted config reference | AMBIGUOUS | unknown |
| process.env.TERMINAL_CWD | src | — | Extracted config reference | AMBIGUOUS | unknown |
| BROKEN_CONFIG_ADVICE | src | — | Extracted config reference | AMBIGUOUS | unknown |
| process.env.TEAMAI_COMMAND_TABLE_ONLY | scripts | — | Extracted config reference | AMBIGUOUS | unknown |
| process.env.GITHUB_TOKEN | scripts | — | Extracted config reference | AMBIGUOUS | unknown |
| process.env.CLAUDE_CONFIG_DIR | packages | — | Extracted config reference | AMBIGUOUS | unknown |
| process.env.CODEX_HOME | packages | — | Extracted config reference | AMBIGUOUS | unknown |
| process.env.TEAMAI_WORKFLOW_RESULT | packages | — | Extracted config reference | AMBIGUOUS | unknown |
| process.env.TMPDIR | packages | — | Extracted config reference | AMBIGUOUS | unknown |
| process.env.HOME | oxlint-plugin-teamai | — | Extracted config reference | AMBIGUOUS | unknown |

## Change checklist

Before changing a parameter, verify file location, impact scope, activation/restart, rollback, risk, and canary need from source evidence.
