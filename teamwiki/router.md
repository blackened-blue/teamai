# Team Wiki Router

## 产品域路由

| 域 | 入口 | 核心职责 | 路由关键词 |
|---|---|---|---|
| AI编码工具配置管理 | [[code/github__Tencent__teamai-cli/index]] | **3157 facts** extracted from 220 files. Graph: 1145 nodes, 1207 edges. | teamai, AI编码工具, 技能同步, 规则分发, 智能体定义, 工作流引擎 |

## 路由规则

1. **按组件名匹配** → 路由关键词列对应域
2. **跨仓库依赖问题** → 查 graph-index.json 的 DEPENDS_ON 边
3. **接口/API 问题** → 优先匹配有 interfaces.md 的仓库
4. **调用链/排障** → 查对应仓库的 dependency-paths.md
5. **模块职责概述** → 查 overview.md 或 modules/*.md
