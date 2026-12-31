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

## 自动发布阅读站

推送到 main 后，GitHub Actions 自动运行检查、测试和构建。全部通过后，将同一次构建产物推送到公开静态仓库 wxquare/reliable-system-design-pages，由 GitHub Pages 更新在线阅读站。PR 和其他分支仅检查，不发布。过期提交自动跳过，部署任务串行运行。

部署使用只对静态站点仓库有写权限的专用 Deploy Key。私钥保存在源码仓库的 PAGES_DEPLOY_KEY Secret，GitHub SSH 主机公钥保存在 PAGES_KNOWN_HOSTS Variable。无需授予对博客或其他仓库的写权限。

可以在 Actions 页手动运行 Check and deploy book 重新检查与发布 main。make publish 仍提供本地手动发布方式。发布标识见站点 build-info.json，可对应来源提交。原博客及其发布流程不参与。
