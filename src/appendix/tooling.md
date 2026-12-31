# 附录 C 工具与构建说明

## 环境与预览

使用 mdBook 0.5.2 与 Python 3 标准库。在项目根运行 make check、make test、make build 和 make serve。构建输出 book/ 不纳入 Git。Mermaid 由 tools/mermaid-preprocessor.py 与随仓脚本渲染。

<a id="代码样例验证"></a>

## 样例与验证范围

make check 验证章节结构、字数、引用、完整 JSON、库存代码块提取和配置专项静态约束。make test 运行提取器与导航回归。完整 SQL、Lua 从正文提取，Go 教学骨架不宣称已执行。

make integration 需要显式指定专用 MySQL、Redis 实例。配置专项使用 python3 tools/verify_configuration.py --help 所列专用 socket。限流使用 python3 tools/verify_rate_limit.py --help。无实例不能将静态检查当成行为验证。

## 迁移与发布

新旧章节对应见 docs/migration/manifest.json。历史 URL 由 book.toml 保留。本地阶段不推送、不部署。公开前仍需确定许可和第三方材料再分发边界。
