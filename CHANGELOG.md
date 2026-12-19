# Changelog

## 2.0.0 — 2026-12-20

源码版本、插件清单和两个市场条目同步为 2.0.0。中文和英文插件可从 GitHub 分别安装。

### 迁移

- A/B/C 只表示单条命题获得的证据支持。明确反证和缺少依据分别记为「被反驳」和「未知」。分歧、行动、成本、窗口单列。
- 1.x 的 B 可能表示证据缺口，也可能表示行动超出损失上限。旧记录保留版本、日期和原评级。有原始记录再重评，缺原始记录就保留旧标签。依赖旧评分的写作或决策流程应改读具体命题和行动。
- 目录名不变。手动升级时先存档旧文件夹，整体替换，避免遗留已移除的镜片。Claude Code 市场可选中文 non-consensus 或英文 non-consensus-en。

### 本次改动

- 中英文入口、八份参考资料与两份镜片一一对应。修复英文 YAML。按需读取资料，保留五种模式、Lite / Deep、Claim Packet 与 show-stages。
- 按同一条可观察结果比较解释。区分相反判断、未考虑、未回复和受约束的做法。补充完整名单下的上下界、样本入口、发生时点、证据类型与停止验证的条件。
- 重写五个示范，单列九道原题与新增对照题。用相同条件检验时间、价格、分母、改写和行动边界，记录两轮匿名对照的结果与局限。
- 持仓镜片区分申报、成交和回款。志愿镜片区分同轮退档、后续征集和调剂条件。保留历史镜片试验并补充原量表下的解释。
- 更新双语首页和图示，增加离线检查、匿名评测和按语言打包工具。

### English migration note

Evidence grades apply to individual claims. A legacy B may describe a risk limit or an evidence gap. Keep the version and original grade, then reassess from the underlying record. Report the decision separately. Keep the complete skill folder when upgrading. The two marketplace entries install independently.

## 1.6.2 — 2026-12-15

- 撤掉 `lenses/career.md`：实测对核心零增益，且通不过"场景须有外人可查读数"的自检
- 职业五道题保留为核心回归用例；镜片层只留 equity 与 application
- 删除内容仍可从 commit b8d6be9 取回

## 1.6.1 — 2026-12-15

- 镜片层加"适用性自检"：场景须有外人可查的读数，否则不做镜片
- `evals/lens-pair` 记录第二轮实测：职业 Δ0、志愿 Δ+2、股市 Δ+1，说明镜片并非全场景有效

## 1.6.0 — 2026-12-15

- 新增两份场景镜片：`lenses/career.md`（职业路径）、`lenses/application.md`（志愿填报）
- 三个场景的"价格读数"给出对照：估值分位 / 岗位需求 / 录取位次
- SKILL.md 镜片路由改为表格，写清每个场景用什么读数
- `evals/lens-pair` 补两组题目（职业、志愿各五道）

## 1.4.0 — 2026-12-15

- 重做 hero：从"深色卡片四象限"改为收益表。四格表述换成钱去哪：
  非共识且对赚取超额收益、非共识且错只有你一个人亏、共识且对赚取平均收益、共识且错和大家一起亏
- 标题改为「一起亏，还是一个人赚。」；附一句「非共识不保证你更对，它只决定结果归谁」
- 生命周期图同步重做为同一套纸面/表格系统，新增英文版 `lifecycle-en.svg`
- README 中英双版的四象限表述同步改为收益语言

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
