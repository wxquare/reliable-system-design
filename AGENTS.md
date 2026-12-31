# 协作规范

只编辑源码，book/ 是生成产物。临时材料放 .agents/work/，worktree 放 .agents/worktrees/。设计分析用中文，执行计划用英文。

三篇分别位于 src/01-foundations/、src/02-ecommerce/、src/03-case-studies/，对应 01–08、09–15、16–19。SUMMARY 决定顺序。每章一个一级标题，首节前有本章结论。二级标题默认六个，建模章八个、秒杀章七个，每节三级标题最多六个。保留理论锚点、ADR、失败恢复及正文样例验证，按主题执行迁入的字数和专项校验。

运行 make check、make test、make build。正文规范见 CONTRIBUTING.md。未经用户授权不得更改原博客仓库、推送或部署。
