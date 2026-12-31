# Reliable System Design · 可靠系统设计

从业务建模、架构决策到生产实践。

面向后端工程师、技术负责人和架构师。当前书名《系统设计方法与案例分析》，围绕权威事实、职责边界、未知结果与故障恢复，学习设计、验证和演进复杂系统的方法。

## 阅读入口

- [在线阅读](https://wxquare.github.io/reliable-system-design-pages/)
- [前言与阅读路线](src/README.md)
- [完整目录](src/SUMMARY.md)
- [迁移对照](docs/migration/manifest.json)

第一篇 01–08 讲基础与可靠性机制，第二篇 09–15 讲电商实战，第三篇 16–19 讲跨领域系统。

## 本地运行

依赖 Python 3.9 或以上和 mdBook 0.5.2。Python 检查只用标准库。依次运行 make check、make test、make build。make serve 提供预览。

实验说明见 labs/README.md。源码仓库保持私有，在线阅读通过独立公开静态仓库提供。公开许可尚待权利人确定，见 LICENSE.md。

本地迁移已在 .agents/work/bin/ 安装 mdBook 0.5.2 供 Makefile 自动使用，该二进制不纳入版本控制。其他机器需自行安装同版本 mdBook。

## 发布阅读站

运行 make publish 会先检查、测试并构建，再推送生成页面到 wxquare/reliable-system-design-pages。该公开仓库仅包含站点产物。源码仓库的现有 CI 继续检查与生成预览，站点发布从已验证的本地版本显式执行，无需在 GitHub 中保存跨仓库凭据。原博客及其发布流程不参与。
