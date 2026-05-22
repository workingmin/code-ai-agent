# 软件项目开发前分析设计文档

> 项目立项至概要设计阶段的标准化模板集合，配套占位符映射清单，支持人工编写与 AI 批量填充两种工作模式。

## 目录结构

```
templates/project-analysis/
├── README.md                                          # 本文件 - 模板索引
├── PROJECT_PROPOSAL.md                                # 项目立项报告书（PRJ-PIR）
├── PROJECT_PROPOSAL-PLACEHOLDER.md                    # ↑ 占位符映射清单
├── USER_REQUIREMENT_RESEARCH_REPORT.md                # 用户需求调研报告（PRJ-URR）
├── USER_REQUIREMENT_RESEARCH_REPORT-PLACEHOLDER.md    # ↑ 占位符映射清单
├── COMPETITOR_ANALYSIS_REPORT.md                      # 竞品分析报告（PRJ-CAR）
├── COMPETITOR_ANALYSIS_REPORT-PLACEHOLDER.md          # ↑ 占位符映射清单
├── SOFTWARE_SPEC.md                                   # 软件需求规格说明书（PRJ-SRS，GB/T 9385）
├── SOFTWARE_SPEC-PLACEHOLDER.md                       # ↑ 占位符映射清单
├── SYSTEM_ARCHITECTURE_DESIGN_SPECIFICATION.md        # 系统架构设计说明书（PRJ-SADS）
└── SYSTEM_ARCHITECTURE_DESIGN_SPECIFICATION-PLACEHOLDER.md  # ↑ 占位符映射清单
```

## 模板说明

### [PROJECT_PROPOSAL.md](PROJECT_PROPOSAL.md) - 项目立项报告书
立项审批专用，宏观决策文档。涵盖项目背景、目标、边界范围、可行性粗评、初步预算、风险评估、核心角色权责。**使用场景**：所有项目均需编制，作为后续全部文档的源头依据。

### [USER_REQUIREMENT_RESEARCH_REPORT.md](USER_REQUIREMENT_RESEARCH_REPORT.md) - 用户需求调研报告（URR）
向内梳理一线业务痛点与真实诉求，聚焦**已有存量使用人群**。**使用场景**：内部痛点治理、存量业务优化项目；市场新品 / 空白赛道创新 / 纯技术整改项目可豁免。

### [COMPETITOR_ANALYSIS_REPORT.md](COMPETITOR_ANALYSIS_REPORT.md) - 竞品分析报告（CAR）
向外对标行业产品、研判市场趋势，明确产品定位与差异化方向。**使用场景**：市场新品布局、存量产品迭代升级项目；内部痛点治理 / 空白赛道创新 / 纯技术整改项目可豁免。

### [SOFTWARE_SPEC.md](SOFTWARE_SPEC.md) - 软件需求规格说明书（SRS）
遵循 GB/T 9385《计算机软件需求说明编制指南》编写，项目设计、开发、测试、验收的唯一刚性依据。**使用场景**：所有项目均需编制；需求来源依项目场景分别承接 URR / CAR / 战略规划。

### [SYSTEM_ARCHITECTURE_DESIGN_SPECIFICATION.md](SYSTEM_ARCHITECTURE_DESIGN_SPECIFICATION.md) - 系统架构设计说明书（SADS）
承接 SRS，定义整体运行架构、技术基线、改造/开发范围、部署规则。支持标准自研全栈、存量迭代优化、开源/第三方二次定制三种模式；兼顾云原生、大数据、AI、IoT、嵌入式、国产化等专属场景。**使用场景**：所有项目均需编制（精简版/极简版可按需裁剪）。

### *-PLACEHOLDER.md - 占位符映射清单
每份模板对应一份占位符清单，明确 `{{...}}` 占位符的语义、取值规则与示例，供 AI 批量填充或人工对照填写使用。

## 项目场景与文档矩阵

| 项目场景 | PIR | URR | CAR | SRS | SADS |
| ---- | :----: | :----: | :----: | :----: | :----: |
| 场景1：内部痛点治理类 | ✅ | ✅ | ✕ | ✅ | ✅ |
| 场景2：市场新品布局类 | ✅ | ✕ | ✅ | ✅ | ✅ |
| 场景3：存量产品迭代升级类 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 场景4：超高原创空白赛道创新类 | ✅ | ✕ | ✕ | ✅ | ✅ |
| 轻量化场景：纯技术改造/小型内部工具 | ✅ | ✕ | ✕ | ✅（精简） | ✅（极简） |

## 推荐编制顺序

1. **PROJECT_PROPOSAL**（所有项目起点，宏观立项）
2. **URR 与 / 或 CAR**（按项目场景择一、择二或豁免）
3. **SOFTWARE_SPEC**（承接前置调研结论，需求正式冻结）
4. **SYSTEM_ARCHITECTURE_DESIGN_SPECIFICATION**（承接 SRS，技术架构定稿）
5. 进入下游：数据库设计、接口设计、详细设计、编码开发

## 文档编号规则

统一格式：`PRJ-{文档类型码}-{业务码}-{年份}-{月份}-{当月流水号}`

| 文档 | 文档类型码 | 示例 |
| ---- | ---- | ---- |
| 项目立项报告书 | PIR | PRJ-PIR-RD-2026-05-001 |
| 用户需求调研报告 | URR | PRJ-URR-RD-2026-05-001 |
| 竞品分析报告 | CAR | PRJ-CAR-RD-2026-05-001 |
| 软件需求规格说明书 | SRS | PRJ-SRS-RD-2026-05-001 |
| 系统架构设计说明书 | SADS | PRJ-SADS-RD-2026-05-001 |

## 使用建议

1. **场景先行**：依据项目实际场景对照"项目场景与文档矩阵"裁剪文档清单，禁止无依据凭空编写
2. **占位符配套**：填写正文前对照同名 `-PLACEHOLDER.md` 清单，确保所有 `{{...}}` 取值准确
3. **评审冻结**：SRS、SADS 评审通过后即冻结基线，变更需走评审流程并同步修订全部下游文档
4. **版本控制**：每次修订更新文档末尾的"修订记录"表，保留历史版本便于追溯
5. **场景定制**：互联网产品侧重性能/并发/扩展性；企业级产品侧重安全/合规/可维护性；嵌入式/IoT 侧重资源占用/实时性；大数据/AI 侧重吞吐/时延/算力
