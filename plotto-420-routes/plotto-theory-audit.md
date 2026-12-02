# Cook 的 Plotto 写作法与 TedTschopp/Plotto 核对

核对范围是三个问题。Cook 怎样用主纲和冲突材料写出情节？项目实际实现了哪些步骤？按原书标准，`406 → 420 → 876b` 可以证明什么？项目版本为本地提交 `2fe8e9d1a54d43c548bc679c37ac1115298f3b1c`。

## 一、Cook 的写作法

**主纲负责确定这是什么故事，冲突负责把它具体化。** 原书导言允许从 Masterplot 出发，也允许从一个有意思的情节出发。最基本的 Masterplot 用 A 概括主角、B 引出和推进核心行动、C 推进并收束行动。B 条款下面列出对应的冲突，角色分类索引中还用 C 的编号标记可能的终局。《Plotto Instruction Booklet》第一课补充了复合主纲，同类条款可以合用，例如 A1「恋爱中的人」和 A7「有理想的人」。Cook 在手册导言说明，他先设计主纲，后来应读者需要设计更具体的冲突示例。 [Cook 1928 年原著导言与主纲（Gary 转录）](https://garykac.github.io/plotto/plotto-mf.html) · [哥伦比亚大学馆藏原版主纲照片与说明](https://literaryai.library.columbia.edu/litai/i16/) · [Cook 手册导言预览](https://www.everand.com/book/361390568/Mastering-Plotto#book-preview) · [手册第 1 课](https://www.yumpu.com/en/document/view/11699021/get-the-plotto-instruction-book-plamondoncom)

**冲突来自动机具体化之后的目标和障碍。** Cook 从人物的欲望推到目标，目标付诸行动并碰到阻碍，才形成戏剧性情境。短篇可以围绕一个主要冲突展开，附一段铺垫和一段收束。主要冲突本身可以结束行动时，还可以减为两段。长篇的次要目标和障碍需要围绕主要目标与障碍累积，汇入关键危机。 [原著导言第 1–4 页（Gary 转录）](https://garykac.github.io/plotto/plotto-mf.html) · [主旨公式与版本书目](https://www.penguinrandomhouse.com/books/819832/plotto-by-william-cook/)

**书上的接法可以照用，也可以围绕作品重找。** 在最简单的演示里，Cook 从主冲突前后各取一条。手册第 4 课演示如何对齐配角符号，第 5 课则在角色分类索引里寻找作者自己需要的情节。例如，`690` 里主人公为养病出海而遇难。Cook 保留遇难情境，另外试想主人公因冒充科学研究者而出海，最后被生存困境迫使真正运用科学能力。这样修改同时解释了出海的动机、情节的因果和性格发展。手册第 6 课直接以 B50 为练习，追问「反常的动机是什么」「具体的计谋是什么」「怎样的性格能支撑两者」。 [Cook 手册第 4–6 课，印刷页 16–28](https://www.yumpu.com/en/document/view/11699021/get-the-plotto-instruction-book-plamondoncom) · [手册再版书目](https://www.nortoncreekpress.com/wordpress/other-books/plotto-instruction-book/)

## 二、项目保留的规则和实现范围

| 核对项 | Cook 原法 | 本地项目行为 |
| --- | --- | --- |
| 主纲 | 基本式为 A、B、C 各一条，手册另有复合式。 | 数据、界面和导出各保留一个 A、B、C。A 未指定时用 A15。主冲突一般确定 B，B62 是通用选项。项目把这些现存条款用作选择或回退。 |
| 情节接法 | 条目前后的编号给出建议。写作者也能重找、删去、重排或转义。 | 固定一个完整主条目，选一组其前置和一组其后续。复合引用组可以含多段，并按组内顺序执行。普通生成以该中心条目的名单为范围。 |
| 角色与截取 | 用角色符号说明关系，用换角或互换来适配，用星号取所需片段。 | 解析书上的换角、互换、星号和编号等指令。角色替换由程序执行，补加角色可以以写作提示显示。 |
| 结局 | C 是情节要实现的收束。作者能从索引找候选，再判断怎样使用。 | 自动 C 取最终完整变体的唯一具体结局索引，否则回退到 C15。手工指定 C 时，算法优先匹配本次抽到的后续候选，找不到时会标为计划结局。 |
| 因果与人物 | 用角色欲望、目标、障碍、选择和结果判断情节能否形成一条故事线。 | 导出保留总纲、编号、情节文字和指令，并提示作者补足因果。代码没有用人物目标或故事状态检验动作与结局是否相符。 |

[项目规则说明](/Users/hy/Desktop/plotto/Plotto/README.md:13) · [数字条目和引用解析](/Users/hy/Desktop/plotto/Plotto/scripts/model.py:154) · [阶段选择与渲染](/Users/hy/Desktop/plotto/Plotto/js/engine.js:176) · [结局判定](/Users/hy/Desktop/plotto/Plotto/js/engine.js:238) · [文本导出](/Users/hy/Desktop/plotto/Plotto/js/engine.js:311)

### 用 Cook 自己写的例子检验

1. **以情节起步的例子。** Cook 在导言第 7 页先举 `112 → 1a → 209`，然后意识到 `1a` 的后半截可舍去，把剩下的前半截移到 `112` 前，写成 `1a -* → 112 → 209`。原印本第 18 页的情节目录中，`1a` 后续是 `187`、`228`、`233`、`347a -*`。本地引擎实测与目录一致。以 `112` 为中心可以选后续 `209`，其自动铺垫没有 `1a`。印本的导言和目录已有这处差异。 [1928 年扫描第 7 页](https://archive.org/download/plottonewmethodo00cook/page/7.jpg) · [1928 年扫描第 18 页](https://archive.org/download/plottonewmethodo00cook/page/18.jpg?scale=2) · [原著导言示范](/Users/hy/Desktop/plotto/Plotto/plotto.txt:490) · [Gary 上游转录的条目 1](https://garykac.github.io/plotto/plotto-mf.html#1a) · [本地 1a 目录](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1121) · [112 目录](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2372)
2. **以主纲起步的例子。** Cook 从 A11/B49/C2 查到 `1173`，最后采用 `2f` 后半段 → `1187` → 换角后的 `1461a` → `358` 第三段。他删去起初用来查找的 `1173`，交换前两段的位置，并把两个人都在伪装的事实留到结尾揭晓。项目固定 `1173` 后，手动选书上 `1187; 2f` 铺垫和 `773; 772` 后续组，实测得到 `1187 → 2f → 1173 → 773 → 772`，`2f` 完整使用，`772` 执行书上换角，C2 显示为计划结局。 [1928 年扫描第 6 页](https://archive.org/download/plottonewmethodo00cook/page/6.jpg) · [Cook 的完整示例](/Users/hy/Desktop/plotto/Plotto/plotto.txt:337) · [1173 的目录条目](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12249)
3. **用节选收尾的例子。** Cook 在导言把 `364d` 后半段用作爱情故事的收尾，并明确说 `364d` 体现 C9。他还指出片段内一句已由前文建立，写作时可省去。引擎实测 `364d` 完整变体有 C9 索引，同一变体传入 `complete: false` 后自动结局为 C15。这个差别反映程序对节选保守处理。 [Cook 的 C9 示例](/Users/hy/Desktop/plotto/Plotto/plotto.txt:729) · [项目对节选的判断](/Users/hy/Desktop/plotto/Plotto/js/engine.js:250)

独立的计算研究 Eger 等人的 *Plotter* 采用另一种实现，以原书引用为图进行随机游走。作者记录了相邻引用成立、整条链却不连贯的样例，同一配角先被主角认定已死，随后被亲眼看到还活着，之后又被主角认定遭人杀害。该论文测试的是它自己的生成器，说明只看相邻引用为何不足以验证故事。对本地项目的判断来自上面的源代码和对照运行。 [Eger 等，2015，论文第 32–33 页](https://cdn.aaai.org/ojs/12835/12835-52-16351-1-2-20201228.pdf#page=3)

## 三、406 → 420 → 876b 的证据和写作判断

`420` 的铺垫名单列有 `406`，后续名单列有 `876 ch B to B-3`，给出了两个接法和第二步的换角。书上把后续写为 `876`，后缀 `b` 是项目从可用变体中选中的。原书把 `420` 归在 B50 下，在结局索引中把 `876b` 的跳窗求援、脱困事件标为 C2。同页另有一条只描述受困开端的 `876b` 索引，未标 C2。上一轮选择 A2，留空 C，使用原项目引擎的随机种子 80，得到 `406 → 420 → 876b` 及 A2/B50/C2。两条连接在项目数据中的编辑勘误编号均为空。 [406 原印本第 65 页](https://archive.org/download/plottonewmethodo00cook/page/65.jpg) · [420 原印本第 66 页](https://archive.org/download/plottonewmethodo00cook/page/66.jpg?scale=2) · [876b 原印本第 117 页](https://archive.org/download/plottonewmethodo00cook/page/117.jpg) · [结局索引第 268 页](https://archive.org/download/plottonewmethodo00cook/page/268.jpg) · [Gary 转录的 420 条目](https://garykac.github.io/plotto/plotto-mf.html#420) · [876b 原文](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9555) · [C2 索引](/Users/hy/Desktop/plotto/Plotto/plotto.txt:22766) · [可重载的固定状态](/Users/hy/Desktop/plotto/plotto-420-routes/406-420-876b-state.json)

《旧宅的窗》里的人名、假收据、锁门原因和分居是为这个样本补写的。按 Cook 第 6 课检查，当前大纲的 B50 有一个可以指出的非常规动机和行动。丈夫想用别人的婚姻证明自己妻子看错了人，所以捏造收据引妻子的情敌赴约。还有两处需要创作判断。其一，被锁本身是偶然插入的障碍，能否让主角自己的设局直接造成受困，决定主冲突与后续结合得有多紧。其二，救人足以完成一场脱险，原先婚姻与报复纠葛能否收束，还取决于写作者是否呈现了主角为何在危机中改变目标，获救后是否以行动落实了这个改变。原书索引提供的是结局方向。 [Cook 的 B50 练习](https://www.yumpu.com/en/document/view/11699021/get-the-plotto-instruction-book-plamondoncom) · [上一轮改写大纲](/Users/hy/Desktop/plotto/plotto-420-routes/406-420-876b-outline.md)

## 核对结论

项目遵循 Cook 的基本主纲、编号情节、前后引用、角色适配和结局索引等规则，也能稳定导出有来源的候选情节。Cook 在理论和写作示范里要求作者围绕人物的目标与障碍组织事件，并允许另找、取舍和重排情节。复合主纲以及这些写作判断超出了本项目的自动生成范围。对这次实验，**「按 Plotto 原书引用采样的情节骨架」**是 `406 → 420 → 876b` 的准确描述。**「按 Cook 的目标、障碍、因果和结局检查过的故事大纲」**还需要对改写后的内容逐项核对。

复核方面，运行 `python3 scripts/verify.py` 通过了两种角色版本的源数据和引用校验。上面的例子另用 Node.js 调用原引擎，核对实际选项、输出顺序、角色替换和自动 C。原著导言第 3、6、7 页，情节目录第 18、65、66、117 页及结局索引第 268 页已查看 1928 年版扫描图像。手册核查的是 1934 年 Writer’s Digest 版中的相关课程。独立论文用于解释自动连接与叙事连贯之间的差别。

### 最小复现命令

在本地项目根目录运行。第一行输出固定链路和主纲。最后一行列出 1a 的目录后续。

```sh
node --input-type=module <<'JS'
import {readFileSync} from 'node:fs';
import {generateOutline, seededRandom, stageOptions} from './js/engine.js';

const book = JSON.parse(readFileSync('data/plotto-mf.json', 'utf8'));
const result = generateOutline(book, {main: '420', a: 2}, seededRandom(80));
const entries = [...result.before.entries, result.main, ...result.after.entries];
console.log(entries.map(({id, variant}) => `${id}${variant}`).join(' → '),
            `A${result.a.id}/B${result.b.id}/C${result.c.id}`);
console.log(stageOptions(book, '1a', 'after').map(({label}) => label));
JS
```
