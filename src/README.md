# 系统设计方法与案例分析

本书属于 Reliable System Design（可靠系统设计）项目，面向有后端经验的工程师、技术负责人和架构师。先掌握建模、决策与恢复，再沿电商链路推演业务，最后比较跨领域系统的承诺。

## 阅读准备

建议具备数据库事务、接口和并发知识。阅读每章时检查成功条件、事实所有者、未知结果的查询身份，以及恢复后可核验的证据。

## 全书章节

- [第 1 章 系统设计与架构：建模、决策与演进](01-foundations/01-system-design.md)
- [第 2 章 常用数据建模：表的职责、结构选择与案例组合](01-foundations/02-data-modeling.md)
- [第 3 章 编码、重构与 Code Review：让架构意图落到代码](01-foundations/03-coding-and-review.md)
- [第 4 章 生产系统治理：可靠性保障、韧性设计与持续演进](01-foundations/04-production-reliability.md)
- [第 5 章 可靠异步处理：通用方法与三个业务案例](01-foundations/05-reliable-messaging.md)
- [第 6 章 业务生命周期设计：状态迁移、持久化等待与故障恢复](01-foundations/06-business-lifecycle.md)
- [第 7 章 任务调度与可靠执行：条件领取、租约隔离与检查点恢复](01-foundations/07-task-scheduling.md)
- [第 8 章 配置管理与权限隔离：从 MySQL 最小实现到多团队 Agent 实战](01-foundations/08-configuration-and-access.md)
- [第 9 章 搜索系统设计：从更新可见到查询优化与索引重建](02-ecommerce/09-search.md)
- [第 10 章 商品详情缓存系统设计：从多级缓存到热点保护与一致性控制](02-ecommerce/10-product-cache.md)
- [第 11 章 商品发现与交易准备：搜索、详情、购物车与结算](02-ecommerce/11-discovery-and-checkout.md)
- [第 12 章 营销与计价系统：权益约束、价格承诺与资损控制](02-ecommerce/12-marketing-and-pricing.md)
- [第 13 章 库存系统设计：并发预占、流水记账与库存准确性](02-ecommerce/13-inventory.md)
- [第 14 章 订单系统设计：从跨域协作到订单状态收敛](02-ecommerce/14-order-processing.md)
- [第 15 章 秒杀系统设计：从网关限流到排队削峰与受控创单](02-ecommerce/15-flash-sales.md)
- [第 16 章 短链接系统设计：唯一身份、海量映射与可控跳转](03-case-studies/16-short-links.md)
- [第 17 章 准实时统计系统设计：销量榜、广告指标与海量行为处理](03-case-studies/17-near-real-time-analytics.md)
- [第 18 章 Feed 流系统设计：推拉混合、连续分页与权限收敛](03-case-studies/18-feed.md)
- [第 19 章 即时通讯系统设计：弱网、多端与万人群下的消息可靠性](03-case-studies/19-instant-messaging.md)

## 按问题阅读

技术方案评审可从 1–4 章开始。下单超时沿 13 章库存、14 章订单与 5 章异步处理检查。业务流程、执行接管和权限撤销分别见 6–8 章。电商链路沿 9–15 章推进。16–19 章比较映射、统计、分发和即时通讯。

## 使用与参考

示意骨架不代表已完成生产验证。术语、来源与运行边界见附录 A、B、C。完整样例直接从活动 Markdown 提取。
