# Plotto 首组对比学习大纲 T2–T5

以《退潮以后》为基准，使用项目的 `outlineText` 导出五份大纲。每份的 LEAD-UP、MAIN CONFLICT、CARRY-ON 各是一条带编号的原书 Conflict。一个 Conflict 可以包含多个事件，导出时用 `·` 相连。局部 P 按完整的 Conflict 编号及变体记录。

| 样本 | 主纲 ABC | 局部 P（前置 → 核心 → 后续） | 局部 b |
| --- | --- | --- | --- |
| S1 基准 | A2 / B23 / C2 | `420 → 542 → 391` | B50 / B23 / B21 |
| T2 · 变 A | A8 / B23 / C2 | `420 → 542 → 391` | B50 / B23 / B21 |
| T3 · 变 B | A2 / B50 / C2 | `406 → 420 → 876b` | B21 / B50 / B15 |
| T4 · 变 C | A2 / B23 / C1 | `420 → 542 → 386` | B50 / B23 / B21 |
| T5 · 变链 | A2 / B23 / C2 | `954 → 539a → 391` | B34 / B23 / B21 |

[项目原版数据](/Users/hy/Desktop/plotto/Plotto/data/plotto-mf.json) · [引擎导出函数](/Users/hy/Desktop/plotto/Plotto/js/engine.js:311)

## S1 基准《退潮以后》

> PLOTTO · A story outline  
> Title: 退潮以后
>
> A Married Person, becoming involved in a complication that has to do with mistaken judgment and suspicion, emerges happily from a serious entanglement.  
> Masterplot: A2 / B23 / C2
>
> The book indexes 391 under several outcomes, including C2. Interpret and adapt the situation to earn this particular ending.
>
> LEAD-UP  
> [420] A lives unhappily with his wife, B · A’s marital discontent prompts him to reckless and questionable adventures
>
> MAIN CONFLICT  
> [542] A labors under the mistaken belief that the altruism of his wife, B, is prompted by selfish motives
>
> CARRY-ON  
> [391] A, through mistaken judgment, becomes estranged from his loving wife, B · A has a foolish escapade with B-3, whereby his eyes are opened to his error and folly · A, enlightened and transformed by the revelation of his error, returns humbly to his wife, B
>
> Edition: A=male, B=female  
> Source: William Wallace Cook, Plotto (1928). Adapt these suggestions to your own story.

**基准。** 夫妻失和引发冒险，丈夫误解妻子的善意，在一次荒唐冒险后看清自己的错误并回到妻子身边。末端 391 同时有 C1、C2 索引，现有样例以关系修复实现 C2。

[《退潮以后》样例](/Users/hy/Desktop/plotto/归档/Plotto_首组对比学习材料_审阅稿.md:25) · [542 的前后引用](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6422)

## T2 主人公属性《欠在账上的承诺》

> PLOTTO · A story outline  
> Title: 欠在账上的承诺
>
> A Person Influenced by an Obligation, becoming involved in a complication that has to do with mistaken judgment and suspicion, emerges happily from a serious entanglement.  
> Masterplot: A8 / B23 / C2
>
> The book indexes 391 under several outcomes, including C2. Interpret and adapt the situation to earn this particular ending.
>
> LEAD-UP  
> [420] A lives unhappily with his wife, B · A’s marital discontent prompts him to reckless and questionable adventures
>
> MAIN CONFLICT  
> [542] A labors under the mistaken belief that the altruism of his wife, B, is prompted by selfish motives
>
> CARRY-ON  
> [391] A, through mistaken judgment, becomes estranged from his loving wife, B · A has a foolish escapade with B-3, whereby his eyes are opened to his error and folly · A, enlightened and transformed by the revelation of his error, returns humbly to his wife, B
>
> Edition: A=male, B=female  
> Source: William Wallace Cook, Plotto (1928). Adapt these suggestions to your own story.

**变化与控制。** A2 改为 A8，B23、C2 与三段 Conflict 文本完全相同。后续写作可用对船工的偿付承诺体现 A8，同时保留 420 中夫妻失和引发冒险的因果。

**目的。** 在相同情节结构下比较主导人物行动的属性。A8 版本仍满足 A2 的已婚条件，因此负关系只适用于选定的主 A 标签。

[A8 原条款](/Users/hy/Desktop/plotto/Plotto/plotto.txt:842) · [420 原条目](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5252)

## T3 主要冲突《渡口的观测屋》

> PLOTTO · A story outline  
> Title: 渡口的观测屋
>
> A Married Person, being impelled by an unusual motive to engage in crafty enterprise, emerges happily from a serious entanglement.  
> Masterplot: A2 / B50 / C2
>
> The book lists 876b under C2 in its terminal-conflict index. Adapt the intervening events to earn that ending.
>
> LEAD-UP  
> [406] B, just married to A, tells A she does not love him · B informs her husband, A, that she married him from pique and because A-3, the man she loves, married B-3
>
> MAIN CONFLICT  
> [420] A lives unhappily with his wife, B · A’s marital discontent prompts him to reckless and questionable adventures
>
> CARRY-ON  
> [876b] A and B-3 find themselves prisoners in a deserted house · A and B-3, trapped in a deserted house, seek some method of escape. A hurls himself from an upper window and, his arm broken, secures aid and rescues B-3  
> Source instruction: 876 ch B to B-3
>
> Edition: A=male, B=female  
> Source: William Wallace Cook, Plotto (1928). Adapt these suggestions to your own story.

**变化与控制。** 全局 B23 改为 B50，A2、C2 保持。420 从基准的前置移为核心，前置换为 406，后续换为 876b。引擎执行了 `B → B-3`，被困和获救的角色都是 B-3。

**目的。** 在相同的原书 A、C 类别下区分猜疑与设局。基准以关系修复实现 C2，本例以救人脱险实现 C2。

这对同时改变了链路和具体结局，适合作为 B23 与 B50 的候选训练对照。检验模型是否根据主线区分 B 时，可以使用下方控制了末段条目和局部条目集合的补充对照。

[原有样例《山上的观测屋》](/Users/hy/Desktop/plotto/归档/Plotto_首组对比学习材料_审阅稿.md:61) · [420 的前后引用](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5254) · [项目存档](/Users/hy/Desktop/plotto/plotto-420-routes/406-420-876b-state.json)

## T4 结局《末班渡船》

> PLOTTO · A story outline  
> Title: 末班渡船
>
> A Married Person, becoming involved in a complication that has to do with mistaken judgment and suspicion, pays a grim penalty in an unfortunate undertaking.  
> Masterplot: A2 / B23 / C1
>
> The book lists 386 under C1 in its terminal-conflict index. Adapt the intervening events to earn that ending.
>
> LEAD-UP  
> [420] A lives unhappily with his wife, B · A’s marital discontent prompts him to reckless and questionable adventures
>
> MAIN CONFLICT  
> [542] A labors under the mistaken belief that the altruism of his wife, B, is prompted by selfish motives
>
> CARRY-ON  
> [386] A leaves his devoted, loving wife, B, to take up with B-3, a woman who flatters his vanity · B-3 is wealthy, but shallow; and A, in following her advice, fails miserably in all his undertakings
>
> Edition: A=male, B=female  
> Source: William Wallace Cook, Plotto (1928). Adapt these suggestions to your own story.

**变化与控制。** 前置 420、核心 542 及 A2、B23 保持，后续从 391 换为 386，结局从 C2 和解变为 C1 付出严重代价。

**目的。** 在相同起因和主要冲突下，从末端实际结果区分两种结局。

[《末班渡船》样例](/Users/hy/Desktop/plotto/归档/Plotto_首组对比学习材料_审阅稿.md:43) · [386 原条目](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4961)

## T5 情节链《表演开场前》

> PLOTTO · A story outline  
> Title: 表演开场前
>
> A Married Person, becoming involved in a complication that has to do with mistaken judgment and suspicion, emerges happily from a serious entanglement.  
> Masterplot: A2 / B23 / C2
>
> The book indexes 391 under several outcomes, including C2. Interpret and adapt the situation to earn this particular ending.
>
> LEAD-UP  
> [954] A, through erring imagination, becomes discontented with his life and surroundings · A, discontented, in a spirit of revolt seeks to achieve contentment
>
> MAIN CONFLICT  
> [539a] A, husband of B, is the victim of egotistical self-deception and thinks himself a great man · A believes that he is prevented from becoming famous by the jealousy of his wife, B
>
> CARRY-ON  
> [391] A, through mistaken judgment, becomes estranged from his loving wife, B · A has a foolish escapade with B-3, whereby his eyes are opened to his error and folly · A, enlightened and transformed by the revelation of his error, returns humbly to his wife, B
>
> Edition: A=male, B=female  
> Source: William Wallace Cook, Plotto (1928). Adapt these suggestions to your own story.

**变化与控制。** A2、B23、C2 和后续 391 保持。前置从婚姻失和导致冒险（420）换为因错误的想法而不满现状、试图改变处境（954）。核心从误判妻子行善的动机（542）换为自视过高、误以为妻子嫉妒并阻碍自己成名（539a）。

**目的。** 在 ABC 相同时区分前置和核心的局部 P。542 与 539a 同属 B23，后续 391 在两条链中共用。

[项目路线图谱](/Users/hy/Desktop/plotto/plotto-420-routes/420-reachable-graph.json) · [539a 的 PRE 954 和 POST 391](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6392)

## 补充对照　固定条目集合和结局，改变主导冲突

从同一基线看，T5 和补充 T3 都替换前置与核心，保留末段 391。直接比较 T5 和补充 T3 时，三条 Conflict 完全相同，只互换前置与核心，主纲 B 随主导冲突变化。

| 样本 | 主纲 | 前置 → 核心 → 后续 | 与基线的 B 关系 |
| --- | --- | --- | --- |
| 基线 S1 | A2 / B23 / C2 | `420 → 542 → 391` | 参照 |
| 原 T5 | A2 / B23 / C2 | `954 → 539a → 391` | 正例 |
| 补充 T3 | A2 / B34 / C2 | `539a → 954 → 391` | 预期负例 |

补充链已在项目图谱找到，并由本地引擎重放。`954` 明列 `PRE 539a` 和 `POST 391`。写成正文时，T5 要由对妻子的猜疑推动主线。补充 T3 先写这一误会，再让主角为改变他认为不公的处境而采取反抗行动，由该行动推动主线。两篇均以 `391` 的认错和关系修复收尾。B34 是否成立，须按全文判断反抗行动是否确实占主导。

评估时给模型正文，主纲、条目编号和阶段标签用于核验。先比较模型是否将基线与 T5 判为同 B，并将基线与补充 T3 判为异 B。若要检验能否泛化到新套路，测试集还应留出训练未见的核心 Conflict 及其同族变体。

[B34 原条款](/Users/hy/Desktop/plotto/Plotto/plotto.txt:890) · [954 的 PRE 539a 和 POST 391](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10270) · [项目路线图谱](/Users/hy/Desktop/plotto/plotto-420-routes/420-reachable-graph.json)

## 链路核对

已用项目原版 `mf` 数据重放五份大纲，并核对每个末段的 C 索引。基准、T2 和 T4 使用 542 明列的 `PRE 420` 与对应的 `POST 391 / 386`。T3 使用项目存档中的 406 和带换角指令的 876b。T5 的两处连接在项目图谱中分别由 539a 的 `PRE 954` 和 `POST 391` 支持。

[542 的前后引用](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6422) · [420 的前后引用](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5254) · [539a 的前后引用](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6392)
