---
title: github__Tencent__teamai-cli dependency paths
domain: code-knowledge
---

# Dependency Paths

Static import dependency paths (not runtime call traces).

16 dependency path(s) traced from entry points (max depth 4).

## HookHandler (src/hook-dispatch.ts)

- [entry] `HookHandler` ← src/hook-dispatch.ts:38
    - [service] `defineRule` ← oxlint-plugin-teamai/rules/tool-registry.js:38
    - [service] `importedName` ← oxlint-plugin-teamai/imports.js:12

## HandlerRegistration (src/hook-dispatch.ts)

- [entry] `HandlerRegistration` ← src/hook-dispatch.ts:52
    - [service] `defineRule` ← oxlint-plugin-teamai/rules/tool-registry.js:38
    - [service] `importedName` ← oxlint-plugin-teamai/imports.js:12

## observerReads (scripts/verify/observer.ts)

    - [service] `observerReads` ← scripts/verify/observer.ts:58

## attemptsObserved (scripts/verify/observer.ts)

    - [service] `attemptsObserved` ← scripts/verify/observer.ts:68

## Listed (scripts/verify/observer.ts)

    - [service] `Listed` ← scripts/verify/observer.ts:167

## ProcEntry (scripts/verify/observer.ts)

    - [service] `ProcEntry` ← scripts/verify/observer.ts:192

## bwrapSteps (scripts/verify/observer.ts)

    - [service] `bwrapSteps` ← scripts/verify/observer.ts:203

## startObserver (scripts/verify/observer.ts)

    - [service] `startObserver` ← scripts/verify/observer.ts:236

## getHandler (src/resources/index.ts)

- [entry] `getHandler` ← src/resources/index.ts:36

## getAllHandlers (src/resources/index.ts)

- [entry] `getAllHandlers` ← src/resources/index.ts:40

## HandlerRegistration (src/hook-handlers.ts)

- [entry] `HandlerRegistration` ← src/hook-handlers.ts:29

## PULL_TIMEOUT_MS (src/hook-handlers.ts)

- [entry] `PULL_TIMEOUT_MS` ← src/hook-handlers.ts:109

## buildAdoptedSummary (src/hook-handlers.ts)

- [entry] `buildAdoptedSummary` ← src/hook-handlers.ts:668

## eligibleUpvotes (src/hook-handlers.ts)

- [entry] `eligibleUpvotes` ← src/hook-handlers.ts:683

## buildHandlerRegistry (src/hook-handlers.ts)

- [entry] `buildHandlerRegistry` ← src/hook-handlers.ts:1354

## filterHandlersForConfig (src/hook-handlers.ts)

- [entry] `filterHandlersForConfig` ← src/hook-handlers.ts:1472
