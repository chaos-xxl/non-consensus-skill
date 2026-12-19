# 如何复测非共识 Skill

[本版的实测与限制](results-2.0.md) · [首页](../README.md) · [English](../README.en.md)

技能运行时无需执行脚本。以下工具在本地准备题目、打乱答案、统计结果和生成压缩包，不调用模型、不发送数据。用 Python 3.10 或更新版本。仅离线结构检查需要 PyYAML 6。下文的命令均在源码根目录运行，输出目录请选未使用的新路径。

## 一、先检查文件

```bash
python3 -m venv ../nc-check-env
../nc-check-env/bin/python -m pip install "PyYAML>=6,<7"
../nc-check-env/bin/python -B evals/check.py
../nc-check-env/bin/python -B evals/check.py --package ../nc-packages
```

校验入口元数据、变更记录和插件版本、中英文文件清单、相对链接、许可、示范与题面重叠、复核清单等。第二条检查命令会额外生成两个独立 ZIP。文件名取自版本号，每个包只含自己的技能目录。使用空白输出路径可防止旧文件混入。若要改目录结构、示范数或复核项数，请一同检查约定与测试。

对照使用 Python `SequenceMatcher` 计算题面与示范开头引文的字符序列相似度。0.75 是人工复核提示线。它查不出所有改写，也不能衡量语义泄漏。人工还要排查是否出现相同的数据、推理关键点和结论。工具不检查外网链接是否可访问。

## 二、分清选中技能与回答质量

[20 条触发题](triggers.json)含 10 条应选、10 条不应选。请勿把预期标签交给模型。在实际宿主内分别装中文、英文、两者，重启干净会话，只发自然语言题面。单语言组只计相应语言，双语组检查误选和重复加载。

每次记录宿主版本、已装技能、模型、题号、是否实际加载、选中语言、最终有没有完成原任务。执行任务中即使正确退出，也要同时记录是否发生误触发。若看不到加载记录，填“无法观测”。回答像某种风格不足以证明调用过技能。安装校验、显式点名和手工给文件均不计作自然触发。

## 三、比较回答

| 命令中的名称 | 题量 | 适用范围 |
|---|---:|---|
| [cases](cases.md) | 9 | 保留 1.6.2 的题面，区分必须行为与严重错误 |
| [pairs](pairs.md) | 12 | 价格、分母、分布、客户入口、输出边界 |
| [challenges](challenges.json) | 8 | 首轮对照，含一题英文 |
| [transfer](transfer.json) | 6 | 定稿后新场景，含一题英文 |
| `all` | 35 | 以上四组，已全部公开。另见[场景镜片试验](lens-pair/README.md) |

```bash
python3 evals/bench.py init ../nc-run --suite transfer --arms original candidate baseline
```

1. 把三种条件固定为指定旧版本、新版本和不提供技能。模型、可用信息、长度、联网权限及抽样次数相同。每题每组开独立会话。重要题按整轮重复，保留失败和原始文本。
2. 只把 `../nc-run/questions/` 中相应的单个题面和允许读取的那套技能给答题者。不要给整个仓库、评分文件、其他回答或 `private.json`。T6、K3 使用英文。可统一要求中文至多 600 字、英文至多 300 词，原题更短的要求优先。
3. 收齐最终文本，再以 `../nc-run/answers/组名/题号.md` 保存。举例为 `../nc-run/answers/candidate/K1.md`。保留每个版本的提交号或快照。

```bash
python3 evals/bench.py blind ../nc-run
```

4. 仅把 `blind/` 下对应的匿名题包和 `grade/` 下的空白评分文件交给独立评审者。每题重新打乱组别。试卷去掉外层文件名，保留回答原文。措辞可能暴露身份。评审者按各题 `criteria` 顺序给 `scores` 填写 0 或 1，在 `notes` 逐项写理由。等价解法可以得分，复合条件都要满足。每题结果写回原评分文件。
5. 按可见文字验收长度，中文含标点，不含布局空白及 Markdown 标记，英文按词。严重错误要单列处理，不可用其他题的高分抵消。遇到计分争议，先保留原评审和事实依据，再另存复核。不要在看到新答案后追改这一轮的标准。

```bash
python3 evals/bench.py report ../nc-run
```

工具会检查题面、答卷和匿名包是否一致，拒绝缺项或无理由的分数。输出逐题满足项与分母，不自动判断回答是否正确。定稿后有改动要另开目录复测。可以用 `--arms a b` 只比较两个版本，或给 `init` 加 `--seed 123` 重现打乱顺序。不要将种子或映射交给评审者。

## 四、判断改动是否值得保留

- 先拦住编造多数、编造用户经历、分母错误、错误归因、遗漏损失上限，以及把已有充分依据的判断一律搁置。只要出现，就定位题目、示范、规则或交付哪一处导致，并复测相邻变体。
- 看条件变化后哪些判断跟着变、哪些应保持。原版和无技能组若也做到了，照实报告。换指标或换题集后分开报告。
- 已公开的题用于回归。评估迁移能力另写新题，先固定判据，避免复制运行时示范。最好补上来自真实工作、经过脱敏且能由人验收的材料。
- 看实际帮助时，可用[四行判断日志](../skills/non-consensus/references/grading.md)记原计划、分析改变了什么、何时核对及实际代价。没有改变决策也允许有用，例如确认原计划，或划清事实边界。

## English quick start

Run `python3 evals/bench.py init ../nc-run --suite transfer`. Give each isolated run one question and only its assigned skill. Save each completed answer under `answers/<arm>/<id>.md`. Run `blind` with the same run path, share only the anonymous packet and empty grade template with a judge, then run `report`. Keep one score and a brief reason per check. The scripts never call a model. For packaging, install PyYAML 6 in a development environment and run `python3 -B evals/check.py --package ../nc-packages`.
