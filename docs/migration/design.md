# 《可靠系统设计》独立项目与书稿迁移方案

中文评审稿，基于当前 hexo 工作区。下文均为设计建议，未创建仓库、改动书稿或切换发布。

**第一期交付范围**涵盖章节重排、19 个文件重命名、按三篇建立实体目录，以及配套的导航、交叉引用、旧地址和校验工具迁移。仅在独立仓实施，技术正文和样例保持原意与章内顺序。

## 1. 项目定位与首版边界

推荐项目名 **Reliable System Design · 可靠系统设计**，副标题为「从业务建模、架构决策到生产实践」。拟建仓库 `wxquare/reliable-system-design`，主分支 `main`。GitHub 首页先使用项目名，标明当前在线书名《系统设计方法与案例分析》。正式更名时再同步书籍配置、前言和导航。

> 面向有数据库、并发和服务开发基础的后端工程师与技术负责人。沿一笔交易从展示、计价、预占到履约的过程，学习怎样确定成功条件、找到可信记录、处理未知结果，并用故障推演和可运行样例检验设计。通过搜索、统计、Feed 与即时通讯，比较这些方法在其他业务中的适用边界。

第一次访问就让读者能找到「订单请求超时，能不能重试，库存何时可以释放」的答案。项目特色是将业务承诺、数据模型、决策依据和恢复证据放在同一案例中。工程师可直接查实现与失败分支，技术负责人可据此组织评审。面试和培训复用已有案例，首版不引入题库。

| 决策 | 独立首版 | 后续可单独立项 |
|---|---|---|
| 正文 | 仅调整编号、导航指代、链接与兼容锚点，保留技术论述和示例 | 补跨章案例、提炼通用方法 |
| 导航 | 第一期完成三篇重排，连续编号 01–19，附录 A–C 保留 | 评估标题精简与长章拆页 |
| 文件 | 三个编号篇目录，章节采用两位全书章号加英文主题 | 维护历史地址映射 |
| 构建 | 复用 mdBook、Python、Mermaid，验证工具归书仓 | 优化页内导航、图表放大与打印排版 |
| 发布 | 新仓独立构建与验证，博客保留访问入口 | 完成线上切换后移除博客的书稿构建职责 |

**首版成功标准**是从新仓干净检出即可阅读、构建、验证和发布，完全不需要博客或另一部书的源码。迁移期间只有一个可编辑的正文来源。

## 2. 首页与阅读路线

仓库根 README 第一屏放项目名、上方短文、在线阅读、从一个问题开始、参与纠错。第二屏提供以下路线，实施时链接到章节或具体小节。后面放本地预览、验证范围、版本、来源和许可。前言 src/README.md 服务在线读者，src/SUMMARY.md 继续决定翻页顺序。根 README 不再维护完整目录副本。

| 读者的问题 | 建议顺序（新章号） | 读完应能完成 |
|---|---|---|
| 技术方案怎么评审 | 1 → 2 → 3 → 4 | 给出领域边界、关键表和含回滚条件的决策记录 |
| 下单超时怎么办 | 13.2 → 14.2 → 14.4.3 → 14.5.4 → 5.3 | 说明何时查单、重试、释放或人工介入 |
| 重启后怎样继续工作 | 6 → 7 → 5 → 8 | 区分流程状态、任务执行权、消息交付和权限撤销 |
| 高流量下哪些结果可延迟 | 10 → 9 → 17 → 16 | 为不同读路径写明新鲜度、失效窗口和恢复方式 |
| 怎样完成一次电商交易 | 9 → 10 → 11 → 12 → 13 → 14 → 15 | 画出从报价到履约的资源交接，推演大促失败 |
| 如何做连续读取 | 18 → 19 | 比较 Feed 分页和消息补拉的不同保证 |

首版更新侧栏分组与翻页顺序，保留现有主题。后续可用主题脚本从已有标题生成桌面页内目录，移动端折叠。用新第 14 章长文、第 17 章多案例和第 8 章 SQL 做样本，在 390px 与 1440px 视口检查深浅主题、表格和代码局部滚动、图表可读性及锚点定位。优先解决长文定位，再考虑拆页。

## 3. 完整目录与逐章迁移

第一期在独立仓库完成三篇、19 章重排。新章号连续为 01–19，篇名作为 SUMMARY 的分组标题，篇内不重新起号。博客原仓继续作为旧版基线，原有编号规范只在独立仓的 AGENTS.md 中按新目录调整。保留三个附录的位置，不增加空章。

| 篇 | 新章号 | 旧章阅读顺序 | 编排理由 |
|---|---|---|---|
| 一　系统设计基础与可靠性机制 | 01–08 | 1 → 4 → 2 → 3 → 9 → 7 → 8 → 15 | 从建模、实现和生产治理，进入消息交付、持久流程、任务接管与权限隔离 |
| 二　电商系统设计实战 | 09–15 | 12 → 10 → 20 → 19 → 5 → 6 → 14 | 从搜索、商品详情到结算、计价、库存与订单，以秒杀综合检验交易链路 |
| 三　跨领域系统设计 | 16–19 | 11 → 13 → 17 → 18 | 用短链接、准实时统计、Feed 和即时通讯比较海量映射、流式计算、内容分发和消息同步 |

搜索与商品缓存沿用商品场景，紧接着由交易准备章串联展示与购买承诺。准实时统计同时覆盖销量榜、广告指标和海量行为，放入第三篇便于比较跨业务的准确性与时效要求。

以下原文件相对 `books/reliable-system-design/src/chapters/`，目标相对 `src/`。文件名使用两位新章号与英文主题，书内标题用自然数。下表按新导航顺序排列。

| 新章 | 旧章 | 主题（沿用原题） | 原文件 | 首版目标文件 |
|---|---|---|---|---|
| 01 | 01 | 系统设计与架构：建模、决策与演进 | `01-system-design-guide-methodology.md` | `01-foundations/01-system-design.md` |
| 02 | 04 | 常用数据建模：表的职责、结构选择与案例组合 | `04-data-modeling-evolution.md` | `01-foundations/02-data-modeling.md` |
| 03 | 02 | 编码、重构与 Code Review：让架构意图落到代码 | `02-coding-principles-design-patterns.md` | `01-foundations/03-coding-and-review.md` |
| 04 | 03 | 生产系统治理：可靠性保障、韧性设计与持续演进 | `03-production-resilience-safeguards.md` | `01-foundations/04-production-reliability.md` |
| 05 | 09 | 可靠异步处理：通用方法与三个业务案例 | `09-reliable-async-processing.md` | `01-foundations/05-reliable-messaging.md` |
| 06 | 07 | 业务生命周期设计：状态迁移、持久化等待与故障恢复 | `07-long-lifecycle-business-process.md` | `01-foundations/06-business-lifecycle.md` |
| 07 | 08 | 任务调度与可靠执行：条件领取、租约隔离与检查点恢复 | `08-task-scheduling-reliable-execution.md` | `01-foundations/07-task-scheduling.md` |
| 08 | 15 | 配置管理与权限隔离：从 MySQL 最小实现到多团队 Agent 实战 | `15-configuration-access-control.md` | `01-foundations/08-configuration-and-access.md` |
| 09 | 12 | 搜索系统设计：从更新可见到查询优化与索引重建 | `12-data-flow-complex-read.md` | `02-ecommerce/09-search.md` |
| 10 | 10 | 商品详情缓存系统设计：从多级缓存到热点保护与一致性控制 | `10-product-detail-cache-system.md` | `02-ecommerce/10-product-cache.md` |
| 11 | 20 | 商品发现与交易准备：搜索、详情、购物车与结算 | `20-ecommerce-discovery-checkout.md` | `02-ecommerce/11-discovery-and-checkout.md` |
| 12 | 19 | 营销与计价系统：权益约束、价格承诺与资损控制 | `19-marketing-pricing-system.md` | `02-ecommerce/12-marketing-and-pricing.md` |
| 13 | 05 | 库存系统设计：并发预占、流水记账与库存准确性 | `05-inventory-system-reliable-write-invariants.md` | `02-ecommerce/13-inventory.md` |
| 14 | 06 | 订单系统设计：从跨域协作到订单状态收敛 | `06-order-system-cross-domain-transaction-orchestration.md` | `02-ecommerce/14-order-processing.md` |
| 15 | 14 | 秒杀系统设计：从网关限流到排队削峰与受控创单 | `14-high-concurrency-hotspot-governance.md` | `02-ecommerce/15-flash-sales.md` |
| 16 | 11 | 短链接系统设计：唯一身份、海量映射与可控跳转 | `11-short-link-system-design.md` | `03-case-studies/16-short-links.md` |
| 17 | 13 | 准实时统计系统设计：销量榜、广告指标与海量行为处理 | `13-near-real-time-statistics.md` | `03-case-studies/17-near-real-time-analytics.md` |
| 18 | 17 | Feed 流系统设计：推拉混合、连续分页与权限收敛 | `17-feed-timeline-system.md` | `03-case-studies/18-feed.md` |
| 19 | 18 | 即时通讯系统设计：弱网、多端与万人群下的消息可靠性 | `18-instant-messaging-system-design.md` | `03-case-studies/19-instant-messaging.md` |

原第 16 章访问控制已并入原第 15 章，统一进入新第 8 章。新第 16 章是短链接。历史编号必须结合来源版本、文件和主题识别。此前设想的「事务与一致性」专章涉及新增正文，首版先用第 2、5、13、14 章组成专题路线，后续再评估独立成章的必要性。

## 4. 独立仓库布局与工程迁移

独立仓库根目录同时作为 mdBook 根目录。篇目录用 01、02、03 标识顺序，每篇直接放置章节文件，文件前缀按全书连续编号。SUMMARY.md 中三组标题与实体目录一一对应，组内顺序和文件排序一致。前言置顶，附录置后，不创建篇首页或额外章节。

```text
reliable-system-design/
├── README.md                 GitHub 入口与快速开始
├── CONTRIBUTING.md           纠错、验证和评审流程
├── CHANGELOG.md              版本、迁移与兼容说明
├── AGENTS.md                 本项目唯一协作规范
├── LICENSE.md                各类材料的许可范围
├── THIRD_PARTY_NOTICES.md    第三方资源来源和声明
├── book.toml
├── Makefile                  常用命令入口
├── .gitignore
├── src/
│   ├── README.md
│   ├── SUMMARY.md
│   ├── 01-foundations/
│   │   ├── 01-system-design.md
│   │   ├── 02-data-modeling.md
│   │   ├── 03-coding-and-review.md
│   │   ├── 04-production-reliability.md
│   │   ├── 05-reliable-messaging.md
│   │   ├── 06-business-lifecycle.md
│   │   ├── 07-task-scheduling.md
│   │   └── 08-configuration-and-access.md
│   ├── 02-ecommerce/
│   │   ├── 09-search.md
│   │   ├── 10-product-cache.md
│   │   ├── 11-discovery-and-checkout.md
│   │   ├── 12-marketing-and-pricing.md
│   │   ├── 13-inventory.md
│   │   ├── 14-order-processing.md
│   │   └── 15-flash-sales.md
│   ├── 03-case-studies/
│   │   ├── 16-short-links.md
│   │   ├── 17-near-real-time-analytics.md
│   │   ├── 18-feed.md
│   │   └── 19-instant-messaging.md
│   └── appendix/             glossary.md、references.md、tooling.md
├── images/                   核实来源后的图表源文件
├── mermaid-init.js
├── mermaid.min.js
├── labs/README.md            样例边界、测试实例与运行说明
├── tools/                    构建、静态检查、示例验证
├── tests/                    单元测试、导航和渲染回归
├── docs/migration/           路径清单与兼容约定
└── .github/                  校验、发布、Issue 与 PR 模板
```

### 文件归属与处理方式

下表以 B 代指现有 books/reliable-system-design。未列入清单的博客材料不自动导入。技术说明和工具路径的调整与任何正文编辑分开提交。

| 当前来源 | 新位置或去向 | 迁移要点 |
|---|---|---|
| B/src/README.md、SUMMARY.md | src/ 同名文件 | 按三篇新顺序重排，同步前言结构图、路线、显示编号和链接 |
| B/src/chapters/ | src/01-foundations/、src/02-ecommerce/、src/03-case-studies/ | 按第 3 节逐文件移动并改名，原目录不留正文副本 |
| B/src/appendix/ | src/appendix/ | A、B 改章号、节号与链接。C 单独更新新根目录命令、CI 与验证入口，保留历史实验原始环境 |
| B/images/ | images/ | 逐个核对现有 14 个文件的实际引用、来源及公开范围。检查生成站能加载被引用资源 |
| B/book.toml | book.toml | 修改预处理器、仓库链接和重定向目标。保留站点前缀、显式编号与搜索配置 |
| B/mermaid*.js | 根目录同名文件 | 保留版本和声明，验证主题切换，无需同时更换渲染器 |
| tools/mermaid-preprocessor.py | tools/mermaid-preprocessor.py | 配置改用 python3 tools/mermaid-preprocessor.py，CI 缺少预处理器须失败 |
| tools/check-reliable-system-design.py | tools/check_book.py | 去掉仅允许 chapters/ 的解析与路径限制，按 SUMMARY 核对三目录及 8、7、4 章分布。阈值和例外跟随主题迁移（数据建模 02、配置 08、订单 14、秒杀 15、短链接 16、Feed 18） |
| tools/test_check_reliable_system_design.py | tests/test_check_book.py | 调整导入、测试夹具、路径断言，检查 01–19 连续且与三篇顺序一致 |
| B/scripts/verify_examples.py、test_verify_examples.py | tools/verify_examples.py、tests/test_verify_examples.py | 去掉 parents[3]，统一定位 src、02-ecommerce/13-inventory.md及检查器 |
| tools/verify-configuration-examples.py | tools/verify_configuration.py | 定位 src/01-foundations/08-configuration-and-access.md，保留专项字数及 SQL 行为检查 |
| tools/verify-rate-limit-examples.py | tools/verify_rate_limit.py | 定位 src/02-ecommerce/15-flash-sales.md，保留独立 Redis 与临时工作目录 |
| B/labs/README.md | labs/README.md | 校正运行目录，样例继续从 Markdown 提取，不复制 SQL/Lua |
| test/reliable-system-design-*.test.js | tests/ 或留在博客 | 迁出书稿治理、主题和归档排除断言，博客路由断言留原仓。沿用 jsdom 测试时显式声明 Node 开发依赖和锁文件 |
| B/.gitignore、根级忽略规则 | .gitignore | 忽略 book/、.agents/work/、.agents/worktrees/、缓存及本地依赖 |
| B/archive/ | 旧仓冻结版本中留存 | 默认不导入新仓。检查旧跳转仍有目标，归档不进入站点、搜索、打印 |
| 根 AGENTS.md、package.json、部署工作流 | 提取书稿所需部分 | 不复制 Hexo、AI 书稿、博客发布分支及无关协作约束 |

博客保留 scripts/legacy-post-alias.js、首页与书单入口。tools/stage-books.js、tools/pre-commit-check.sh、package.json、.github/workflows/deploy-site.yml 和对应 test/ 用例需要在切换时一起调整。保留 AI 书和博客原有构建。新仓不纳入 public/、book/、.deploy_git/ 或任何临时工作记录。

## 5. 第一期重排的实施顺序与验收

**保留技术内容，仅调整重排必需的编号、导航和引用。** 原 6.4.3 对应新 14.4.3，原订单章指向库存的链接目标由 `05-inventory-system-reliable-write-invariants.md#inventory-mysql-baseline` 改为 `13-inventory.md#inventory-mysql-baseline`。示例业务编号、参考文献序号、表字段、SQL、Lua 和代码中的数字均不随章号替换。

1. 固定来源提交，按第三节建立旧路径、旧编号、主题、新路径、新编号、旧 URL 与校验值对照。对旧版先导出标题、显式锚点、自动锚点和图表清单。校验新编号连续、目标唯一、主题无遗漏。
2. 导入原稿后单独提交文件移动，再从原始映射一次生成新编号，避免 02 → 03 → 04 的连锁替换。同步三篇导航、前言、附录、一级至三级标题编号、图表编号、章内引用与跨章链接。按主题核对“上一章”“下一章”等相对指代，必要时改为具体章号，正文段落不重新编排。
3. 旧图号不能直接按章号替换。例如原订单章混有图 18-x 与图 6-x，按图实际所属文件及出现顺序统一为图 14-x，逐项核对图注和正文引用。有歧义的历史指代单列复核，禁止猜测。前言导航图中的章号单独更新。
4. 先从旧引用文件所在目录解析目标，再分别映射引用方与目标方，按新目录重新计算相对路径。保留查询串和稳定语义锚点，为随节号变化的自动锚点建立对照。原 13、14、17 章（新 17、15、18）中指向历史 16-security-access-control-resource-isolation.md 的链接都应逐条核对并改指 `../01-foundations/08-configuration-and-access.md` 的对应位置。旧第 16 章不能跳到新短链接章。
5. 对照原稿核验每一处变更，只放行编号、链接、导航指代及锚点清单中的差异。独立比对示例代码与技术图内容，除已登记的导航编号外不得变更。重新按主题绑定字数、标题数和专项验证，防止订单的下限误套到新第 6 章。
6. 从三篇侧栏按顺序走完 19 章，检查跨篇翻页 08→09、15→16 和末章到附录 A。比对打印版顺序、搜索结果、正文交叉引用及旧链接。新仓整体通过后才切换，旧仓目录在此之前不动。

| 链接来源 | 独立仓中的相对路径示例 |
|---|---|
| 前言或 SUMMARY 指向搜索 | `02-ecommerce/09-search.md` |
| 订单指向同篇库存 | `13-inventory.md#inventory-mysql-baseline` |
| 订单指向第一篇可靠异步 | `../01-foundations/05-reliable-messaging.md#async-methods` |
| 附录指向第三篇准实时统计 | `../03-case-studies/17-near-real-time-analytics.md` |
| 第三篇正文指向术语表 | `../appendix/glossary.md` |

### 公开地址契约

拟保留 `https://wxquare.github.io/reliable-system-design/`。该地址是迁移目标，需实测 GitHub Pages 配置及博客实际路由。现 book.toml 有 113 条重定向，需逐条复用旧入口，按目标解析后直接改到最终页。另为 19 个现用章节地址建立兼容入口，按来源去重并检查冲突、循环与多跳。

| 入口例子（相对书站） | 预期结果 |
|---|---|
| chapters/06-order-system-cross-domain-transaction-orchestration.html | 02-ecommerce/14-order-processing.html |
| chapters/15-configuration-management.html | 01-foundations/08-configuration-and-access.html |
| chapters/16-security-access-control-resource-isolation.html | 01-foundations/08-configuration-and-access.html |
| part02/19-ecommerce-order-fulfillment.html | 02-ecommerce/14-order-processing.html |
| 博客 /system-design/18-inventory-system-design/ | 博客别名直接指向 /reliable-system-design/02-ecommerce/13-inventory.html |

浏览器验证旧 URL 带 #片段的落点，检查实际可见目标，不能只看 HTTP 成功。若默认跳转丢失片段，采用构建生成的兼容页保留原查询串和片段，已变更的锚点按显式对照转换。指向旧 GitHub 仓库 Markdown 的链接无法靠 Pages 跳转修复，保留旧仓版本标签和迁移说明，主动更新自有引用。


## 6. 独立构建和验收

以当前附录 C 的 mdBook 0.5.2、Python 3 和随仓 Mermaid 11.6.0 为迁移基线，迁移时不顺带升级。下列为拟提供的命令接口，尚未实现。Makefile 只封装命令，贡献指南同时给出直接调用方式。

| 命令 | 验收内容 |
|---|---|
| mdbook serve | 从新仓根启动，不依赖父目录、Hexo 或 npm 全站安装 |
| make check | 导航、章号、字数、标题、结论、围栏、术语与本地链接。沿用现有错误与警告的区别 |
| make test | 校验器和提取器测试、完整 JSON、库存 DDL/Lua 存在性、配置专项静态验证、主题脚本测试 |
| make integration | 在显式指定的专用实例执行第 13 章 MySQL/Redis、第 15 章 Redis、第 8 章 MySQL 用例。无环境时清晰报告未执行 |
| make build | 生成 book/，核对页面、静态资源、搜索索引、打印和历史跳转 |
| make smoke | 用浏览器验证正文可读、Mermaid 渲染、主题切换、旧路径和锚点落点 |

PR 默认运行静态校验、测试和构建。受信任的发布流程运行隔离集成和浏览器回归，记录工具版本与通过范围。第 8 章须使用专用 MySQL socket，第 15 章使用私有 Redis socket，库存测试复用专用环境约束。不把教学骨架标记为已运行。正式部署使用同一次通过校验的构建产物。验证流程无发布写权限。

## 7. 迁移、发布与回退

### 来源和历史

当前工作区仍有未提交变更，包括旧第 15、16 章删除、新第 15 章与专项工具未跟踪。直接从 HEAD、远端分支或仅从 git ls-files 导出可能遗漏现稿。实际迁移先核对待纳入文件，在原仓形成经确认的基线提交并记录 SHA。禁止把无关工作区修改批量带入。未完成前仅可做本地预演。

建议用**经核查的单次快照**初始化新仓，在来源说明中保留原仓、提交、贡献者及许可信息。原仓历史仍可查。若需要逐行追溯，可另行评估筛选历史的方式，先核查历史路径与材料公开范围，避免将博客、归档和生成物一并引入。对于迁移窗口内的新稿，以原仓为准，最后补一次差异并重新验收。切换后仅接受新仓正文 PR。

### 版本里程碑

| 阶段 | 交付 | 通过条件与回退 |
|---|---|---|
| 基线 | 原仓 SHA、章节和资源清单、URL 对照 | 19 章、3 附录、前言、导航共 24 个活动 Markdown 文件齐全。未齐则不导出 |
| 私有预演 v0.1 | 新仓布局、三篇分目录、章节重排、文件改名与连续编号、校验工具、工程文档 | 新目录干净检出可独立构建。失败时丢弃预演结果，原站不动 |
| 候选版 v0.9 | 许可、贡献入口、页面预览、链接和验证报告 | 预览使用隔离地址或本地同前缀模拟。19 章目录、前后翻页、打印顺序和交叉引用一致，所有差异可解释，核心阅读路径可走通 |
| 公开首版 v1.0 | 公开仓库、版本标签、阅读站、发布说明 | 入口唯一，旧链接可访问，发布和回退演练均通过 |
| 后续 v1.x | 针对勘误、索引、阅读主题分批更新 | 每项单独审查。新增章节另行评审 |

### 站点切换

现博客会将书稿的 book/ 复制到 public/reliable-system-design/，随后部署整个 public/ 到 master。即使仓库已经拆分，同一路径也不能让两条流程长期同时发布。

1. 准备旧站最后一次成功发布的提交、构建产物和工作流配置。冻结短期合入，核对最后差异。新仓先仅构建预览。
2. 在博客仓准备配套变更，解除对书稿本地源码、检查和 stage 的依赖，保留 AI 书、入口和历史别名。先在隔离环境验证博客整站构建。
3. 安排同一切换窗口，停止旧站对此路径的输出，启用独立仓项目站并验证实际前缀。用首页、旧章节深链、历史 Part、15/16 合并、博客入口、搜索和打印作为探针。再次发布博客，确认新书站仍正常。
4. 如果项目站无法稳定接管同一路径，暂由博客获取新仓固定版本的已验证静态产物发布，校验版本与摘要，不复制正文。此时由博客独占发布，仓库已独立，托管切换暂缓。
5. 若站点不可用或关键深链回归，暂停新发布，恢复旧站固定产物与原发布配置，再验证同一组探针。回退只切换发布版本，不双向同步源文件。首版稳定后才在原仓单独处理活动源码退役，保留历史及迁移指引。

### 社区与许可

- 首版 README 说明适用读者、当前书名、阅读路线、运行依赖、已验证范围和问题反馈。CONTRIBUTING 说明如何定位一章、复现问题、运行检查、更新引用。
- Issue 模板区分错字与断链、技术争议、可复现样例、新案例提议。技术问题要求章号、节号、版本、条件与证据。小改动可直接 PR，新增案例先说明与现有章节的分工。
- 正文和原创建图可考虑 CC BY-SA 4.0，原创代码与工具可考虑 MIT。最终许可由权利人确定。逐项核对引用、第三方图片、Mermaid 资源和现有脚本声明，例如 mermaid-init.js 已有 MPL 2.0 文件头，保留原声明。明确正文代码块适用范围，未确认材料先排除并登记。
- 首版发布说明列出来源提交、三篇新目录与旧章号对照、文件名对照、可用验证、已知编辑遗留问题。后续优先收集读者找不到的内容、无法复现的例子和需要证据的技术争议。

## 8. 评审结论

第一期交付三篇 19 章的独立项目。以第 3 节映射为准，一次完成重排、改名与分目录，按 8、7、4 章验收。读者能沿旧链接到达同一段内容，贡献者能从干净检出开始验证修改，维护者能独立发布并回退。正式改书名、调整字数门槛和重写案例留到后续编辑评审。
