# 79 Deep Branches, Round 35: removal refusals, pending-learnings doctor check, GitLab host conflict, malformed related block
<!-- search-anchor: Deep Branches, Round 35: removal refusals, pending-learnings doctor check, GitLab host conflict, malformed related block, src/pull.ts, src/contribute.ts, src/resources/delivered-copies.ts, src/doctor.ts, src/providers/gitlab/gitlab-api.ts, src/resource-relations.ts, src/utils/pending-learnings.ts, src/utils/fs.ts, src/resources/skills.ts, src/skill-directory.ts, GITLAB_URL, removeDelivered, allowsSkillDirectory, judgeRemoval, warnOnce, pending-learnings, TEAMAI_GITLAB_HOST, removeUndeliveredSkillCopy, listPendingLearnings, relationWarningsForLearning, listFilesRecursive -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


Code read at commit 56fabd9e8e7493efc140133ed095131e6ef26f8f (main). Read and grep only. Paths are repo-relative under the teamai-cli checkout. Where a line was seen only in a grep excerpt rather than a Read, the citation says so.

## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Four branch paths: skill-copy removal refusals in pull, the doctor check for queued learnings, the GitLab host-conflict refusal, and the malformed `related:` handling in contribute |
| **Code entry** | `removeUndeliveredSkillCopy` (src/pull.ts:528), `listPendingLearnings` (src/utils/pending-learnings.ts:261), `assertSameGitLabHost` (src/providers/gitlab/gitlab-api.ts:83), `relationWarningsForLearning` (src/contribute.ts:281) |
| **Not verified** | Bodies of `removeDelivered`, `allowsSkillDirectory`, `listFilesRecursive`, and the publish step after the queue write in contribute |

## 1. removeUndeliveredSkillCopy refusals

**Rule.** For a skill copy that pull no longer delivers to a location, `removeUndeliveredSkillCopy` runs four checks in order. Any refusal returns `false` and leaves the copy on disk. Only when all four pass does it call `removeDelivered` and return `true`.

**Doc and signature.** The function's contract is stated at src/pull.ts:522-527: it removes the copy only when `judgeRemoval` proves it teamai's and unchanged, and the repository does not track it. The signature is at src/pull.ts:528-533.

**Refusal 1: local VCS metadata (the `.git` refusal).**
- Condition: `hasVcsMetadataRecursive(dir)` is true (src/pull.ts:536). The check runs before any ownership judgment, so an unedited teamai copy that contains VCS metadata is still kept.
- Effect: `warnOnce` prints "Kept <dir>: teamai no longer delivers <name> here, but it has local VCS metadata (.git) that may hold unpushed history. Back it up, then delete it manually." (src/pull.ts:537). Returns `false` (src/pull.ts:539).
- The helper scans recursively, skipping `node_modules`, for entries named `.git`, `.hg`, or `.svn`, as a directory or a file (src/utils/fs.ts:665 names; src/utils/fs.ts:677-694 walk). Missing directory or unreadable directory returns `false` (src/utils/fs.ts:680, 685-686).

**Refusal 2: edited copy (the "you changed this copy" refusal).**
- Condition: `judgeRemoval(ledger?.previous, dir, origin, ledger?.otherRecords)` returns `'edited'` (src/pull.ts:542, 544).
- Effect: `warnOnce` prints "Kept <dir>: teamai no longer delivers <name> here, but you changed this copy. Delete it when you no longer need it." (src/pull.ts:545). Returns `false` (src/pull.ts:547).
- `judgeRemoval` returns `'edited'` in these cases (src/resources/delivered-copies.ts:716-749):
  - The copy is a symbolic link and a record exists for it, here or in `otherRecords` (src/resources/delivered-copies.ts:723).
  - A record exists, and a non-directory sits where a recorded directory was (src/resources/delivered-copies.ts:725-727).
  - A non-regular entry is inside a recorded skill (src/resources/delivered-copies.ts:729-730).
  - The current files no longer match the record (src/resources/delivered-copies.ts:731-733).
  - A member-added file sits beside teamai's files (src/resources/delivered-copies.ts:735-736).

**Refusal 3: not teamai's (the non-teamai copy refusal).**
- Condition: `judgeRemoval` returns `'notTeamais'` (src/pull.ts:550). That happens when there is no record and the origin does not prove the copy is teamai's (src/resources/delivered-copies.ts:739-748). A symbolic link with no record also returns this (src/resources/delivered-copies.ts:723).
- Effect: `warnOnce` prints `describeMembersDirLeft(dir, "skills/<name>", "pull")` (src/pull.ts:551). That message is "Kept <dir>: it is not teamai's (no delivery record, and it matches no team version of <resource>), so pull left it." It is built from src/resources/delivered-copies.ts:508-510 and the reason text at src/resources/delivered-copies.ts:315-316. Returns `false` (src/pull.ts:553).

**Refusal 4: tracked copy (the repository-tracks-it refusal).**
- Condition: `keepsTrackedCopy(dir)` returns true (src/pull.ts:556). That function returns `false` at once when git reports the entry untracked (src/resources/delivered-copies.ts:762). Otherwise it returns `true` and warns in both branches (src/resources/delivered-copies.ts:763-771). The "unknown" branch is when git cannot answer, which is also kept.
- Effect: the warning names `git rm -r <dir>` and asks for a commit (src/resources/delivered-copies.ts:768-769). Returns `false` (src/pull.ts:556).

**Delete guard (the skills-directory link refusal).**
- Condition: `mayDeleteSkillCopy(localConfig, dir)` returns `false` (src/pull.ts:558). It asks `allowsSkillDirectory` about the copy's parent (src/resources/skills.ts:48-49). `allowsSkillDirectory` is at src/skill-directory.ts:62, located by grep only.
- Effect: `warnOnce(describeOutsideSkillLink(skillDir))` prints "Kept <dir>: its skills directory is a link that leaves this checkout, so TeamAI does not delete through it." (src/resources/skills.ts:50, 55-57). Returns `false` (src/resources/skills.ts:52).

**Success path.** `removeDelivered(ledger, dir)` runs (src/pull.ts:559), then the function returns `true` (src/pull.ts:561). `removeDelivered` (src/resources/delivered-copies.ts:827-832) removes the file and, when there is a ledger, forgets the delivered hash of `dest`.

**Not verified.** This section does not trace the caller that interprets a `false` return. It reads only the four checks inside the function.

## 2. Doctor pending-learnings helper

**Rule.** The doctor check "Contributed learnings are published" passes when the queue is empty. It fails when at least one queued learning exists.

**The check.** src/doctor.ts:940-953. The comment at src/doctor.ts:938-940 says that without this check a member whose pushes are rejected gets told each time that the next pull will retry. The check is `source: 'local'` (src/doctor.ts:942) and has `reportedByPull: 'pending-learnings'` (src/doctor.ts:945). The `check` function dynamically imports `./utils/pending-learnings.js` (src/doctor.ts:947) and returns `(await listPendingLearnings(localConfig)).length === 0` (src/doctor.ts:949). The fix text says to run `teamai pull`, and to run with `--verbose` to see a push error if the queue stays (src/doctor.ts:951-952).

**What `reportedByPull` means.** The field is documented at src/doctor.ts:100-115. The post-pull pass drops a check whose topic the pull run actually reported. If the pull path returns before publishing, or the publish throws and is swallowed, the doctor check is the only voice left. Field declaration at src/doctor.ts:111.

**What `listPendingLearnings` lists.** It returns every queued learning as a path relative to the queue directory (src/utils/pending-learnings.ts:256-263). It delegates to `queuedLearningFiles`, which keeps only `.md` files whose path segments do not begin with `.` (src/utils/pending-learnings.ts:265-269). If the directory listing throws, it returns `[]` (src/utils/pending-learnings.ts:270-271).

**Where it reads from.** The queue directory comes from `pendingLearningsDir` (src/utils/pending-learnings.ts:27-33, read by grep excerpt). In self mode it is `pending-learnings` under the data home. Otherwise it is `pending-learnings` beside the team repo checkout's parent directory.

**Result.** The check passes (returns `true`) when the list length is zero. The list is also zero when the queue directory cannot be read, because the catch at src/utils/pending-learnings.ts:270-271 returns `[]`. So an unreadable queue is reported as published.

**Not verified.**
- `listFilesRecursive` (src/utils/fs.ts:640-648) returns `[]` for a missing directory and otherwise walks it with `_walkFiles` (`:650`). The ordering and the symbolic-link handling of `_walkFiles` are outside this note.
- Whether `pending-learnings` queued files carry any other extension that could be missed. I did not search for other writers.

## 3. Host conflict remedy (GitLab)

**Source path.** The requested file `src/providers/gitlab-api.ts` does not exist. The file is `src/providers/gitlab/gitlab-api.ts`.

**Rule.** When `TEAMAI_GITLAB_HOST` is set and differs from the host of `GITLAB_URL`, the function refuses instead of choosing which host to use.
- The override is read, trimmed, and lowercased (src/providers/gitlab/gitlab-api.ts:84).
- It passes when the override is unset, or equals `gitlabUrl.host` or `gitlabUrl.hostname` (src/providers/gitlab/gitlab-api.ts:86).
- The rationale is in the doc comment at src/providers/gitlab/gitlab-api.ts:78-82: the token for one instance would otherwise be sent to the other.
- The assertion runs only inside the branch where `GITLAB_URL` is set. It is called at src/providers/gitlab/gitlab-api.ts:70, after URL validation at src/providers/gitlab/gitlab-api.ts:56-67.

**Message text.** Thrown at src/providers/gitlab/gitlab-api.ts:87-90:

> TEAMAI_GITLAB_HOST (<override>) and GITLAB_URL (<origin>) name different GitLab hosts, so teamai cannot tell which one your token belongs to. Unset TEAMAI_GITLAB_HOST, or set GITLAB_URL to the base URL of that host, then run the command again.

**Remedy.** Yes, the message names a remedy. It names two environment variables, `TEAMAI_GITLAB_HOST` and `GITLAB_URL`, and gives two actions: unset `TEAMAI_GITLAB_HOST`, or set `GITLAB_URL` to that host's base URL. It names no config key and no teamai command. It says to run the command again.

**Not verified.** I did not trace which callers catch this error. I did not check the test for this message.

## 4. Contribute related block (malformed `related:`)

**Rule.** A malformed `related:` block in a learning being contributed does not stop the contribution. The handling at src/contribute.ts:304-322 only produces warnings. Contribute logs them at src/contribute.ts:425-427, then continues.

**Path A: YAML that cannot be parsed.**
- `matter(content).data['related']` is read at src/contribute.ts:307. Its failure is caught at src/contribute.ts:308.
- The raw frontmatter is checked for a line beginning with `related:` (src/contribute.ts:311). If one is present, the warning is pushed (src/contribute.ts:312-313):
  > related: could not be parsed (<first line of the parser error>); all of it is ignored.
- The function returns the warnings at src/contribute.ts:316. Nothing is refused.
- The exact first line of a typical YAML error was not checked; the parser was not run.

**Path B: parseable but malformed values.**
- `parseRelatedBlock` is called with severity `'warn'` and a report callback that pushes `related: <message>` (src/contribute.ts:319-320).
- Messages come from src/resource-relations.ts:166-168 (`related` not a mapping, ignored), src/resource-relations.ts:180 (code-only relation names), src/resource-relations.ts:185 (not a relation), src/resource-relations.ts:193 (key is not a string or list, ignored), and src/resource-relations.ts:197-203 (mixed values, absolute or `..` targets, ignored).
- Values are parsed with `RelationTargetsSchema` at src/resource-relations.ts:190. That schema is declared with `.catch(null)` at src/resource-relations.ts:41 (read by grep excerpt). So the parse does not throw; a bad value becomes `null` and takes the message at src/resource-relations.ts:193.

**Warning output.** `relationWarningsForLearning` is called at src/contribute.ts:425 with `.catch(() => [])`. Each returned warning is logged with `log.warn` at src/contribute.ts:425-427. A rejection of that promise is silently replaced with no warnings.

**Publish or refuse.** The only return before publishing on that path is the dry-run return (src/contribute.ts:429-433). That prints "[dry-run] Would push" and returns. Outside dry-run, the warnings do not gate anything. The queue write at src/contribute.ts:448-450 refuses only when `queued.status !== 'saved'` (src/contribute.ts:452-457). That refusal is about the queue write, not the related block. The file header states the contribution is written to the queue and published from there (src/contribute.ts:325-333).

**Result.** A malformed `related:` block produces `log.warn` lines and the contribution is still queued and published. The learning is not refused.

**Not verified.**
- The index step (src/contribute.ts:470-476) runs before `publishQueuedLearnings` (`:478`).
- `log.warn` prints unless silent mode is on (`packages/shared/src/log.ts:74-77`). A detached hook process is silent, so a warning there does not reach the member.
