<img src="assets/hero.svg" alt="你的判断，值得押上什么？把与多数人的分歧和证据的强弱交叉看，再单独判断是否值得行动。" width="100%">

**中文** · [English](README.en.md)　｜　[安装](#安装)　[五个示范](skills/non-consensus/references/examples.md)　[实测](evals/results-2.0.md)　[变更记录](CHANGELOG.md)

# 非共识

**“供应商说订单是上期的三倍，能写消费者开始买单了吗？”**

我会先问，**多出来的订单里，有多少是同款补单？**

一家品牌试了三款产品，每款下一笔首单。另一家只做一款，上市后补了两次货。供应商的账上都是三笔订单。前一家甚至可能还没卖给消费者一件。

这是一个帮你发现和检验判断的 Skill。把材料、你相信的那句话、你正准备做的决定，任选一个交给它。它会找出能让你改口的那条证据。多数人看对了，也能直接确认。

## 从一句话追到一张表

<img src="assets/demo-zh.gif" alt="虚构示例。上期 70 笔首单、30 笔补单。本期 A 多了 200 笔首单，B 多了 200 笔补单，两者总数都是 300。" width="100%">

上图是两种假设。若增长来自更多品牌试水，先看新款首单。若增长来自持续销售，先查同款补单，再对照终端销量、渠道库存和退货。**分清这两种情况，采访对象就变了。** 前者要找试过又没上市的团队，后者要找一次又一次补货的经销商。

分歧也可能藏在幅度里。十个人都说“提速有用”，有人预计每单省两秒，有人预计省两分钟。要是省三十秒才够回本，问一句“你看好提速吗”就白问了。

## 安装

选用一种语言、一种安装方式。技能运行只需 Markdown 文件，不要求安装 Python，不会主动写入个人记录或安排提醒。

### 复制完整目录

使用本版本源码时，复制 [skills/non-consensus](skills/non-consensus) 整个文件夹。使用单语言 ZIP 时，解压后直接复制里面的 `non-consensus`。保留 `SKILL.md`、`references/` 和 `lenses/` 的相对位置。英文版改用 [non-consensus-en](skills/non-consensus-en)。

| 宿主 | 当前项目内的目标目录 | 检查方法 |
|---|---|---|
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/non-consensus/` | 在项目中用 `$non-consensus` 显式调用 |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/non-consensus/` | 在新会话中查看 `/non-consensus` |
| [Kiro](https://kiro.dev/docs/skills/) | `.kiro/skills/non-consensus/` | 检查 Skills 列表。自定义 CLI agent 另核对 [resources 配置](https://kiro.dev/docs/cli/skills/) |

例如，当前目录为使用它的项目，完整源码已解压在同级的 `non-consensus-skill-2.0.0` 目录时，可按下面的方式给 Codex 安装中文版。若已安装旧版，先把原目录移到技能扫描范围外存档，再换入新版，避免残留旧文件。

```bash
mkdir -p .agents/skills
test ! -e .agents/skills/non-consensus && cp -R ../non-consensus-skill-2.0.0/skills/non-consensus .agents/skills/
```

### Claude Code 插件

在完整源码根目录打开 Claude Code。首次添加本地市场后，按需安装其中一项。

```text
/plugin marketplace add ./
/plugin install non-consensus@chaos-skills
```

英文版的安装命令是 `/plugin install non-consensus-en@chaos-skills`。若已有同名市场，先确认来源和待安装版本。远程市场发布这一版后，第一行可以换成 `/plugin marketplace add chaos-xxl/non-consensus-skill`。本地源码的版本不会自动出现在远端。

安装后开新会话查看命令。不同客户端可能显示 `/non-consensus` 或 `/non-consensus:non-consensus`。市场按语言拆分。直接把仓库根目录作为插件加载时，宿主可能同时扫描两个语言目录。详见 [Claude Code 插件清单](https://code.claude.com/docs/en/plugins/manifest-reference)。

## 试一下

> 这是上季度的访谈和工单。找一条最值得追的反常现象。只能再拿一张表，你会要哪张？看到什么会推翻你的解释？

> 大家都说这个功能能省时间。我想下周开始全量推广。帮我拆开“省时间”和“值得推广”，告诉我哪一步已经有证据，哪一步还要算账。

> 按去年写下的期限复盘。你可以确认我判断对了，也可以指出我在哪一步改了口径。最后给我两句能照读的话。

普通摘要、翻译、润色和目标已定的执行任务，照原请求做。要做判断时，按需组合五种用法。

| 想做什么 | 交付什么 |
|---|---|
| 发现 | 从异常中找出值得追的线索。证据不足时可以有零条可信结论 |
| 审计 | 指出相对谁、在哪个时点、对哪句话有分歧，哪些部分经得起检查 |
| 重构 | 找出双方共享的前提，或者各自想优化的目标，提出双方都能检验的问题 |
| 决策 | 比较照旧、验证、直接做和放弃。验证本身也要算成本 |
| 表达 | 保留证据边界，直接给能用于汇报、写作或复盘的话 |

默认简答。要求完整研究，或面对代价大、难以撤回的选择时，做更深入的核查。要看依据可说 `show-stages`。要交给写作工具可要一份 [Claim Packet](skills/non-consensus/references/output-protocols.md)。最终篇幅听用户的。

## 三个问题，分别回答

1. **谁不同意？** 同一群人，在结果揭晓前，对同一件事有什么预期？没想过、没回复、明确反对要分开。受规定约束的做法，不能单独证明心里怎么想。
2. **谁有更好的证据？** 事实查原始记录，因果查可比对照，预测按当时的期限和指标验收。用来发现线索的异常还需要独立检验。
3. **现在还值得做吗？** 先算谁能获益、还能获益多久、最坏会损失多少。即使看对，机会可能已经过去。即使大家都看对，也可能值得做。

**2.0 的 A/B/C 只评具体命题的证据。** A 充分支持，B 有依据但关键检验未过，C 探索性假设。另有“被反驳”和“未知”。称为“可信非共识”还要证明确有相反多数或实际支配决策的相反假设。分布未知时，四象限先留空。旧分数保留原意，有原始记录再按[新规则](skills/non-consensus/references/grading.md)重评。

## 一个判断会变几次

<img src="assets/lifecycle.svg" alt="六种可观察的状态包括不可见、边缘、争议、转折、共识、价格化或制度化。每个群体都可能跳过或回到某个状态。" width="100%">

当年少数人看对，今天可能已经是共识。有人先看到，有人先做，还有人握着稀缺资源，最后拿到收益的可能是第三方。把时间写进判断，才能在复盘时分清这三件事。

## 往下读

- 从 [SKILL.md](skills/non-consensus/SKILL.md) 进入。八份参考资料按需读取。发现流程里有 [12 种异常和对应查法](skills/non-consensus/references/discovery.md)，审计时可看[分布核查](skills/non-consensus/references/validation.md)和[常见误判](skills/non-consensus/references/pseudo-consensus.md)。
- 涉及特有规则时，另读[持仓](skills/non-consensus/lenses/equity.md)或[高考志愿](skills/non-consensus/lenses/application.md)。实际规则须按具体对象和时间核对。没有收益或录取保证。
- 改技能时用[回归题和盲评工具](evals/README.md)。题目与运行时示范分开。已知题上的表现不能保证真实决策质量或自然触发率。

[MIT](LICENSE) © 2026 Chaos Xue
