# Codebase Knowledge Internal Design
<!-- search-anchor: codebase knowledge, code knowledge, C7, import --dir, teamai import, teamwiki, evidence code, source-manifest, code facts, extractCodebase, publishStaging, teamai-import-from-repo, codebase enrich, tree-sitter -->
> Project: teamai-cli | Repository: https://github.com/Tencent/teamai-cli (`src/import.ts`, `src/import-from-repo.ts`, `src/import-codebase.ts`, `src/codebase-extract.ts`, `src/wiki-engine/code-knowledge/`) | Architecture layer: L3 Adapters and execution | Code baseline: 56fabd9e8e7493efc140133ed095131e6ef26f8f
> Position in the overall architecture: [📘 teamai-cli Technical Architecture - 4.7 Codebase Knowledge](./teamai-cli-Technical-Architecture.md#47-codebase-knowledge)

## 🤖 AI Quick Reference
| Dimension | Key information |
|------|---------|
| **Core responsibility** | Extracts code facts (interfaces, call chains, metadata) from a repository or local checkout into a teamwiki's `evidence/code/<slug>` directory, then lets an AI workflow write narrative and module docs over them. |
| **Architecture layer** | L3 Adapters and execution → code extraction; the import itself runs as the `teamai-import-from-repo` workflow (L2 engine). |
| **Upstream components** | CLI core C1 (CALL, `src/index.ts:1668` `import` command). |
| **Downstream components** | CLI core C1 (38 edges, K1 matrix, not re-derived; from `src/codebase-freshness.ts`, `src/codebase-extract.ts`); Shared utilities C12 (84 edges, `src/utils/git.ts`, `src/utils/teamwiki-root.ts`); Workflow engine C3 (10 edges, `src/import-from-repo.ts` → `runShortcut`); Git providers C6 (7 edges, `src/import-mr.ts`); Runtimes C10 (3 edges, `src/import-from-repo.ts`); Resource sync C2 (1 edge, `src/import-local.ts`); Tool adapters C9 (1 edge, `src/import-local.ts`) |
| **Code entry** | `src/import.ts:96` `importCmd()` → `src/import.ts:243` `--dir` branch → `src/import-from-repo.ts:118` `ImportFromRepo.start()` → `src/workflow-commands.ts:816` `runShortcut()`; extraction `src/import-codebase.ts:433` `extractToStaging()` → `src/codebase-extract.ts:807` `extractCodebase()`; publish `src/import-codebase.ts:460` `publishStaging()` |
| **Core mechanisms** | (1) Staged extraction: each item is extracted into a temporary teamwiki, then published only if it changed (`src/import-from-repo.ts:179-200`); (2) incremental baseline via `source-manifest.json` and `.indices` caches (`src/codebase-extract.ts:816-847`, `src/import-codebase.ts:18`); (3) per-language extractors selected by file language, parsed with web-tree-sitter for TypeScript, TSX, Python, Go and Swift (`src/wiki-engine/code-knowledge/extractors/index.ts:29`, `ast/parser-registry.ts:8`) |
| **Mutual exclusion** | The teamwiki is locked for the whole run (`lockTeamwiki`, `src/import-from-repo.ts:130`, `src/utils/teamwiki-root.ts:56`); `publish` takes the same lock (`src/index.ts:1901`). A slug that already holds another source's evidence is refused rather than overwritten (`src/import-codebase.ts:236-245`). |
| **Data flow** | Repository or directory → `collectCode` (`src/wiki-engine/code-knowledge/code-collector.ts:103`) → `extractCodeFacts` (`src/wiki-engine/code-knowledge/code-extractors.ts:32`) → staging teamwiki `evidence/code/<slug>/` → `publishStaging` → teamwiki → (`--dir`) direct team-repo push or (repo, list, org) team-repo MR. |
| **Tech stack** | TypeScript; web-tree-sitter with `tree-sitter-wasms` grammars (`src/wiki-engine/code-knowledge/ast/parser-registry.ts:8-17`); zod schemas for manifests (`src/wiki-engine/code-knowledge/code-collector.ts:44`); listr2 for CLI progress (`src/import.ts:98`); git through `src/utils/git.ts`; AI narrative and enrich steps through `answer` steps of the workflow (`workflows/teamai-import-from-repo/WORKFLOW.yaml`). |
| **Scheduled tasks** | None in the scanned files (`src/import*.ts`, `src/codebase-extract.ts`, `src/wiki-engine/code-knowledge/`), nor in `src/codebase-freshness.ts` (grep finds no timer or schedule call). |

## 📋 Project Overview
1. Accepts a local directory (`teamai import --dir <path>`, `src/index.ts:1670`), a remote repository (`--from-repo`), a list (`--from-repo-list`) or an org (`--from-org`) (`src/index.ts:1670-1700`). This document covers the `--dir` and `--from-repo` paths.
2. Resolves the teamwiki the output goes to (`resolveTeamwiki`, `src/import.ts:269`) and refuses an unwritable one (`assertTeamwikiWritable`, `src/import.ts:270`).
3. Starts the `teamai-import-from-repo` workflow through `runShortcut` (`src/import-from-repo.ts:144`). The workflow runs once per item (`for_each`, `workflows/teamai-import-from-repo/WORKFLOW.yaml:20`).
4. Per item, runs the stage, narrative, enrich, publish, deep-enrich, done and finish steps (`WORKFLOW.yaml:30-92`).
5. Extracts code facts for each supported language. The extractor registry maps `typescript`, `javascript`, `go`, `python`, `java`, `rust`, `scala`, `swift`, `toml` and `sql` to extractors (`src/wiki-engine/code-knowledge/extractors/index.ts:29-38`); any other language yields no facts (`:48-53`).
6. Publishes evidence into `teamwiki/evidence/code/<slug>/` (`src/import-codebase.ts:460-464`) and rebuilds `router.md` and `index.md` (`src/import-from-repo.ts:452`, `refreshTeamwikiIndexes`, `src/import-codebase.ts:682`), which runs two steps in order, each in its own try/catch that logs a non-blocking warning: `aggregateGlobalGraph` (writes `.indices/graph-index.json`, `:684-688`), then `rebuildWikiIndex` (`router.md` and `index.md`, `:690-692`).
7. Pushes the team repo: directly for `--dir` (`src/import-from-repo.ts:501`), by MR for `--from-repo` (`:480`) and for batch modes (`:459`).

## 🏗️ Architecture Design

```
 teamai import --dir <path>            (src/index.ts:1668, option --dir :1670)
        │ importCmd (src/import.ts:96) ── opts.dir branch (:243)
        │   dry-run: preview only (:254)
        ▼
 ImportFromRepo.start({ mode: 'dir', items, settings: { depth: 1, ... } })   (import.ts:273, import-from-repo.ts:118)
        │ lockTeamwiki (import-from-repo.ts:130)
        │ runShortcut({ workflow: 'teamai-import-from-repo' })              (import-from-repo.ts:144 → workflow-commands.ts:816)
        ▼
 teamai-import-from-repo WORKFLOW.yaml  (per item, for_each)
   stage     ─► teamai import stage     (index.ts:1878)  ─► ImportFromRepo.stage (import-from-repo.ts:179)
                  │ extractToStaging (import-codebase.ts:433) ─► extractCodebase (codebase-extract.ts:807)
                  │     collectCode (code-collector.ts:103) ─► extractCodeFacts (code-extractors.ts:32) ─► extractForLanguage (extractors/index.ts:48)
   narrative ─► answer step (AI tool writes narrative.md; timeout 600s, WORKFLOW.yaml:38-40)
   enrich    ─► workflow teamai-codebase-enrich  (plan, modules, summary, domain, write; WORKFLOW.yaml:53)
   publish   ─► teamai import publish (index.ts:1889) ─► ImportFromRepo.publish (import-from-repo.ts:304) ─► publishStaging (import-codebase.ts:460)
   deep      ─► workflow teamai-codebase-deep-enrich (max_modules 0, concurrency 5; WORKFLOW.yaml:73-74)
   done      ─► teamai import finish-item (index.ts:1905) ─► ImportFromRepo.finishItem (import-from-repo.ts:373)
 finish      ─► teamai import finish (index.ts:1921) ─► ImportFromRepo.finish (import-from-repo.ts:425)
                  │ refreshTeamwikiIndexes; autoPushTeamRepo (dir, :501) | publishTeamwikiViaMR (repo :480, batch :459)
```

Core sub-modules and signatures:
- `importCmd(opts: ImportOptions): Promise<void>` (`src/import.ts:96`). Dispatches to `ImportFromRepo.start` (`:160`, `:273`), `ImportLearnings.startRules` (`src/import-local.ts`) and the iWiki and MR paths.
- `ImportFromRepo = { start, stage, publish, finishItem, finish, importedOf }` (`src/import-from-repo.ts:544`).
- `extractToStaging(opts: ImportCodebaseOptions & { stagingRoot: string }): Promise<boolean>` (`src/import-codebase.ts:433`); returns true when evidence was staged.
- `publishStaging(opts: StagedCodebase & { legacySlug?, skipEnrich? }): Promise<void>` (`src/import-codebase.ts:460`). It throws when the evidence published under this slug names a different remote repository or subdirectory than the staged one (`src/import-codebase.ts:523-527`; `publishedSource` returns `different` at `src/import-codebase.ts:222`).
- `localCheckoutSlug({ sourceDir, slug, wikiRoot }): Promise<string>` (`src/import-codebase.ts:265`): picks the evidence slug for a directory (the remote's slug, or a suffixed one when another source owns the name).
- `extractCodebase(opts: ExtractCodebaseOptions): Promise<boolean>` (`src/codebase-extract.ts:807`); `defaultProjectSlug(dir)` (`:611`), `sourceRepositoryMetadata(dir, repoUrl)` (`:749`).
- `collectCode(options: CollectCodeOptions)` (`src/wiki-engine/code-knowledge/code-collector.ts:103`): walks the tree and returns `{ manifest, files: CodeCollectedFile[], totalCandidates }`.
- `extractCodeFacts(files, context?)` (`src/wiki-engine/code-knowledge/code-extractors.ts:32`) and `extractForLanguage(language, files, context?)` (`extractors/index.ts:48`).
- `publishTeamwikiViaMR(team, message): Promise<void>` (`src/import-codebase.ts:699`) → `autoPushViaMR` (`src/utils/git.ts:1084`).
- `autoPushTeamRepo(repoPath, message, files?)` (`src/utils/git.ts:1054`) for the direct push of `--dir`.

## 📊 Data Model
No database. The on-disk teamwiki layout and the manifest schema:

```
teamwiki/
  source-manifest.json                     root baseline (codebase-extract.ts:816, manifestPath)
  .indices/                                shared facts cache (codebase-extract.ts comment: root manifest proves the cache belongs to this source)
  evidence/code/<slug>/
    source-manifest.json                   project baseline (codebase-extract.ts:817 projectManifestPath)
    .indices/facts-cache.json              INCREMENTAL_CACHES (import-codebase.ts:18), interfaces-cache.json
    <per-repo graph and evidence files>    written by publishStaging (import-codebase.ts:460-464)
```

Manifest shape (`src/wiki-engine/code-knowledge/code-collector.ts:44`, `SourceManifestSchema`, zod, every field optional; a wrong type reads as absent, except `project`): `version`, `headSha`, `project`, `repoUrl`, `repoIdentity`, `sourceSubdir`, `localRootHash`, `branch`, `lastScan`, `files`, `ingestedMrs`. Every reader treats the manifest as untrusted (comment at `code-collector.ts:40-43`).

Code facts (`src/wiki-engine/code-knowledge/code-extractors.ts:5`, `CodeFact`): one record per extracted fact, with a kind from `code-fact-kind.ts`. The collected file record is `CodeCollectedFile` (`code-collector.ts:60`: `path`, `relativePath`, `language`, `sha256`, `content`, `isKeyFile?`, `repo?`).

Data flow diagram:
```
source tree ──collectCode──► CodeCollectedFile[] ──extractCodeFacts──► CodeFact[] + interfaces + call chains
   ──► staging teamwiki/evidence/code/<slug>/ ──publishStaging──► teamwiki/evidence/code/<slug>/
   ──► (enrich) narrative + module docs written by answer steps ──► teamwiki
```

## 🔌 Interface Design

CLI (`src/index.ts`):

| Command | Options and arguments | Location |
|---|---|---|
| `import` | `--dir <path>` (extract a local directory, same as `--from-repo` without a clone), `--from-repo <url>`, `--from-repo-list <path>`, `--from-org <org>`, `--incremental`, `--skip-enrich`, `--max-files <n>` (default 200), `--all`, `--output` (`src/index.ts:1678`), `--dry-run` (read at `src/import.ts:254`) | `src/index.ts:1668`, options at `:1670-1700`, `:1684-1686` |
| `import stage` (step verb) | `--item <json> --settings <json> --wiki-root <dir>` | `src/index.ts:1878` |
| `import publish` (step verb) | `--item --settings --wiki-root --stage --slug --narrative --narrative-failure` | `src/index.ts:1889` |
| `import finish-item` (step verb) | `--item --settings --wiki-root --mode --slug --head --deep --deep-failure` | `src/index.ts:1905` |
| `import finish` (step verb) | `--mode --wiki-root --settings --skipped --results` | `src/index.ts:1921` |
| `codebase` | enrich verbs: `enrich-plan` (`:2112`), `enrich-summary` (`:2126`), `enrich-write` (`:2140`); deep verbs: `deep-enrich-plan` (`:1986`), `deep-enrich-write` (`:2010`) | `src/index.ts:1948` and above |

Step verbs `stage`, `publish`, `finish-item` and `finish` are called only by `teamai-import-from-repo`; their `--item` JSON shape is `{"kind":"repo"|"dir","source","domain","auth","slug","repo_url","mr_urls"}` (`src/index.ts:1880`).

Workflow inputs (`workflows/teamai-import-from-repo/WORKFLOW.yaml:11-17`): `wiki_root`, `mode` (`dir | repo | list | org | update | ci`), `items`, `settings` (`depth`, `ssh`, `incremental`, `skip_enrich`, `max_files`, `team_repo`), `skipped`, `concurrency`.

Error messages a person sees:
- `Directory not found: <path>` (`src/import.ts:248`).
- `<RUN_DIR> is not set. teamai import stage is a step of a teamai-import-from-repo run` (`src/import-from-repo.ts:183`).
- `Refusing to write source manifest through a symbolic link` (`src/codebase-extract.ts:829`).
- Different-source refusal naming the evidence owner and the checkout (`src/import-codebase.ts:236-245`).

## ⚙️ Core Flows

Directory import (`--dir`):
1. `importCmd` checks the path exists (`src/import.ts:247-249`); in dry-run it prints the slug and returns (`:254`).
2. `resolveTeamwiki` (`src/utils/teamwiki-root.ts:30-36`) sets the teamwiki root to `<output>/teamwiki` when `--output` is given, and otherwise to `teamwiki/` inside the team clone (`<team clone localPath>/teamwiki`), attaching the team config. `assertTeamwikiWritable` (`src/utils/teamwiki-root.ts:42`) refuses a clone checked out at a fixed commit. Both are called from `src/import.ts:269-270`.
3. `ImportFromRepo.start` (`:273`) takes the teamwiki lock (`src/import-from-repo.ts:130`) and calls `runShortcut` (`:144`).
4. The `stage` step calls `extractToStaging` with a new staging root under `$TEAMAI_RUN_DIR` (`src/import-from-repo.ts:183-200`). The staging root is deleted unless evidence was staged (`:190-200`).
5. `extractCodebase` (`src/codebase-extract.ts:807`) decides between a full scan and an incremental one. The incremental baseline is used only when the root manifest matches this source (`:838-847`). Unchanged input prints `[extract] <project>: no changes, skipped.` and returns false (`:867`).
6. `collectCode` walks the tree, sorts key files first (`code-collector.ts:103-112`), and extracts facts per language (`codebase-extract.ts:927`, `:975`).
7. The AI narrative step, the enrich sub-workflow and the deep-enrich sub-workflow run only when the stage step asks for them (`WORKFLOW.yaml:38`, `:53`, `:73`).
8. `publish` calls `publishStaging` (`src/import-from-repo.ts:326`), which writes the evidence directory (`src/import-codebase.ts:463-464`), carries over `docs` and `_domains.json` only when the published evidence is the same source (`:543-556`), and moves a legacy slug's evidence only when that evidence is an older copy of the same source and the new directory does not exist (`:471-482`). Otherwise it warns or leaves the legacy copy in place (`:485-498`).
9. `finish-item` records the fetched commit and whether deep enrich completed (`src/import-from-repo.ts:373`).
10. `finish` (`src/import-from-repo.ts:425`) rebuilds indexes and publishes only when a team repo is attached. `settings.team_repo` holds the team clone path only when no `--output` is given (`src/import-from-repo.ts:140`; `src/utils/teamwiki-root.ts:30-36`), and mode `ci` never publishes (`:140`). `dir` pushes with `autoPushTeamRepo` (`:497-501`) only when the item was updated (`isUpdated`, `:439`). `repo` opens an MR with `publishTeamwikiViaMR` (`:477-480`) when no item failed and one was updated. `list`/`org` open one batch MR (`:455-459`) when at least one item succeeded.

Repository import (`--from-repo`): same flow, with the stage step fetching the repository into a clone cache first (`src/import-from-repo.ts:179` comment) and `finish` publishing by MR (`:480`).

Sequence (directory import):
```mermaid
sequenceDiagram
    participant CLI as teamai import --dir
    participant Run as runShortcut (workflow-commands.ts:816)
    participant Stage as import stage (import-from-repo.ts:179)
    participant Ext as extractCodebase (codebase-extract.ts:807)
    participant Pub as publishStaging (import-codebase.ts:460)
    participant Fin as import finish (import-from-repo.ts:425)
    CLI->>Run: workflow teamai-import-from-repo, mode dir
    Run->>Stage: stage step
    Stage->>Ext: extractToStaging (import-codebase.ts:433)
    Ext-->>Stage: staged evidence or none
    Run->>Pub: publish step (only when updated)
    Run->>Fin: finish step, rebuild indexes
    Fin->>Fin: autoPushTeamRepo (team repo present)
```

## 🔧 Configuration
| Item | Default | Description | Impact scope |
|---|---|---|---|
| `--incremental` | off | Re-extract only changed files since the last import (`src/index.ts:1684`) | Run time; baseline in `source-manifest.json` |
| `--skip-enrich` | off | Skip AI enrichment (`src/index.ts:1685`) | No LLM calls; narrative and module docs absent |
| `--max-files <n>` | 200 | Source files collected per repository (`src/index.ts:1686`; `src/codebase-extract.ts:811`, `opts.maxFiles || 200`) | Size of the evidence |
| `depth` (settings) | 1 | Clone depth for an item; `--dir` passes 1 (`src/import.ts:276`) | Clone depth of remote repos |
| `forceSsh` | false | Use SSH for a remote clone (`src/import.ts:276`) | Remote access |
| `concurrency` | per run | Items in flight at once (`WORKFLOW.yaml:20`, `for_each.max_parallel`) | Parallel AI answers |
| Narrative timeout | 600 s | Time limit for the narrative answer (`WORKFLOW.yaml:40`) | One item's narrative |
| Deep enrich `max_modules`, `concurrency` | 0 (all), 5 | Passed to `teamai-codebase-deep-enrich` (`WORKFLOW.yaml:74`) | AI cost and time of deep docs |
| `CODE_COLLECTION_VERSION` | 2 | Evidence format version; an incremental run treats a manifest with another version as not current (`src/wiki-engine/code-knowledge/code-collector.ts:28`, `code-incremental.ts:32`) | Incremental runs after a format change |
| `INCREMENTAL_CACHES` | `facts-cache.json`, `interfaces-cache.json` | Caches kept with each codebase's evidence (`import-codebase.ts:18`) | Incremental runs |
| `PROVIDER_SLUG_PREFIXES` | `github__`, `gitlab__`, `tgit__` | Slug prefixes for remote-hosted repositories (`import-codebase.ts:134`) | Evidence slugs |

## 📈 Monitoring and Alerting
No metrics. Observable output:
- `[extract] <project>: no changes, skipped.` (`src/codebase-extract.ts:867`).
- `teamwiki router.md / index.md rebuilt` (`src/import-from-repo.ts:452`).
- `teamwiki/evidence/code/<slug>/ holds evidence that names another source...` warning (`src/import-codebase.ts:329-331`).
- Incomplete deep enrich warning (`warnIncompleteDeepEnrich`, `src/import-codebase.ts:663`). A batch import (`list` or `org` mode) calls it through the private `warnIncomplete` (`src/import-from-repo.ts:361-363`) when the deep flag resolves to `'false'` (`src/import-from-repo.ts:384`). A single import calls it from `finish` (`src/import-from-repo.ts:425`) when a result reports `deep_complete: false` (`src/import-from-repo.ts:438`; calls at `:485` and `:507`).

## 🐛 Common Issues and Troubleshooting
- **`Directory not found`.** Check the path given to `--dir` (`src/import.ts:248`).
- **Refused: evidence of another source.** The slug already holds evidence from another checkout, or from one without an origin remote (`src/import-codebase.ts:236-245`). Import the checkout from a directory with another name, or remove the old evidence directory named in the message.
- **Refused: symbolic link.** `source-manifest.json` is a symbolic link (`src/codebase-extract.ts:829`). Replace it with a regular file.
- **`--dir` pushed without an MR.** `--dir` pushes the team repo directly (`src/import-from-repo.ts:501`) only when no `--output` is given and the item was updated (`:497`, `:140`); `--from-repo` and the batch modes publish by MR (`:480`, `:459`). This differs from the older K1 note that `--dir` publishes by MR.
- **Languages without extractors yield no facts.** JSON, YAML and text files are skipped by `extractForLanguage` (`src/wiki-engine/code-knowledge/extractors/index.ts:48-53`). Languages in the registry that have no tree-sitter grammar (Java, Rust, Scala, TOML, SQL) use regex-based extractors (`src/wiki-engine/code-knowledge/extractors/java.ts:9`, `rust.ts:9`, `scala.ts:36`, `config.ts:13` for TOML, `config.ts:45` for SQL).
- **Maintenance note.** Some comments in `src/import.ts` and `src/codebase-extract.ts` are not in English (K1 recorded `src/import.ts:104,134` and `src/codebase-extract.ts:1255`). AGENTS.md forbids this in production code.

## 📝 Document Change Log
### v1.0 (2026-11-28)
- ✅ **Added**: initial version
> Code baseline: 56fabd9e8e7493efc140133ed095131e6ef26f8f
