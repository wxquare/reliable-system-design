# Reliable System Design · 可靠系统设计

从业务建模、架构决策到生产实践。

面向后端工程师、技术负责人和架构师。当前书名《系统设计方法与案例分析》，围绕权威事实、职责边界、未知结果与故障恢复，学习设计、验证和演进复杂系统的方法。

## 阅读入口

- [前言与阅读路线](src/README.md)
- [完整目录](src/SUMMARY.md)
- [迁移对照](docs/migration/manifest.json)

第一篇 01–08 讲基础与可靠性机制，第二篇 09–15 讲电商实战，第三篇 16–19 讲跨领域系统。

## 本地运行

依赖 Python 3.9 或以上和 mdBook 0.5.2。Python 检查只用标准库。依次运行 make check、make test、make build。make serve 提供预览。

实验说明见 labs/README.md。本地仓库尚未发布，未配置远端。公开许可尚待权利人确定，见 LICENSE.md。

本地迁移已在 .agents/work/bin/ 安装 mdBook 0.5.2 供 Makefile 自动使用，该二进制不纳入版本控制。其他机器需自行安装同版本 mdBook。
