# github__Tencent__teamai-cli — Knowledge Graph Triples
<!-- search-anchor: knowledge graph, triples, multi-hop reasoning, 传递依赖, 知识图谱, 三元组 -->

## Ontology definition

### Entity types
Component

### Relationship types
The extracted relation labels below are the relationship types for this project.

## Explicit triples

| Subject | Predicate | Object | Protocol/Scenario | Confidence | Score |
|---------|-----------|--------|-------------------|------------|-------|
| scripts | DEPENDS_ON | packages | — | EXTRACTED | 1.00 |
| scripts | DEPENDS_ON | src | — | EXTRACTED | 1.00 |

## Multi-hop dependency path index

| Query pattern | Example path |
|---------------|--------------|
| No indirect dependency path was extracted | — |

## Reverse reachability index

| Target node | Reachable predecessors | Nearest predecessors (max 32) | Representative paths (max 8) |
|-------------|------------------------|-------------------------------|------------------------------|
| packages | 1 | scripts | scripts → (DEPENDS_ON) → packages |
| src | 1 | scripts | scripts → (DEPENDS_ON) → src |
