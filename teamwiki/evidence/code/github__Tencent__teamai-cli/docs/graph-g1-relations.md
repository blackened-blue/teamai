# 组件关系矩阵
<!-- search-anchor: 依赖, 关系, 上游, 下游, DEPENDS_ON, imports, 模块关系 -->

## 🤖 AI Quick Reference
| Dimension | Key Information |
|-----------|-----------------|
| Document scope | Answers who depends on X and what X depends on |
| Core value | Forward/reverse dependency index with evidence confidence |
| Coverage | Extracted manifest edges only; absent relations are not proof of absence |

共 3 个组件，2 条边。

## 依赖表

| 来源组件 | 目标组件 | 关系类型 | Confidence | Score |
|----------|----------|----------|------------|-------|
| scripts | packages | DEPENDS_ON | EXTRACTED | 1.00 |
| scripts | src | DEPENDS_ON | EXTRACTED | 1.00 |

## Confidence statistics

- EXTRACTED: 2
- INFERRED: 0
- AMBIGUOUS: 0

## 正向依赖索引（X 依赖→）

- **scripts** → packages (DEPENDS_ON), src (DEPENDS_ON)

## 反向依赖索引（→X 被谁依赖）

- **packages** ← scripts (DEPENDS_ON)
- **src** ← scripts (DEPENDS_ON)
