# Changelog

## 1.3.0 — 2026-12-15

- 新增 `.claude-plugin/`：可作为 plugin 安装（`/plugin marketplace add chaos-xxl/non-consensus-skill`）
- README 新增 30 秒演示：中英各一张对话动图，加一张"普通回答 vs 这里"的对照表
- README 定位句改为痛点句（"在你押上资源之前，审一遍这个判断"），概念名退为副标题
- 新增安装前阅读路径，不装也能判断值不值得装

## 1.2.0 — 2026-12-15

- 新增 `references/examples.md`：四段标准输出形状，固定 Lite 的体量与结构
- Lite 压到五字段、五问；十二字段完整包与十五条自检下沉到 Deep
- description 补英文触发短语
- 新增 `evals/cases.md`：九个回归用例，含两个"不该套框架"的边界用例
- 新增 rule 11：改写必须交代增量
- output-protocols 补组织场景（三类分歧、汇报纪律、组织失真）

## 1.1.0 — 2026-12-14

- 前置分流：取舍 / 执行 / 信息不足三类请求不再套框架
- 外部事实状态标注：已核实 / 待核实 / 未知；用户本人经历不得补写
- 升级路径：B→A 的五项条件、升级与降级信号、四种必须停在 B 级的情况

## 1.0.0 — 2026-12-14

首个版本。

- `SKILL.md` 入口：深度路由、五种模式、Claim Packet、自检清单
- `references/`：概念界定、生命周期与来源、发现流程、验证与审计、伪非共识、分级、输出协议
- 中英双 README，MIT License
