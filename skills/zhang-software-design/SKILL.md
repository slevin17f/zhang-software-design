---
name: zhang-software-design
description: |
  按张建飞《程序员的底层思维》《代码精进之路》开展编程开发。用于澄清业务概念、分解复杂需求、领域建模、提炼抽象与复用能力、设计契约和模块边界，以及将设计落实为可读可测代码。适合需求到实现、复杂业务重构与设计评审。
metadata:
  cangjie.generated-by: cangjie-tools v2.5.0
  cangjie.variant: single
  cangjie.bundle-id: bundle.zhang-software-design
  cangjie.capability-count: 14
  cangjie.entrypoint-count: 1
---
# 程序员的底层思维与代码精进之路 · 编程开发 — 全书能力入口

## 触发与不触发

**适用**：与本书能力域相关的咨询与任务（见下方路由表的意图列）。
**不适用**：
- 纯语法或API参数查询、职业与心理咨询、未给业务依据的全量架构改造。

## 核心原则（常驻速览，概览类问题读到这里即可回答）

1. 从用户当前要交付的代码或设计出发，读取相关需求、现有实现和项目约定，记录已知业务事实及缺口；按当前步骤加载对应能力卡。
2. 按概念澄清、场景与流程分解、模型与契约设计、实现与验证推进；已有可靠产物可直接复用，多阶段任务逐步加载相关卡片。
3. 抽象从具体场景和代码的共同意图开始，写出保留的共性、变化点、命名与边界，再用不同场景推演；以业务语义、内聚、耦合及调用完整性检查结果。
4. 复用要核对共同规则和变化原因。比较共享函数、对象、组件、服务或保留独立实现的代价；共性未明确时允许延后，能力下沉按复用需求和职责内聚决定。
5. 实现沿用项目现有模块与规范，先形成能走通的用例再按证据改进模型；对重构核对参数流、状态变化、异常、副作用和既有调用路径。
6. 交付与请求匹配的代码或设计，同时说明关键建模及复用取舍和验证结果。书中方法附章页，合成演练与工程实现约定明确标记。

## 能力路由（先读本表，按意图加载 1 张能力卡）

| 用户意图 | 先读 | 补读/备注 |
|---|---|---|
| 需求含糊、同名异义或代码命名困难 | references/capabilities/concept-language.md | references/capabilities/reasoning-review.md、references/capabilities/use-case-modeling.md |
| 检验技术论证、隐含假设或设计结论 | references/capabilities/reasoning-review.md | references/capabilities/concept-language.md |
| 把复杂需求拆成可实施步骤和职责 | references/capabilities/business-decomposition.md | references/capabilities/scenario-matrix.md、references/capabilities/readable-functions.md |
| 梳理多种业务场景的共同流程与差异 | references/capabilities/scenario-matrix.md | references/capabilities/purposeful-classification.md、references/capabilities/reuse-and-downshift.md |
| 判断属性、类型、领域和模块的划分依据 | references/capabilities/purposeful-classification.md | references/capabilities/use-case-modeling.md |
| 从业务需求识别实体、行为、关系、聚合和领域服务 | references/capabilities/use-case-modeling.md | references/capabilities/traceable-domain-model.md、references/capabilities/abstraction-design.md |
| 围绕订单支付履约等业务记录建模或使用四色法 | references/capabilities/traceable-domain-model.md | references/capabilities/use-case-modeling.md |
| 从重复代码和散落规则提炼概念、选择抽象层次 | references/capabilities/abstraction-design.md | references/capabilities/reuse-and-downshift.md |
| 决定是否复用、怎样复用、共享能力放在哪里 | references/capabilities/reuse-and-downshift.md | references/capabilities/abstraction-design.md、references/capabilities/context-mapping.md |
| 隔离外部模型、拆清DTO实体存储对象或处理同名异义 | references/capabilities/context-mapping.md | references/capabilities/contracts-and-layers.md |
| 定义扩展接口、错误契约、依赖方向与分层分包 | references/capabilities/contracts-and-layers.md | references/capabilities/context-mapping.md |
| 重构长函数、统一命名规范和抽象层次 | references/capabilities/readable-functions.md | references/capabilities/business-decomposition.md |
| 权衡SOLID、组合继承以及拦截器插件管道等模式 | references/capabilities/principles-and-patterns.md | references/capabilities/reuse-and-downshift.md |
| 让模型落地代码、精简框架并验证新旧场景 | references/capabilities/evolution-and-verification.md | references/capabilities/use-case-modeling.md、references/capabilities/readable-functions.md |

**非能力类查询**：
- 书名/作者/章节/整书概览 → references/overview.md
- 术语解释 → references/glossary.md
- 决策规则速查（不需要原文依据时） → references/cheatsheet.md
- 完整意图与关键词索引（本表未覆盖的意图先查这里） → references/capability-index.md

## 加载规则

- 每次任务先读本文件，再按路由表加载 **1** 张能力卡；任务明确跨域时最多加载 2 张。
- 概览/书名类问题不加载能力卡，用「核心原则」与 overview.md 回答。
- 路由表与 capability-index.md 都无法命中的意图，明确告知超出本书范围，不要硬套。

## 边界与判停

- 缺少决定模型或行为的业务规则时，列最小缺口及条件分支，先推进不依赖它的工作；不要以虚构规则完成实现。
- 来源示例代码存在不完整或非等价疑点时，只采用已核验的方法，实际实现依赖项目规则和测试。
