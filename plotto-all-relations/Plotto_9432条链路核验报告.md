# Plotto 9,432 条链路核验

**已对原先待审的 9,423 条运行全量语义筛查。** 本轮覆盖全库，按前置与核心、核心与末段、前置与末段逐对比较。共评估 15,923 对不同的英文阶段文本，对应 9,451 条引用记录中的 28,353 次比较。同一编号序列可有多条引用记录，汇总采用其中优先级最高的一项。

[逐条核验 JSONL](/Users/hy/Desktop/plotto/plotto-all-relations/Plotto_9432条链路_逐条核验.jsonl) · [双语对照页](/Users/hy/Desktop/plotto/plotto-all-relations/Plotto_9432条情节链_中英对照.html)

## 连贯性

| 结论 | 不同链路 |
| --- | ---: |
| 确认直读冲突 | 13 |
| 角色代号与正文称谓不一致 | 15 |
| 有事件状态冲突线索 | 0 |
| 需要重排或合并事件 | 31 |
| 需补足关系、桥段或真假线索 | 188 |
| 模型提示，需对照原文 | 50 |
| 规则与模型筛查未发现明显冲突 | 9,135 |

## 现实条件

| 结论 | 不同链路 |
| --- | ---: |
| 按当前顺序无法置于同一现实时间线 | 13 |
| 依赖原文明确给出的超常设定 | 28 |
| 医学因果需有现实依据 | 25 |
| 涉及灵异表述，需辨认是否实有 | 434 |
| 关键条件依赖时代、法域或医学背景 | 556 |
| 现有短纲内未筛出明确的现实障碍 | 8,376 |

## 本轮核实的典型例子

- **同一人物从恋人变成陌生人。** `49 → 688 → 307` 的前置写 A 与 B 是恋人，并误以为对方遇难。核心又把同一对人写成素不相识。在相同身份下，需安排失忆、伪装或其他过渡。 [P49](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1786) · [P688](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7815)
- **已死亡的人继续行动。** `385a → 654 → 826` 先让 B 被谋杀，结尾却让同一个 B 找到证据、救出 A。 `833 → 802b → 1154a` 先确认 B 被谋杀，末段又让她逃离追捕。 [P385a](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4949) · [P826](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9100) · [P802b](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8842) · [P1154a](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12070)
- **换角只改代号留下称谓。** `179a → 875b → 367b` 使用 `179a tr A & B`，换角后 A 仍被称为“他所爱的女人”。对照项目使用的原书角色版符号表，称谓及代词需要随换角一起调整。 [P179a](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2970) · [原书符号表](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1033)
- **题材前提超出普通现实。** P54b 把 B 的衰老停止和骤然变老写成超常机制。这类链可在奇幻设定下使用，现实主义改编要另找机制。单纯提到鬼怪、预言或把人误认成幽灵的情节，归入需要辨认真假。 [P54b](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1838)

- **前置情敌的去向需要交代。** `171 → 1b → 139` 的前置介绍 A-3 是 A 的情敌，后两段没有再提到他。P139 才引入也爱慕 B 的朋友 A-2。P1b 的两条引用都没有换角指令。 [P171](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2889) · [P1b](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1126) · [P139](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2613)

## 方法和判定范围

1. 读取双语清单中实际采用的英文段落，沿用原书的变体、节选与换角结果。使用英语依存分析识别明示的主语及死亡、行动表达，保留原句和阶段。将“险些死”“被认为死了”“死亡前留下的字条”等放回上下文核对。称谓、灵异及专业条件使用独立的原文信号。
2. 使用自然语言推断模型对三对阶段文本计算分数。用固定人名保留同一角色跨段的指代。仅在两段共享人物及至少三个较少见的内容词、且模型矛盾分达到 0.85 时，记为需复核的模型提示。模型在校准中也把正常的事件发展打成高矛盾分，因此表里的“确认直读冲突”依赖逐段复核证据。分数的用途是提示查阅原文。 [模型说明](https://huggingface.co/cross-encoder/nli-MiniLM2-L6-H768) · [英语依存分析模型](https://spacy.io/models/en#en_core_web_sm)
3. 此前逐段复核了 35 条。本次补查 P171 → P1b → P139 后，共复核 36 条。对照按同一人物、按所列时间顺序、采用普通现实设定来读。童话、奇幻、回叙和表面误解可以有不同的成立条件。现有内容是短纲，筛查未发现明显障碍的链仍可能缺少动机、场所、时代、法域等前提。其他链尚未做人工式逐条复核。

模型版本 `b95119ce93d3e065de6214e38cd4a97b0f2f2c6d`，AVX2 ONNX 文件 SHA-256 为 `44391a5241a62e0083c1a8899a71e69a092b95aea5ba89e14062925468eceac7`。

## 第一轮来源核验

## 原文与角色

| 核验项 | 结果 |
| --- | ---: |
| 不同 P 编号序列 | 9,432 |
| 计入同链多种引用出处后的记录 | 9,451 |
| 逐个按转录正文和引用指令复原的阶段 | 28,353 |
| 不同英文段落 | 2,933 |
| 按原书符号表核对的条目 | 54 |
| 涉及编辑修复的前后引用出现次数 | 38 |

英文逐段复原包含原文变体、节选、编号选项、换角和括号指令。B 与核心的原书分类逐条相符，C 与末段的原书结局索引逐条相符。A 主人公条款在这批链路中尚未指定。中英文角色代号集合的自动检查结果如下。校订了 10 种实例译文，包括把“难产身亡”改为原句确认的“在分娩时去世”。词义、人物代词所指及译文完整性还需要逐段语义复核。

原书符号表解释代号的通常关系，实际段落通过具体动作和身份补充含义。以 P406 为例，A-3 的符号含义是 A 的男性竞争对手或敌人，他在正文里是 B 爱的人，同时娶了 B-3。B-3 的符号含义是 B 的女性竞争对手或敌人，她在 P406 里是 A-3 的妻子。[P406](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5142) · [P420](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5255) · [P876b](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9555) · [原书符号表](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1033)

## 全量规则筛查

630 条链至少触发一个筛查信号。同一链可以触发多项。筛查匹配明示的英文关系短语及状态动词，逐条记录所匹配的英文和阶段。历史回忆、同一事件的重复叙述、换角以及小说类型都会影响判断。

| 筛查信号 | 链路数 |
| --- | ---: |
| 同一代号死亡后出现动作或状态表述 | 1 |
| 同一代号在两段中均出现死亡表述 | 18 |
| 同一代号从有配偶变成未婚 | 2 |
| 同一代号的配偶变更 | 1 |
| 相邻段未检出共同人物代号 | 182 |
| 出现灵异、预言等需要结合题材理解的表述 | 431 |
| 中英可识别角色代号集合有差异 | 0 |

## 原文复核实例

| 链路 | 按三段直读的判断 | 原文证据 |
| --- | --- | --- |
| `515 → 588 → 451` | B 在前段分娩时去世，核心写她临终揭密，末段她又改名嫁给 A-3。需要调整时间顺序或改换后续。 | [P515](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6165) · [P588](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6911) · [P451](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5554) |
| `515 → 588 → 492b` | B 死后，末段又写她跟丈夫谈珠宝。直读有时间冲突。 | [P515](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6165) · [P588](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6911) · [P492b](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5939) |
| `515 → 588 → 503a` | 前段写 B 死亡，末段又写她身处婚姻并与 A-2 相爱。直读有时间冲突。 | [P515](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6165) · [P588](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6911) · [P503a](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6048) |
| `476a → 119 → 400／418` | 前段 B 是 A 的妻子、被 A-3 劝去私奔。核心的 A 是未婚的私奔对象，B 是 A-2 的妻子。角色需要重新对齐。 | [P476a](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5766) · [P119](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2434) · [P400](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5096) · [P418](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5234) |
| `446a → 667 → 535` | 前段 B 是 A 的妻子，末段按原书换角后 B 是 A-8 的妻子。写作时需要解释身份变化。 | [P446a](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5509) · [P667](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7621) · [P535](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6349) |
| `603d → 168 → 139` | 前两段均写 A-2 死亡。沙漠困境与致命事故可以写成同一事件。后来获知 A-2 的恋情在时间上可以成立。 | [P603d](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7074) · [P168](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2865) · [P139](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2613) |
| `406 → 420 → 876b` | 人物关系可接。A 的冒险动机有原文依据，A 和 B-3 为什么会被困需要过渡。 | [P406](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5141) · [P420](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5254) · [P876b](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9555) |
| `1291b → 1160 → 1461a` | 可以把 A-2 的死亡当作同一事件。A 以为自己杀人，末段需要交代他向谁揭露了什么。 | [P1291b](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13424) · [P1160](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12121) · [P1461a](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15107) |

## 结论适用范围

每条编号链都有来源核验结果和筛查记录。自动筛查覆盖有限的明示文字，可能遗漏隐含的因果、指代、职业常识和现实条件，亦可能把允许改编的转折标成疑点。第一轮逐段复核了上述 9 条。后续全量语义筛查和新增复核见本页顶部。实际 A、C 是否在成文中成立，要核对具体的正文与结尾。原书把引用提供给写作者取用和改编。 [原书选用与重排情节的示范](/Users/hy/Desktop/plotto/Plotto/plotto.txt:508)


## 对照页译文复核

对当前页面的 2,927 个不同段落进行全量规则筛查，覆盖人物代号、亲属和婚姻关系、怀孕、死亡与误报、否定、时间条件及部分旧式英语。核验 28,155 次阶段对照中的中文与英文角色交集、引入和离开。核出的译文逐段对照英文修订，共改 253 个不同段落，涉及 2,415 次页面段落引用。对照页及当前下载文件已同步。页面列出的 74 条 B、C 条款也逐条对照英文，改写了其中 5 条。页面现有 318 个不同段落标作「已校对」。规则筛查覆盖全页，人工逐段语义核对集中在已标记的段落，其他段落仍可能存在语境或指代问题。

P121 的「希望成为母亲」与后续 P188b 的「腹中的孩子得不到名分」按原文指向校订。P959 保留原书 B33 组别，页面补注其正文只有获得机会的愿望，具体抵制行动需要落实到故事。 [当前对照页](/Users/hy/Desktop/plotto/plotto-all-relations/Plotto_9432条情节链_中英对照.html) · [P959 原文](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10330)


## 其余段落的语境及指代复核

对先前尚未标「已校对」的 2,609 个不同段落检查人物代号、换角后的指代、施受关系、动作方向、否定和误认，并用本地英汉译文比较筛出需复核的语义差异。对问题逐段回到实际使用的英文正文、选段和换角指令核对。本轮修订 407 个不同段落，覆盖页面及对应下载的 4,386 次段落引用。「已校对」共标记 725 个不同段落，全量筛查与逐段校对的范围以这一标记区分。

P568d 的死亡者是先动手的丈夫，P367b 中先示爱的是 A，起初不相信的是 B。P4b 的财物由 A 归还给 B。P866 是押送者死后被误认成 A。P1404a 的陌生人是 A-4。P474 原书指令交换 A 与 B 后保留了英文妻子称谓，译文按实际英文呈现。 [P568d](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6708) · [P367b](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4775) · [P4b](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1233) · [P866](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9462)

## 对尚未逐段校对的译文继续核对

本轮对照英文核对语义、人物指代及情节前后关系，新增 2,202 个不同段落的「已校对」标记，其中 1,427 个段落的措辞发生变化，涉及 12,541 次页面段落引用。复核以当前实际展示的英文和换角版本为准，按英文措辞与角色结构归并同文段落后逐句核对。换角后重复使用同一代号时，正文按能从原文确定的动作角色表述，并标出重复代号。页面及当前 JSONL 共 2,927 个不同段落标为「已校对」。

