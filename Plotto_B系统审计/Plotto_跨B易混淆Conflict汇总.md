# Plotto 跨 B 监督问题核验

本轮核验了 **8 项可定位的问题**。在项目原版角色版的 1,852 个 Conflict 及变体中筛查跨 B 的近重复条目，再逐项核对原文和相关链路。每项都标明核验的输入范围。结论针对**仅凭当前输入能否推断唯一的 B**。原书归类来自编排和索引，模型误判率要用实际评测衡量。 [项目原版数据](/Users/hy/Desktop/plotto/Plotto/data/plotto-mf.json) · [原书 B 条款](/Users/hy/Desktop/plotto/Plotto/plotto.txt:852) · [项目对主纲与条目关系的说明](/Users/hy/Desktop/plotto/Plotto/how-to.md:7)

## 近义文本被赋予不同单标签

| 条目与来源 B | 确认的问题 | 对 B 监督的影响 |
| --- | --- | --- |
| **918a · B32 ↔ 1186 · B49** | 两条都写 A 为重建生活、从事值得做的事业而改名，去无人认识他的地方。差异主要是英文措辞。两条都包含崇高理想与假身份。 | 两个标签分别强调隐姓埋名的动机和开展事业的手段。条目里的两项证据同时成立，没有清楚的事件差异支持把两段强制分到不同 B。 [918a](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9940) · [1186](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12357) |
| **3b · B50 ↔ 16a · B2** | 两条都写侦探在押送自己逮捕的女子受审途中爱上她。16a 把逮捕押送和侦探爱上她分成两个节拍。两条还共享后续选项 986。 | 侦探职责与爱情的张力在两条都可读出。核心条目也都没有交代一个由特殊动机推动的具体计谋，无法据此解释为何一篇须判 B50、另一篇须判 B2。 [3b](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1220) · [16a](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1417) |
| **94b · B50 ↔ 844b · B28** | 两条都写 B 的朋友为帮 B 挽回未婚夫，设法把他从另一名女子身边吸引过来。人物目标、行动和手段高度重叠。 | 「帮助重视的人脱困」与「设计行动」在两条都存在。原文提供的主要文本差异包括朋友的形象、婚姻状态与句式，这些差异不足以判定哪个标签应主导。 [94b](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2215) · [844b](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9264) |

## 类别要求的因果证据缺失

| 条目或链路 | 文字已经提供的证据 | 缺失的判别证据 |
| --- | --- | --- |
| **957b · B20 ↔ 960b · B33** | 两条都写将领执着于无关紧要的事，敌军来袭后战败。引擎可重放 `902 → 957b → 919c` 与 `902 → 960b → 919c`，两者的前置、后续文本相同。 | B33 要求出于正当动机暗中抵抗被视为可耻的命令。在核验的 B33 完整三阶段大纲里，看不到这道命令、对命令的判断或抗命动机。共同前后文也没有补足。 [957b](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10307) · [960b](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10343) · [B33](/Users/hy/Desktop/plotto/Plotto/plotto.txt:889) |
| **179a · B11** | 核心写 A 通过心灵感应得知爱人遇险。已重放的 `131 → 179a → 146` 又交代了 A 的感情、爱人遭囚禁和逼婚。 | 这条具体链仍停在危险情境。B11 所依赖的勇气与付出如何作用于危机，三个阶段都未写出。以这条大纲作 B11 的确定标签，模型只能从「恋人遇险」推测。 [179a](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2968) · [146](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2659) |
| **42a、42b · B21** | 42a 写 A 发现 B 爱着别人，42b 写 B 发现 A 自恋。已重放的 `292 → 42a → 315` 增加了 A 对 B 的过度理想化，以及被拒后独居。 | 单条 42a、42b 没有写出先前的错误判断导致了什么困境。在已核验的 42a 三阶段大纲里，误判和后果都有迹象，两者的因果仍未接上。被拒绝本身也可出现在无望的恋情中。 [42a、42b](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1709) · [315](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4217) |
| **539b · B23** | A 从报上得知妻子已和他离婚，条目列出的离婚理由是遗弃。 | 单条文字没有指出谁错判了什么、谁产生了猜疑，或这些判断如何造成纠葛。离婚结果本身不足以确定 B23。 [539b](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6400) |

## 生成器排除了含判别证据的原书引用

**519b · B40。** `519b` 写 A 接到妻子的求救电话并救出她。它单独读起来像 B11，因为 B40 所需的两项义务没有出现。原书恰好把 `519a` 列为它的铺垫。该段明写 A 若离开岗位救妻，就会牺牲自己有义务保护的人命和财产。 [519a 与 519b](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6196) · [B40 原条款](/Users/hy/Desktop/plotto/Plotto/plotto.txt:896)

**已复现。** 项目引擎按数字编号排除和核心相同的引用。以 `519b` 为核心，原书列出的前置是 `519a`、`591`，引擎只提供 `591`。以 `519a` 为核心，原书明确给出的 `519b *-**` 后续同样不会出现在选项里。现有生成器可选的 `591` 只写妻子身陷险境并求救，补不出岗位义务与救妻的冲突。 [591](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6929) · [引擎的选项过滤](/Users/hy/Desktop/plotto/Plotto/js/engine.js:176)

这个例子定位到了具体环节：原书里可找到判别 B40 的证据，核心条目短文本缺这段证据，而生成器又筛掉了含该证据的前置。用默认输出作训练材料，这条原书归类会被继承到语义证据不完整的输入上。
