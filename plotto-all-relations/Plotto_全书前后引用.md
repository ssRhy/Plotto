# Plotto 全书前后引用

本表按数字顺序收录 William Wallace Cook《Plotto》在项目原书角色版中的 1,462 个 Conflict 和 1,852 个具体变体。保留 5,090 组 PRE 和 5,033 组 POST，共 10,123 组。每个括号视为一组。

[项目原书转录](/Users/hy/Desktop/plotto/Plotto/plotto.txt) · [结构化数据](/Users/hy/Desktop/plotto/Plotto/data/plotto-mf.json) · [项目勘误表](/Users/hy/Desktop/plotto/Plotto/corrections.html:17)

## 读法

- **PRE** 从左边接入该行 P。**POST** 从该行 P 接到右边。表中的每个代码块是一个不同的候选组。
- 同组里的分号表示顺序连用，`or` 和同一编号后的多个变体字母表示候选。没有字母的编号可由程序选择该编号下的可用变体。
- 星号和数字后缀指定节选或编号选项，`ch` 和 `tr` 分别指定角色替换和互换。† 链接到该组的编辑修复记录。所有组保留项目转录里的原样写法。
- B 是该 Conflict 在原书里的分组。C 一栏是该完整变体的索引标记。节选或全链的实际结局需要按具体大纲核验。
- — 表示该栏无条目。范围是条目明列的 PRE 和 POST。正文里的旁引与导言中的写作示范可从原书另行查阅。

## 生成器三阶段组合

[逐条组合数据](./Plotto_生成器三阶段链路.jsonl) 包含 15,114 条记录，按完整 P 编号序列去重后有 15,072 条。每条以一个 P 为核心，枚举它的前置组和后续组。分号组可包含多个 P，缺少可用引用的阶段留空，因此“三阶段”表示大纲布局。

同一编号序列可能对应不同的核心、引用组或角色操作。组合数据保留这些出处差异。生成器会排除把核心编号复用为前后情节，也会从后续候选中排除已在前置使用的 Conflict 编号。这里的 B 取核心的原书归类。A 和用户自选的结局方向由生成器另行处理。

每行 JSON 的 `chain` 是完整编号序列，`main` 是核心编号，`B` 是该核心的条款。`pre` 和 `post` 各含 `line`（转录行号）、`group`（从 1 起算的组号）、`ref`（组内原写法）和 `parts`（实际取到的变体及其引用指令）。`null` 表示阶段为空，`editorial` 指向勘误记录。`ending_C` 在末段是完整条目时列出该条目的原书结局索引，末段为节选时留空。

例如以 `420` 为核心的一条记录是 `406 → 420 → 876b`，末段保留 `876 ch B to B-3` 的换角指令。再沿引用查找可以形成循环。例如 `949a` 的 PRE 指向 `420 -*`，POST 又指向 `420`。允许重复查找时，链长没有上限。 [420 条目](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5252) · [949a 条目](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10228)

项目转录校验值 SHA-256 为 `ddf221ebdd58e28cc4624d0912a711bfe4ec5bdd3e1c1b9d2df46431942b8369`。

## 按 Conflict 编号查找

### 1–100

| P | B | PRE 前置 | POST 后续 | C 索引 | 转录位置 |
| --- | --- | --- | --- | --- | --- |
| 1a | B50 | `112` · `117` · `148` · `656` | `187` · `228` · `233` · `347a -*` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1121) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1124) |
| 1b | B50 | `171` · `734` · `1106 -* ch B to A` · `1146` | `139` · `153` · `209` · `1200` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1126) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1129) |
| 1c | B50 | `918a` · `926` · `928a` | `1167` · `1170` · `1216` · `1227a, b, c` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1131) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1135) |
| 1d | B50 | `148` · `149` · `160` | `40a, b` · `75b` · `78` · `97` · `156` · `330a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1137) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1140) |
| 1e | B50 | `59` · `1146` · `1175a` | `280a, b tr A & A-3` · `318; 236; 267` · `252a` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1142) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1145) |
| 1f | B50 | `230` · `1060` · `1101` | `179a, b, c` · `181a, b, c` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1147) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1150) |
| 1g | B50 | `234a -*` · `1061` · `1150` | `234a *-**` · `1150; 851; 885a` · `1227b, c` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1152) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1154) |
| 1h | B50 | `43 -*` · `101b` · `898 -*` | `249` · `262a, b, c` · `1461b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1156) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1159) |
| 2a | B50 | `949a` · `954` · `968` | `1461a ch A to B` · `1461a, c` [†](../Plotto/corrections.html#ref-2a-after) | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1163) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1167) |
| 2b | B50 | `1146` · `1175a` · `1197` | `91` · `224` · `233` · `876a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1169) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1173) |
| 2c | B50 | `232` · `420` · `818b` | `114` · `220` · `358` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1175) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1179) |
| 2d | B50 | `818a` · `1197` · `1198` | `82a` · `97` · `822` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1181) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1184) |
| 2e | B50 | `1170` · `1329` | `115` · `336b` · `1461a ch A to B; 358 **-***` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1186) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1190) |
| 2f | B50 | `916` · `974` | `117` · `152a` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1194) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1199) |
| 2g | B50 | `850a` · `1159 ch A-4 to A` | `885a` · `1060` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1201) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1206) |
| 2h | B50 | `876a` · `1244a` | `97` · `1208` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1208) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1211) |
| 3a | B50 | `2h` · `926` · `949b` | `359` · `727` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1215) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1218) |
| 3b | B50 | `106 -*` · `925 -*` | `106 *-**` · `53` · `359` · `986` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1220) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1223) |
| 4a | B50 | `298a ch BX to B; 58a ch AX to A; 1184` · `1172` | `62` · `64` · `1167; 826` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1227) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1231) |
| 4b | B50 | `739; 1401` · `1170` | `21` · `792a` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1233) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1237) |
| 5 | B50 | `168` · `603b, c, d` | `1385` · `1461a; 73` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1241) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1246) |
| 6a | B50 | `14b -*` · `101b` | `54a, b` · `1357` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1250) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1254) |
| 6b | B50 | `2h` · `3a -*` | `801` · `822` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1256) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1259) |
| 7a | B50 | `898` · `1073` | `8a` · `1330` · `1347` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1263) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1267) |
| 7b | B50 | `1403` · `1418a` | `249` · `1433b; 1363` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1269) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1273) |
| 8a | B50 | `7a, b` · `1061` | `161` · `378` · `454` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1277) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1280) |
| 8b | B50 | `7a, b` · `1330` | `1332` · `1334a` · `1375` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1284) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1287) |
| 9a | B50 | `13a` · `36` | `207` · `260a, b` | C4、C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1291) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1295) |
| 9b | B50 | `244 ch B to B-3` · `325` | `178` · `212a` · `213` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1297) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1300) |
| 9c | B50 | `83` · `84a` | `181a` · `828` | C1、C14 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1302) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1311) |
| 10a | B50 | `665` · `1309a ch A to A-8; 1309b` | `3b` · `230 tr A & B` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1315) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1320) |
| 10b | B50 | `873` · `876a` | `186` · `230` · `431` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1322) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1325) |
| 10c | B50 | `239` · `745` | `182a` · `406` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1327) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1329) |
| 11a | B50 | `1279a ch B to M-B; 57 ch B to M-B` · `124 -* ch B to M-B` | `83 ch B to M-B` · `324 ch B to M-B & B-3 to B` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1333) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1337) |
| 11b | B50 | `124 -*` · `168 -*` | `11a ch B to B-3 and “daughter” to “friend”` · `93a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1339) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1343) |
| 11c | B50 | `3a, b` · `4a` | `263` · `324` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1345) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1348) |
| 12a | B15 | `2b` · `1173` · `750; 784 -*` | `11c` · `624` · `784 *-**` · `1050` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1355) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1359) |
| 12b | B15 | `688` · `918a` · `921` · `750; 784 -*` | `307` · `1461c` | C1、C7 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1361) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1365) |
| 13a | B15 | `32` · `340` | `56` · `1342a ch A to B` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1371) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1374) |
| 13b | B15 | `15a, b` · `34` · `229` | `53` · `270` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1376) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1381) |
| 14a | B15 | `641` · `645` · `818a` · `873` | `827` · `850a` · `892 ch B-3 to A` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1385) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1388) |
| 14b | B15 | `60 ch A to A-3` · `647` | `24a, d` · `82a` · `144` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1390) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1393) |
| 14c | B15 | `564a ch A to A-8` · `577 ch B to B-8` | `40a` · `67` | C7 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1395) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1399) |
| 15a | B15 | `23a` · `31` | `68` · `243` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1403) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1405) |
| 15b | B15 | `29` · `32` | `87` · `270` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1407) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1410) |
| 16a | B2 | `453` · `10a` | `49` · `986` · `126` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1417) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1422) |
| 16b | B2 | `250` · `1186` | `224` · `221a, b` · `248` | C7 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1424) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1427) |
| 17a | B2 | `690` · `688` | `53` · `438 ch A to A-8` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1431) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1434) |
| 17b | B2 | `561 ch A to A-8 & A-3 to A` · `503b ch A to A-8 & A-3 to A` | `568a ch A to A-8` · `568b ch A to A-8 & A-3 to A` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1436) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1439) |
| 18 | B2 | `462 ch B to B-3` · `3a` · `4a` | `417` · `557 ch B to B-3` · `368a tr B & B-3` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1443) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1446) |
| 19a | B41 | `117` · `24a, b, c` | `223` · `43` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1454) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1457) |
| 19b | B41 | `118` · `1041 ch A to GF-A` | `130` · `313` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1459) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1462) |
| 20a | B41 | `1058` · `1138` | `41a, b, c` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1466) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1469) |
| 20b | B41 | `1148a` · `1153` | `163` · `50` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1471) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1476) |
| 20c | B41 | `125b` · `745` | `107` · `69` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1478) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1483) |
| 21 | B23 | `4a` · `1167` · `1168` · `1169` · `1170` | `69` · `97` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1490) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1494) |
| 22a | B23 | `850a, b` · `250` · `885a tr A & B` | `153` · `826` | C14 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1498) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1501) |
| 22b | B23 | `259-1` · `262a` | `22a` · `1002 ch B to B-3` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1503) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1505) |
| 23a | B23 | `3a` · `15a, b` | `212a` · `254` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1509) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1512) |
| 23b | B23 | `331` · `346 -*` | `229` · `226` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1514) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1516) |
| 23c | B23 | `255` · `282b` | `225` · `227` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1518) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1520) |
| 23d | B23 | `293` · `330a` | `228` · `358` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1522) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1524) |
| 24a | B20 | `806 ch B-4 to B` · `812a ch A-4 to A` | `1d, e` · `103` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1532) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1535) |
| 24b | B20 | `818b` · `788` | `71b` · `128` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1537) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1540) |
| 24c | B20 | `1364a *-** ch B to A` · `1410` | `27` · `31` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1542) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1546) |
| 24d | B20 | `22b ch B to B-3; 839 tr A & A-2` · `22b ch B to B-3; 1461b` | `29` · `54a, b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1548) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1552) |
| 24e | B20 | `74a, b` · `924b` | `27` · `2c` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1554) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1557) |
| 25 | B20 | `101b` · `24b` | `139` · `36` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1561) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1563) |
| 26a | B20 | `169 tr A & A-2` · `6a, b ch B to B-3` | `117 ch BX to B` · `118` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1567) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1570) |
| 26b | B20 | `72` · `1183 ch SR to B` | `1461c` · `31` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1572) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1575) |
| 27 | B20 | `946` · `1203` · `1208` · `1258 ch A-6 to A` | `11c` · `359` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1579) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1581) |
| 28a | B20 | `452 ch A to A-8` · `1248` | `162a` · `1462` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1585) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1587) |
| 28b | B20 | `688` · `148 tr A & B` | `307` · `147` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1589) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1591) |
| 29 | B20 | `38` · `916` · `925 -*` · `926` | `31` · `223` · `226` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1595) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1597) |
| 30 | B20 | `32` · `1185` | `274` · `754` · `213` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1601) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1604) |
| 31 | B20 | `2f, h` · `8a` | `45a, b` · `59` · `207` · `220` · `255` · `616` · `801` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1608) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1610) |
| 32 | B20 | `31` · `10a` · `641` · `765` | `185` · `195` · `850a, b` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1616) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1618) |
| 33 | B20 | `668` · `670` | `59 ch B to M-B` · `65 ch B to M-B` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1622) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1625) |
| 34 | B20 | `327b` · `15a, b` | `87` · `91` · `186` · `270` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1629) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1632) |
| 35 | B20 | `32` · `10b *-**` | `68` · `96` · `891 tr A & A-3` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1636) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1639) |
| 36 | B20 | `13a` · `32` | `83` · `58a, b` | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1643) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1647) |
| 37 | B20 | `1279a` · `1d tr A & B` | `59` · `124` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1651) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1653) |
| 38 | B20 | `13a` · `35` · `36` | `64` · `88` · `143` · `146` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1657) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1660) |
| 39 | B20 | `38` · `15a, b` | `68` · `90a; 60` · `84` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1664) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1666) |
| 40a | B21 | `41a, b` · `129` | `80a` · `208` · `210` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1676) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1684) |
| 40b | B21 | `6a, b` · `1461d` | `316` · `218b` · `306` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1686) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1689) |
| 41a | B21 | `1c` · `9b` | `300` · `315` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1693) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1696) |
| 41b | B21 | `1079` · `1132` · `808b tr A & B` | `85a` · `97` · `163` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1698) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1702) |
| 41c | B21 | `118` · `1315 ch A-3 to F-B` | `43` · `259` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1704) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1707) |
| 42a | B21 | `292` · `3a` | `1413a ch A-5 to B-2` · `315` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1711) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1713) |
| 42b | B21 | `1330` · `1368` | `57` · `1347` · `1374` · `1375` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1715) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1717) |
| 43 | B21 | `70` · `73` · `75b` | `91` · `828 tr A & B & ch B-5 to A-5` | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1721) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1724) |
| 44a | B21 | `598 ch A to A-4` · `1029 ch A to A-4` | `208` · `292` · `317` · `260a ch A-3 to A-4` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1728) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1732) |
| 44b | B21 | `44a` · `131` | `311` · `260a ch A-3 to A-4` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1734) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1737) |
| 45a | B21 | `28a, b` · `29` · `30` · `31` | `55` · `61` · `274` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1741) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1744) |
| 45b | B21 | `806 ch B-4 to B` · `818a` | `270; 251` · `254` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1746) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1750) |
| 46 | B21 | `205` · `22b` | `207` · `211` · `21` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1756) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1761) |
| 47a | B21 | `1399` · `1436` | `53` · `633` · `1262` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1765) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1769) |
| 47b | B21 | `1220a` · `1159` | `50 tr A & B` · `1192; 1200` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1771) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1774) |
| 48 | B21 | `606` · `619` · `631 ch A to A-8` · `654` | `284 ch B to D & A-3 to A-8` · `313 ch F-B to A, B to D-A, A to A-3 & A-3 to A-8` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1778) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1782) |
| 49 | B21 | `70; 73; 690 add B` · `688 -*` | `105` · `794 ch A-2 to B` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1786) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1789) |
| 50 | B21 | `126` · `1201` | `95` · `163` · `225` | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1793) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1797) |
| 51a | B21 | `1290a` · `1316` | `1433a` · `53` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1801) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1804) |
| 51b | B21 | `68 ch B to B-3` · `1304` | `1269 ch A to B & A-2 to A` · `249` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1806) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1809) |
| 52a | B21 | `1209a` · `1298` · `694` | `746 ch B to A` · `787` · `802b ch A to A-6` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1813) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1816) |
| 52b | B21 | `808a` · `475` | `52b` · `761b; 385a` · `578a` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1818) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1820) |
| 53 | B21 | `11c` · `14a` · `17a, b` | `1345` · `1365` · `1375` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1824) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1828) |
| 54a | B21 | `8a` · `117` | `1433b` · `1446c` | C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1832) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1836) |
| 54b | B21 | `7a` · `1441a` | `1433b` · `1461b` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1838) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1843) |
| 55 | B21 | `250` · `288` | `106` · `205` · `207` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1849) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1852) |
| 56 | B21 | `38` · `766` | `65` · `86` · `184` · `194a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1856) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1860) |
| 57 | B21 | `226` · `243` · `264` | `742` · `758` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1864) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1868) |
| 58a | B21 | `32` · `36` | `1184` · `4a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1872) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1876) |
| 58b | B21 | `32` · `36` | `298a ch A to AX; 4a ch A to AX` · `1187 ch A to AX` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1878) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1882) |
| 58c | B21 | `62` · `83` | `1242a` · `947` · `946` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1884) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1887) |
| 59 | B21 | `31` · `1146` · `1175a` | `103; 93a` · `90a` · `228` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1891) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1894) |
| 60 | B21 | `90a, b` · `676` · `916` · `55` · `148` · `217 tr A & A-3` · `237` · `247` | `665` · `737a` · `738` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1898) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1900) |
| 61 | B21 | `82a, b` · `87` | `220` · `244` · `264` · `359` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1904) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1906) |
| 62 | B21 | `36` · `145` | `83` · `102` · `14a, b, c` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1910) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1914) |
| 63 | B21 | `2f, g, h` · `10b` | `40 ch A to B` · `153 ch A to B` · `333 ch A to B` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1918) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1921) |
| 64 | B21 | `15a` · `23a, b` · `34` · `38` · `916` · `232` · `272` · `302` · `421` | `400` · `415` · `426` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1925) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1927) |
| 65 | B21 | `1105` · `1121` | `1067` · `679` · `88` | C4、C7 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1931) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1937) |
| 66a | B50 | `259-1-2-3` · `226` · `262a, b` · `1105` | `173` · `1326 ch A to A-8` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1945) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1947) |
| 66b | B50 | `335` · `334a` | `96 ch B to B-3` · `98 ch B to B-3` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1949) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1952) |
| 66c | B50 | `284` · `263 tr A & A-3` | `387 ch B to B-3` · `422b ch B to B-3` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1954) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1957) |
| 67 | B50 | `220` · `330a` | `93a ch B to A` · `82a tr B & A` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1961) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1964) |
| 68 | B50 | `98` · `658` · `1306` · `96` | `951` · `1461a` | C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1968) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1971) |
| 69 | B50 | `27` · `1146` · `1173` · `1175` · `10c` · `14b` · `147` · `61` | `828` · `833` · `787 ch A to B` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1975) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1978) |
| 70 | B50 | `100` · `129` · `132` · `240` | `5` · `73` · `352a, b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1982) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1985) |
| 71a | B50 | `250` · `1095` · `101a` | `2c` · `24a, b, c, d` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1989) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1993) |
| 71b | B50 | `143` · `145` | `83` · `84a` · `58a, b, c` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1995) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:1997) |
| 72 | B50 | `70` · `299` | `73` · `353` · `362` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2001) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2005) |
| 73 | B50 | `70` · `275` · `276` · `311` · `312` · `303` | `154a, b` · `314` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2009) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2012) |
| 74a | B50 | `101b` · `1389b` | `24e` · `1335` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2016) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2021) |
| 74b | B50 | `259-3` · `968` · `1104` · `1134` · `513` | `664` · `407 ch A to A-8; 274` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2025) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2028) |
| 75a | B50 | `266` · `280a` · `290` | `79` · `1228` · `1253` · `1267a` [†](../Plotto/corrections.html#ref-75a-after) · `1265 tr A & A-3` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2032) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2034) |
| 75b | B50 | `75a` · `76` | `347b ch B to B-5` · `315` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2036) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2039) |
| 76 | B50 | `75a` · `157` | `138` · `245` · `79` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2043) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2046) |
| 77 | B50 | `160` · `158` | `111 add A-3` · `112 add A-3` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2050) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2053) |
| 78 | B50 | `137a` · `157` · `171` | `342` · `212b` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2057) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2060) |
| 79 | B50 | `111` · `112` · `115` | `75b` · `612` · `1226 ch A-5 to A-3` · `1228` · `1229 ch B to B-8` · `1233` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2064) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2067) |
| 80a | B50 | `157` · `171` · `918a` · `926` | `906 ch A-2 to A-3` · `97` · `122` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2071) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2075) |
| 80b | B50 | `137a` · `139 ch A-2 to A-3` | `248 ch A to A-3` · `268 ch A to A-3` | C6 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2077) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2081) |
| 81 | B50 | `97` · `252a, b` · `260a` · `283` · `290` · `293` · `301a` | `367b` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2085) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2088) |
| 82a | B50 | `103` · `105` | `142` · `246a` · `249` · `250` · `357` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2092) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2096) |
| 82b | B50 | `103` · `141` · `162a` | `93a` · `82a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2098) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2102) |
| 83 | B50 | `102` · `143` · `145` · `148` · `207` · `870a` | `21` · `207 tr A & B` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2106) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2109) |
| 84a | B50 | `947` · `976` · `1242a` | `354b` · `2e` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2115) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2118) |
| 84b | B50 | `101a` · `1095` | `71-1` · `1f` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2120) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2122) |
| 85a | B50 | `114` · `178` · `188a` | `125a` · `225` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2126) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2129) |
| 85b | B50 | `162a` · `249` | `876b` · `212b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2131) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2136) |
| 86 | B50 | `32` · `36` · `38` · `68` · `124` · `871` · `1105` | `58a` · `1242a` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2140) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2143) |
| 87 | B50 | `34` · `91` · `162a` · `163` | `144` · `146` · `147` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2147) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2149) |
| 88 | B50 | `291` · `330a` · `659` · `745` · `916` · `993` | `182a` · `269` · `351a` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2153) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2156) |
| 89 | B50 | `223` · `225` · `228` · `246` | `1368 ch A to B` · `746` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2160) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2163) |
| 90a | B50 | `240` · `290` · `59` · `66b ch B to B-3` · `1175a` | `60` · `142` · `226` · `415` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2167) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2170) |
| 90b | B50 | `218a` · `324` · `678 ch SR-B to B-3` | `221 ch B to B-3` · `224` · `247` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2172) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2175) |
| 91 | B50 | `27` · `29` · `98` · `1167` · `1170` · `1180` | `92` · `94a` · `114` · `125a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2179) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2182) |
| 92 | B50 | `27` · `126` · `163` · `1181` · `1185` · `1195` · `1197` | `183 ch A to A-6` · `230 ch A to A-6` · `866` | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2186) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2190) |
| 93a | B50 | `59` · `103` · `164` | `210-3` · `214` · `361a, b` · `366` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2194) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2198) |
| 93b | B50 | `186` · `199` · `200` | `82a` · `93a` · `87` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2200) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2203) |
| 94a | B50 | `3a, b` · `14a, b, c` · `925 -*` · `949` | — | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2209) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2213) |
| 94b | B50 | `337a` · `340` | `337b` · `322b` | C3 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2215) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2219) |
| 95 | B50 | `27` · `91` · `291` · `113` · `311` | `50` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2223) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2227) |
| 96 | B13 | `703` · `925 -*` · `937` · `121` · `239` · `947` | `60` · `68` · `98` · `188b ch A to A-8` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2233) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2236) |
| 97 | B13 | `260a` · `280a` · `284` | `236` · `267` · `351a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2240) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2243) |
| 98 | B13 | `1185` · `1247` | `1325` · `1326 ch A to A-8` · `1328` · `1349` · `1262` | C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2247) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2250) |
| 99 | B13 | `259 ch B to B-8` · `321a ch B to B-8` · `13a` · `38` · `325` | `808a` · `822` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2254) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2257) |
| 100 | B13 | `275` · `276` · `299` · `1298` | `1209a` · `70` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2261) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2264) |

### 101–200

| P | B | PRE 前置 | POST 后续 | C 索引 | 转录位置 |
| --- | --- | --- | --- | --- | --- |
| 101a | B13 | `250` · `918` · `926` | `84b` · `1163b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2268) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2272) |
| 101b | B13 | `718b` · `949a` | `14b` · `24a, b, c, d, e` · `25` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2274) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2278) |
| 102 | B13 | `32` · `325` | `86` · `952 ch A to B` · `1204` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2282) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2285) |
| 103 | B13 | `104` · `143` | `82a` · `93a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2289) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2293) |
| 104 | B13 | `188a` · `189` · `290` · `291` | `356` · `239` · `933` · `355` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2299) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2303) |
| 105 | B10 | `49` · `585 ch “wife of A” to “sweetheart of A”` | `82a` · `162a` · `357` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2310) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2313) |
| 106 | B15 | `259 ch B to B-8` · `898` · `681a` | `41a, b, c` · `131; 115` · `359` | C14 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2320) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2324) |
| 107 | B15 | `131` · `85a` · `156` | `360a` · `369` · `370` | C14 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2328) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2333) |
| 108 | B15 | `750` · `43` · `1167` | `895` · `350` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2337) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2341) |
| 109 | B15 | `249` · `259-3` · `283` · `284` · `291` · `313` | `360a` · `963; 907` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2345) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2350) |
| 110 | B1 | `1a, g` · `4b` · `22a` | `1352` · `1377b` · `1381` · `1392` · `1399` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2357) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2363) |
| 111 | B1 | `22a` · `20a` · `1e` | `628` · `1101` · `1269` · `1297` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2367) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2370) |
| 112 | B1 | `1f, g` · `4b` | `209` · `313` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2374) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2377) |
| 113 | B1 | `111` · `114` | `117` · `1001a` · `1028` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2383) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2385) |
| 114 | B1 | `125` · `291` · `595` · `748` | `132` · `604` · `606` · `662` · `757` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2389) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2392) |
| 115 | B1 | `1061` · `1062` · `1063` · `1064` · `1090` | `1093; 1098` · `1073` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2396) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2399) |
| 116 | B9 | `117` · `118` | `363a` · `366` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2406) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2409) |
| 117 | B8 | `26a, b ch B to BX` · `1432 ch A to F-A & NW to A` | `116` · `132` · `230 ch B to BX` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2416) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2419) |
| 118 | B8 | `302` · `1432 ch A to GF-A & NW to A` | `116` · `116; 1041 ch A to GF-A` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2423) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2427) |
| 119 | B2 | `128` · `476a` · `476b ch A to A-8 & A-3 to A` · `477 ch A to A-8 & A-2 to A` | `400 ch A to A-8 & A-3 to A` · `418 ch A to A-8 & A-3 to A` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2434) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2436) |
| 120 | B2 | `17a` · `140` · `409 ch A to A-8 & A-3 to A` | `457` · `129` · `133` · `148; 210` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2440) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2443) |
| 121 | B2 | `27` · `32` · `34` | `945` · `946` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2447) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2450) |
| 122 | B25 | `260a` · `280a` · `1177 ch A to A-3` · `1181 ch A to A-3` | `80a, b` · `147` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2457) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2460) |
| 123 | B39 | `70` · `1315 ch A-3 to F-B` | `41c` · `248` · `282a` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2468) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2471) |
| 124 | B39 | `37` · `1279a` · `148` | `11a ch B to B-3 & M-B to B` · `11b, c` · `326-1` · `251` · `268` · `325` | C1、C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2475) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2478) |
| 125a | B28 | `114` · `158` | `180` · `284; 351a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2485) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2488) |
| 125b | B28 | `260b` · `265b` | `367b` · `284` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2490) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2495) |
| 125c | B28 | `88` · `745` | `367b` · `808a` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2497) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2501) |
| 126 | B28 | `27` · `291` · `244` · `695b` | `628` · `628 ch B to B-3` · `637` · `296` · `701` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2505) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2507) |
| 127a | B41 | `291` · `311` | `638` · `621` · `850b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2514) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2516) |
| 127b | B41 | `1061` · `1082` · `1079` · `1092` | `252a` · `853` · `855` · `857` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2518) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2520) |
| 128 | B41 | `24a, b, c, e` · `25` · `3a` · `494 ch A to A-8 & A-3 to A` | `134a, b` · `558 ch A to A-8 & A-3 to A` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2524) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2526) |
| 129 | B41 | `128` · `159` · `170` · `185` · `196` | `371 ch B to B-3` · `397` · `402 ch A to A-3 & A-3 to A` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2530) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2533) |
| 130 | B41 | `220` · `148` · `330a` | `154a` · `314` · `634` · `664` · `711a, b` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2537) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2540) |
| 131 | B41 | `1a, b, c, d, f, g` · `14a, b, c` | `41a` · `85a` · `115` · `311` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2544) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2547) |
| 132 | B41 | `123` · `118` · `3b` | `116` · `291; 700` · `95` · `986` · `1007` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2553) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2556) |
| 133 | B41 | `17a, b` · `120` | `516 ch A to A-8` · `893` · `956` · `1137a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2560) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2563) |
| 134a | B41 | `290` · `299` · `300` | `351b` · `870a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2567) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2570) |
| 134b | B41 | `70` · `73` | `147` · `360a, b` · `876b` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2572) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2577) |
| 135 | B41 | `139 ch A-2 to F-A` · `75a ch A-3 to F-A` · `1d` · `148 ch A to F-A` | `156 ch A to F-A` · `282a` · `983 ch A-8 to F-B; 269 ch A-3 to F-A` · `351a ch A-3 to F-A` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2581) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2584) |
| 136 | B41 | `997a` · `1022` | `209` · `351a` · `352b` · `884a ch A-5 to A-3` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2588) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2591) |
| 137a | B41 | `27 add A-3` · `139 ch A-2 to A-3` | `80b` · `821 ch “son SN” to “brother A-3”` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2595) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2597) |
| 137b | B41 | `678` · `668 ch “mother M-B” to “sister SR-B”` | `215a ch B-3 to SR-B` · `216 ch B-3 to SR-B` · `238 ch B-3 to SR-B` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2599) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2601) |
| 138 | B41 | `94b` · `238` | `170` · `172` · `319` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2605) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2609) |
| 139 | B41 | `885a ch A to A-2` · `997a` · `885a ch B to A-2; 997` | `157 ch A-3 to A-2` · `174 ch A-3 to A-2` · `122 ch A-3 to A-2` · `75a, b ch A-3 to A-2` · `175 ch A-3 to A-2` · `350 ch A-3 to A-2` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2613) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2615) |
| 140 | B41 | `259 ch B to B-8` · `898` · `32` · `325` | `22a` · `97` · `366` · `367a, b` · `837` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2619) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2621) |
| 141 | B41 | `145` · `992` · `55` · `111` · `113` | `129` · `142` · `162a` · `234a` · `249` · `363a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2625) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2627) |
| 142 | B41 | `162a` · `82a, b` · `87` · `93a, b` | `324` · `256` · `287` · `261` · `325` · `326-2` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2631) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2635) |
| 143 | B41 | `38` · `908` · `916` | `96` · `102` · `931` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2639) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2641) |
| 144 | B41 | `646` · `654 ch A to B` | `1135a, without the clause in parentheses` · `1135a, with the clause in parentheses` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2647) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2650) |
| 145 | B41 | `921` · `976` · `1100` | `1f` · `31` · `84a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2654) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2657) |
| 146 | B41 | `142` · `158` · `170` · `266` | `352b` · `851` · `884a ch A to B & A-5 to A-3` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2661) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2665) |
| 147 | B29 | `644` · `648` · `801` | `224 tr B & A` · `596` · `1408` · `1409` · `660b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2672) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2675) |
| 148 | B4 | `38 ch B to A` · `949a` · `954` | `152; 211` · `69; 214` · `3a; 176a, b, c` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2682) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2685) |
| 149 | B4 | `1073` · `912a` | `616` · `658` · `33 ch M-B to F-B` · `151` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2689) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2692) |
| 150 | B4 | `120 ch A-8 to A-2` · `476a ch A to A-2 & A-3 to A` · `900` | `951` · `925` · `918b` · `705` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2696) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2700) |
| 151 | B4 | `149` · `210-2` · `232` · `27` · `38` · `220` · `239` | `314` · `865` · `880a` | C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2704) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2706) |
| 152a | B36 | `982a ch A to A-8 & NW to A` · `916 ch B to A` | `234a` · `289` · `367a` | C14 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2713) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2716) |
| 152b | B36 | `1220b` · `1244b` | `144` · `616` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2718) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2721) |
| 153 | B20 | `218b` · `976` · `1042b` | `170` · `172; 1136` · `349` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2729) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2733) |
| 154a | B20 | `73` · `311` | `261` · `316` · `154b` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2737) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2741) |
| 154b | B20 | `160` · `75a` | `146` · `885` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2743) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2748) |
| 155 | B20 | `916 ch B to AX` · `954` · `923 ch A to AX` · `954 ch A to AX` | `389 ch A to AX` · `432b ch A to AX` · `451 ch A to AX` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2752) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2759) |
| 156 | B20 | `1a, b, d, f, g` | `320` · `344` · `922b` · `1171` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2763) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2766) |
| 157 | B20 | `704` · `1021b ch A-2 to A-3` · `913 ch A-2 to A-3` | `122` · `174` · `352b` · `906 ch A-2 to A-3` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2770) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2773) |
| 158 | B20 | `159` · `171` | `85a` · `177` · `265a` · `364a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2777) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2780) |
| 159 | B20 | `25` · `940 -*` · `24a, b, c, d, e` · `37` | `127a, b` · `139 ch A-2 to A-3` · `267` · `319 ch A-2 to A-3; 294a ch A-2 to A-3` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2784) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2786) |
| 160 | B20 | `171` · `75a` | `158; 114; 1134; 81` · `80a` · `366; 1242b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2790) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2793) |
| 161 | B20 | `7a` · `1377 tr A & A-2` | `182b` · `350` | C7 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2797) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2802) |
| 162a | B20 | `736` · `740` · `913 ch A-2 to B` · `928a` | `47a, b` · `67` · `82a, b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2808) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2810) |
| 162b | B20 | `39` · `96` · `98` | `188b` · `945` · `946` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2812) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2815) |
| 163 | B20 | `114` · `125a` · `126` · `608` · `623` · `777` | `91` · `92` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2819) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2821) |
| 164 | B20 | `564a ch A to A-8` · `2e` | `82a, b; 142` · `102` · `103` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2825) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2827) |
| 165 | B20 | `203` · `201` · `164` | `301b` · `360b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2831) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2834) |
| 166 | B20 | `64` · `73` · `154a` | `402 ch A to AX` · `451 ch A to AX` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2838) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2843) |
| 167a | B20 | `280b` · `634` | — | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2847) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2853) |
| 167b | B20 | `647` · `648` · `665 ch A-3 to A` · `659` · `18` · `162b` | `279` · `359` · `743a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2855) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2858) |
| 168 | B5 | `603b, c, d` | `14a` · `139` · `5` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2865) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2870) |
| 169 | B5 | `26a, b` | `603b, c, d` · `168` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2874) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2878) |
| 170 | B5 | `177` · `178` · `182` · `212a` | `57` · `208` · `349` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2882) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2885) |
| 171 | B5 | `941` · `944` · `964a` · `921` · `946` | `75b` · `239 ch A to A-3` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2889) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2892) |
| 172 | B5 | `212a` · `213` · `222a` | `194b` · `1136` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2898) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2901) |
| 173 | B5 | `215a` · `216` · `221a` | `238` · `849; 1245` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2905) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2909) |
| 174 | B57 | `160` · `157` | `183` · `816a; 1265b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2916) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2920) |
| 175 | B3 | `75a` · `76` · `93b add A-3` | `78` · `79` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2927) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2929) |
| 176a | B3 | `175` · `93b` | `212b` · `342` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2933) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2935) |
| 176b | B3 | `175` · `59` | `851` · `85b` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2937) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2941) |
| 176c | B3 | `164` · `162a` | `212a, b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2943) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2946) |
| 177 | B23 | `77` · `112` | `300` · `311` · `322a` · `360a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2953) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2955) |
| 178 | B23 | `29` · `31` · `24a, b, e` | `70; 352a` · `702 ch A to F-B; 1164 ch A to F-B & A-8 to A` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2959) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2963) |
| 179a | B11 | `131` · `1042b` · `158` · `170` | `144` · `146` · `1137a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2970) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2973) |
| 179b | B11 | `217` · `223` | `1154a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2975) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2978) |
| 179c | B11 | `1389b` · `1f` | `694` · `873` · `1172` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2982) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2985) |
| 180 | B11 | `70 ch A to A-3` · `206` | `652b` · `350` · `142; 94a; 933 ch B to A` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2989) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2993) |
| 181a | B11 | `41b` · `114` · `234a -*` · `176b` · `162a` · `164` | — | C2、C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:2997) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3003) |
| 181b | B11 | `135 ch A to SN & F-A to A` · `148 ch A to SN` | `241 ch A to SN & F-A to A` · `159 ch A to SN & A-3 to A` · `156` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3005) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3010) |
| 181c | B11 | `885b` · `1426b` | `157 ch A-3 to A-4` · `1395` | C2、C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3012) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3016) |
| 182a | B21 | `56` · `143` · `235` · `1105` | `260a` · `266` · `318` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3026) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3029) |
| 182b | B21 | `148` · `137b ch SR-B to B & B-3 to SR-B` | `137b ch SR-B to B-3` · `261` · `284` · `340` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3031) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3035) |
| 183 | B21 | `142` · `162a` · `659` · `665` · `669 ch A-5 to A-3` | `404` · `406 tr A & A-3` | C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3039) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3042) |
| 184 | B21 | `56` · `62` | `65` · `307` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3046) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3049) |
| 185 | B50 | `312` · `299` | `81` · `82a tr A & B` · `352a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3055) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3060) |
| 186 | B50 | `816b` · `743a` | `142` · `230` · `373` · `393` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3064) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3068) |
| 187 | B50 | `145` · `956 -*` · `1105` · `1119` | `163; 91` · `352a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3072) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3076) |
| 188a | B50 | `85a` · `114` · `189` | `355` · `1243` · `234b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3080) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3085) |
| 188b | B50 | `162b` · `968` · `98 ch A to A-8` · `926` | `411a, b` · `963` · `365d ch BX to B` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3087) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3092) |
| 189 | B50 | `188a` · `164` | `234b` · `355` · `615` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3096) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3100) |
| 190 | B50 | `641` · `645` · `659` | `230` · `365a` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3104) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3106) |
| 191 | B44 | `185` · `187` · `145` | `124` · `227` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3114) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3118) |
| 192a | B44 | `106` · `99; 9a; 201` | `172` · `182a tr A & A-3` · `182b` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3122) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3124) |
| 192b | B44 | `139` · `160 ch A-3 to A-2` | `266 ch A-3 to A-2` · `300 ch A-3 to A-2` · `318 ch A-3 to A-2` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3126) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3129) |
| 193 | B44 | `203` · `609` | `754; 163` · `801` · `842a` · `893` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3133) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3137) |
| 194a | B44 | `38` · `56` · `196` | `191 tr A & B` · `264` · `307` · `325` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3141) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3146) |
| 194b | B44 | `260b` · `325; 261` [†](../Plotto/corrections.html#ref-194b-before) | `343` · `381` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3148) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3152) |
| 195 | B44 | `9a, b` · `160` · `162a` · `235` | `182a` · `182b tr B & B-3` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3156) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3160) |
| 196 | B20 | `1061` · `1132` | `127a; 628` · `97` · `179a, c` · `194a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3167) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3169) |
| 197 | B20 | `686` · `687` · `689` · `691` · `714` · `937` · `959` | `904` · `973` | C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3173) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3177) |
| 198 | B20 | `941` · `905` | `93a, b` · `1155` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3181) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3184) |
| 199 | B20 | `680a` · `680b` · `715b` | `93b` · `264` · `257b; 345 tr B & B-3` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3188) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3191) |
| 200 | B20 | `675` · `1131` | `215b` · `221b` · `1075a ch B to B-3` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3197) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3201) |

### 201–300

| P | B | PRE 前置 | POST 后续 | C 索引 | 转录位置 |
| --- | --- | --- | --- | --- | --- |
| 201 | B20 | `1a, b, d, f, g` | `324` · `323; 325` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3205) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3207) |
| 202 | B20 | `24a, b` | `211` · `214` · `227` · `245` · `257a` · `272` · `287` · `288` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3211) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3213) |
| 203 | B20 | `1061` · `1132` | `179a, b, c` · `193` · `352b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3217) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3219) |
| 204 | B20 | `265b` · `1389b` | `1075a ch B to B-8` · `1101` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3223) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3225) |
| 205 | B21 | `214` · `219` · `221a` | `207` · `148` · `361b` · `377 -*; 378 ch B to B-3` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3235) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3238) |
| 206 | B21 | `260a` · `280a` | `97` · `266` · `236; 267` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3242) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3245) |
| 207 | B21 | `34` · `55` · `71b ch B to A` · `1095` | `46` · `205` · `220` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3249) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3252) |
| 208 | B21 | `1c, d` · `10a` | `176a, b, c` · `320` · `244; 421 tr B & B-3` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3256) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3259) |
| 209 | B21 | `110` · `112` · `180` | `267` · `281b` · `313` · `345 tr B & B-3` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3263) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3267) |
| 210 | B21 | `101b` · `1389b` · `968` | `7a; 8a; 161` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3271) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3280) |
| 211 | B21 | `1075a, b` · `898; 1075a ch B to B-3` · `205` · `315; 1075a ch B to B-3` | `921; 946; 97` · `27; 359` | C1、C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3284) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3288) |
| 212a | B21 | `126` · `176c` | `50` · `212b` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3292) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3296) |
| 212b | B21 | `212a` · `342` | `225` · `746` · `892 ch B-3 to A` · `946` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3298) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3300) |
| 213 | B21 | `274` · `597` · `612` · `623` | `249` · `262a` · `315` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3304) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3308) |
| 214 | B21 | `24a, b, c` · `22a` | `82a, b` · `205` · `352a, b` · `363a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3312) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3315) |
| 215a | B21 | `239` · `256` · `494 ch B to B-3, A to A-8 & A-3 to A` | `94a, b` · `220 ch B to B-3` · `361a` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3321) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3324) |
| 215b | B21 | `218b` · `215a` | `233` · `224` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3326) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3330) |
| 216 | B21 | `218a` · `170` | `220 ch B to B-3; 865; 880a` · `238` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3334) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3337) |
| 217 | B21 | `158` · `160` · `75a` | `213` · `220; 233` · `266` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3341) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3343) |
| 218a | B21 | `1083` · `1088` · `34` · `292 ch B to B-3` | `256` · `287 ch B to B-3` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3347) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3351) |
| 218b | B21 | `153` · `1461d` | `82a, b` · `82a; 61; 364b` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3353) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3356) |
| 219 | B21 | `718b` · `24a, b` | `226` · `230` · `364b` · `261` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3360) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3363) |
| 220 | B21 | `3a` · `218b ch B to B-3` · `305` · `647` · `948` | `1095; 953` · `870; 851; 364b` · `865` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3367) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3370) |
| 221a | B21 | `24a, b` · `22a` | `139` · `601; 163; 91` · `117` · `716` · `671` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3374) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3376) |
| 221b | B21 | `660b ch A-5 to A-3` · `664` | `233` · `280b` · `875b` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3378) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3381) |
| 222a | B21 | `1f` · `6b` · `8a` | `41a, b` · `49` · `62` · `85a, b` · `153` · `215a` · `225` · `228` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3385) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3387) |
| 222b | B21 | `14a, b, c` · `15a` | `172` · `681a; 705; 879` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3389) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3393) |
| 223 | B21 | `641` · `676` | `741; 738; 743a; 673; 817` · `993 -*; 125c` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3397) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3400) |
| 224 | B21 | `263` · `284` | `338` · `665 ch B to A` · `797 -*; 818a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3406) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3410) |
| 225 | B21 | `114` · `125a` | `237` · `281c` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3414) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3417) |
| 226 | B21 | `38` · `212` | — | C7 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3421) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3424) |
| 227 | B21 | `1e` · `8a` · `9a` | `43` · `47` · `57; 742; 758 ch A to A-8; 627 ch A to A-8` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3428) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3431) |
| 228 | B21 | `38` · `148` · `171` | `105` · `172` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3435) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3439) |
| 229 | B21 | `23b` · `331` · `332` | `241` · `247` · `248` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3443) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3446) |
| 230 | B50 | `656; 860` · `155` · `186` | `182b` · `217` · `223` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3453) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3456) |
| 231 | B50 | `71 -*` · `131` · `1078` · `1356 -*` | `182b` · `1330` · `1351` · `1363` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3460) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3463) |
| 232 | B50 | `24b, c, d, e` | `245` · `251` · `262a, b, c` · `336a, b` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3467) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3471) |
| 233 | B50 | `27` · `30` · `31` | `1368` · `1387` · `1389a` · `1040` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3475) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3479) |
| 234a | B50 | `114` · `164` | `81` · `1227b, c` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3483) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3486) |
| 234b | B50 | `260a, b` · `266` | `364b` · `249` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3488) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3492) |
| 235 | B50 | `595` · `680a` · `1065` | `77` · `78` · `111` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3498) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3502) |
| 236 | B50 | `1059 -*` · `1093 -*` | `206` · `260a` · `267` | C3 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3506) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3510) |
| 237 | B50 | `750` · `915 -*` | `205` · `404` | C7 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3514) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3518) |
| 238 | B50 | `4b` · `6a, b` | `45a ch B to B-2` · `128 ch B to B-2` · `364b` | C3 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3522) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3526) |
| 239 | B50 | `291 ch A to A-8` · `659` · `261 ch A-3 to A` | `253` · `403` · `405` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3530) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3534) |
| 240 | B50 | `31; 70` · `275` · `276` | `73` · `154a` · `362` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3538) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3541) |
| 241 | B50 | `220` · `648` · `946` | `616 ch A to F-A` · `666 ch A to F-A; 1010 ch A to F-A` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3545) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3548) |
| 242 | B50 | `13a` · `947` · `976` | `9a, b` · `29` · `31` · `226` | C7 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3552) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3556) |
| 243 | B50 | `15a` · `34` | `251` · `325` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3560) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3564) |
| 244 | B13 | `687` · `688` · `937` · `942` | `627` · `682` · `901` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3571) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3574) |
| 245 | B13 | `697b` · `389 ch A to F-A` | `75a` · `1051` · `1054` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3578) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3580) |
| 246a | B13 | `244` · `31` · `229` · `331` · `332` | `348` · `1328` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3586) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3589) |
| 246b | B13 | `248` · `259-3` · `315` · `322b` | `368e` · `360a` | C14 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3591) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3595) |
| 247 | B13 | `15a` · `13a` | `1326 ch A to A-8; 1237a ch A to A-8 & A-3 to A` · `1253 ch A-3 to A-8` · `1262` · `1266 ch A to A-8 & A-3 to A` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3599) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3602) |
| 248 | B13 | `255` · `271` · `272` · `288` · `732` | `718; 705` · `246b -*` · `363a` · `964a` · `842a` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3606) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3609) |
| 249 | B13 | `1163b` · `1167` · `1186` · `1187` | `367b` · `635` · `859` · `1163c` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3613) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3615) |
| 250 | B13 | `10b` · `28b` | `45a, b` · `55` · `71a` · `101a` · `363a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3619) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3621) |
| 251 | B13 | `32` · `36 -*` · `264` · `285` · `325` | `58a, b, c` · `271` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3625) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3627) |
| 252a | B13 | `1g` · `16b` | `1c` · `1227b, c` · `1237 -*` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3631) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3635) |
| 252b | B13 | `204` · `1d` | `179a, c` · `260b` · `265b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3637) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3641) |
| 253 | B13 | `291 ch A to A-8` · `659` · `261 ch A-3 to A` | `376` · `403` · `557b` · `593` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3645) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3648) |
| 254 | B13 | `15a` · `34` | `358` · `367b` · `680a; 361a, b` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3652) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3655) |
| 255 | B22 | `718a` · `959` | `681a` · `705` · `951` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3662) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3665) |
| 256 | B22 | `215a` · `218a` | `94a, b` · `238` · `361b` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3669) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3672) |
| 257a | B22 | `6a` · `9a, b` | `255` · `732` · `281a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3678) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3680) |
| 257b | B22 | `680a, b` · `681a` | `266` · `263` · `267` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3682) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3685) |
| 258 | B22 | `124 tr A & B` · `149` · `332` · `335` · `990` · `1074` | `374` · `500b` · `579b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3689) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3692) |
| 259 | B22 | — | `109` · `917` · `246b` | C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3696) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3701) |
| 260a | B22 | `59 ch A to A-3` · `280a` | `236` · `265a` · `266` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3705) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3708) |
| 260b | B22 | `204` · `252b` | `81` · `265b` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3710) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3716) |
| 261 | B22 | `262a, b, c` | `81` · `236` · `351a` · `315; 318` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3720) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3723) |
| 262a | B22 | `262b, c` | `261` · `340` · `870a ch B to A` | C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3727) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3730) |
| 262b | B22 | `98 ch B to B-3` · `68 ch B to B-3` | `364b` · `1154b` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3732) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3736) |
| 262c | B22 | `415 ch B to B-3` · `481 ch B to B-3` | `249` · `312-1` · `326-4` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3738) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3743) |
| 263 | B22 | `958` · `1146 ch A to A-3` [†](../Plotto/corrections.html#ref-263-before) · `1181 ch A to A-3` | `819 ch A-5 to A-3` · `818a tr A & A-4` | C4、C14 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3747) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3750) |
| 264 | B22 | `194a` · `199` | `57` · `251` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3754) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3756) |
| 265a | B15 | `300` · `1342a` · `1389b` | `1361b; 326-3` · `290; 266` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3764) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3767) |
| 265b | B15 | `260b` · `1389b` | `182a tr A & A-3` · `182b` · `189 -*; 125b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3769) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3773) |
| 266 | B15 | `206` · `217` | `351a` · `1222a; 1222b` · `1232 tr A & A-3` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3777) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3780) |
| 267 | B15 | `59 ch A to A-3` · `260a` · `97` | `280b` · `367b` | C3 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3784) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3787) |
| 268 | B15 | `243` · `248 tr A & B` · `992` · `993` | `893` · `976` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3791) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3796) |
| 269 | B15 | `177` · `301b; 1260b ch A to A-3 & A-8 to F-B` | `993; 88` · `993; 1207` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3800) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3803) |
| 270 | B15 | `30` · `32` · `34` | `496b tr B & B-3; 367b` · `555b tr B & B-3` · `368e tr B & B-3` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3807) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3810) |
| 271 | B2 | `694; 31` · `255` · `282b` | `286 -*` · `240 *-**` · `87; 61; 264; 705` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3817) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3820) |
| 272 | B2 | `250` · `259-1` · `22b ch B to B-3` | `55` · `134a, b` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3824) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3826) |
| 273 | B2 | `139` · `24b` | `122 ch A-3 to A-2` · `157 ch A-3 to A-2` · `211` · `294a, b` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3830) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3832) |
| 274 | B2 | `1a, c, d, g` · `22a` | `129; 170` · `226` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3836) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3839) |
| 275 | B2 | `24a, b, c, d, e` · `25` · `29` | `53` · `70` · `73` · `240` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3843) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3845) |
| 276 | B2 | `4b` · `5` · `8a` | `118 ch GF-A to F-A` · `117` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3851) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3853) |
| 277 | B2 | `15a` · `31` | `243` · `307` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3857) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3861) |
| 278 | B2 | `18` · `281a` | `279` · `368e tr B & B-3` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3865) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3869) |
| 279 | B2 | `420 ch B to B-3` · `464 ch B to B-3` | `321` · `945` · `946` · `956` | C4、C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3873) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3878) |
| 280a | B20 | `245` · `265a` | `97` · `206; 157; 80a, b` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3885) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3887) |
| 280b | B20 | `280a` · `158` | `951 ch A to A-3; 1461a ch A to A-3` · `1344 ch A to A-3 & A-2 to A` | C6 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3889) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3892) |
| 281a | B20 | `509 ch B to B-3` · `486a tr B & B-3` | `279` · `415 ch B to B-3` · `426 ch B to B-3` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3896) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3899) |
| 281b | B20 | `313` · `211` · `209` · `271` · `288` | — | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3901) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3903) |
| 281c | B20 | `225` · `176c` | `287` · `324` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3905) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3909) |
| 282a | B39 | `276` · `282b` | `205` · `241` · `330b` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3916) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3920) |
| 282b | B39 | `257a` · `171` | `266` · `271` · `248` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3922) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3925) |
| 283 | B39 | `295a` · `310` · `334a, b` · `325` | `234b` · `293` | C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3929) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3932) |
| 284 | B39 | `283` · `290` · `291` | `81` · `234b` · `206` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3938) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3940) |
| 285 | B39 | `992` · `995` | `641` · `676` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3944) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3947) |
| 286 | B39 | `250` · `275` | `284` · `261` · `325` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3951) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3956) |
| 287 | B40 | `302` · `334a` | `258` · `250` · `248` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3963) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3966) |
| 288 | B40 | `720` · `732` · `1061` | `258` · `264` · `705` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3970) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3974) |
| 289 | B40 | `850b` · `288` | `367a` · `1126; 779` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3978) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3981) |
| 290 | B40 | `280a` · `245` | `104` · `261` · `284` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3985) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3988) |
| 291 | B40 | `334a` · `322a` | `134a, b` · `239 ch A to A-3` · `253 ch A to A-3` · `341` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3992) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:3995) |
| 292 | B35 | `220` · `330a` | `302` · `313` · `314` · `328` · `211` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4002) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4005) |
| 293 | B35 | `24a, b, c, d, e` · `25` | `232` · `283` · `336b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4009) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4012) |
| 294a | B41 | `287 ch A to A-2` · `282a ch A to A-2` · `274 ch A to A-2` · `256 ch A to A-2` | `294b` · `294b; 232` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4020) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4024) |
| 294b | B41 | `294a` · `96 ch A to A-2` | `230` · `232` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4026) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4029) |
| 295a | B41 | `295b` · `313` · `350 -*` | `41a, c` · `345 tr B & B-3` · `363b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4033) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4036) |
| 295b | B41 | `299` · `283` | `41b, c` · `343` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4038) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4041) |
| 296 | B41 | `220` · `263 -*` · `266` | `750` · `787` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4045) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4049) |
| 297 | B41 | `403 ch A to A-8` · `448 ch A to A-8` | `108 tr A & B` · `727` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4053) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4056) |
| 298a | B41 | `24e` · `22b` | `4a ch B to BX` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4060) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4063) |
| 298b | B41 | `1432 ch A to U-A & NW to A` · `606` | `117` · `19a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4065) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4068) |
| 298c | B41 | `669 ch B to BX` · `470 ch B to BX` · `1154a ch B to BX` | `1410` · `885a ch B to BX` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4070) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4074) |
| 299 | B41 | `43 -*` · `276` | `70` · `73` · `352a, b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4078) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4081) |
| 300 | B41 | `299` · `284` · `301a` | `280a; 97` · `146` · `81` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4085) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4087) |

### 301–400

| P | B | PRE 前置 | POST 后续 | C 索引 | 转录位置 |
| --- | --- | --- | --- | --- | --- |
| 301a | B41 | `137a` · `157` | `64` · `73` · `75a, b` · `79` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4091) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4093) |
| 301b | B41 | `165` · `162a tr A & B` | `220` · `257b` · `280a, b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4095) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4098) |
| 302 | B41 | `96` · `117` · `118` | `241` · `244` · `366` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4102) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4104) |
| 303 | B41 | — | `239` · `330a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4110) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4118) |
| 304 | B41 | `285` · `288` · `289` · `292` | `211` · `220` · `248` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4122) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4124) |
| 305 | B41 | `697b ch A to B` · `818c ch A to A-8 & CH to B` | `323` · `364a` · `255; 364c` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4128) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4131) |
| 306 | B41 | `308a` · `299` | `316` · `64` · `73` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4135) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4137) |
| 307 | B41 | `31` · `36 -*` · `38` | `322b` · `325` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4141) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4145) |
| 308a | B41 | `306` · `299` | `316` · `308b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4149) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4153) |
| 308b | B41 | `1461d tr A & B` · `290` | `295a` · `256` · `43` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4155) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4158) |
| 308c | B41 | `63` | — | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4160) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4165) |
| 309 | B41 | `453 ch A to A-8; 468 ch A to A-8` · `470 ch A to A-8` | `397 ch A to A-8 & A-3 to A` · `400 ch A to A-8 & A-3 to A` · `402 ch A to A-8 & A-3 to A` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4169) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4171) |
| 310 | B41 | `908` · `1105` | `315` · `345 tr B & B-3` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4175) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4177) |
| 311 | B41 | `958` · `1062` | `311` · `114` · `125a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4181) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4183) |
| 312 | B41 | — | `335` · `1119` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4187) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4194) |
| 313 | B5 | `110` · `111` · `112` | `234b` · `315` · `351a` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4202) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4205) |
| 314 | B5 | `233` · `220` · `330` | `337b tr B & B-3` · `421 tr B & B-3` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4209) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4215) |
| 315 | B5 | `286` · `310` | `24a, b, c, d, e tr B & B-3` · `345 tr B & B-3` · `246b` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4219) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4222) |
| 316 | B5 | `146` · `308a` · `40b` | `341` · `360a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4226) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4228) |
| 317 | B5 | `316` · `319` · `286` · `341` | `404` · `177` · `208; 421 tr B & B-3` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4232) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4234) |
| 318 | B5 | `284` · `291` | `280a; 97` · `236` | C1、C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4238) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4241) |
| 319 | B5 | `221a` · `599` | `168` · `157 ch A-3 to A-2` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4245) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4247) |
| 320 | B5 | `56` · `62` · `85a, b` | `421 tr B & B-3` · `352b` · `364b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4251) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4254) |
| 321a | B5 | `898` · `899 -*` | `917` · `922 -*` · `246b -*` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4258) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4260) |
| 321b | B5 | `220` · `330a` | `321a; 364b` · `325 ch B to A` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4262) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4266) |
| 322a | B5 | `85a` · `736` | `176b` · `234b` · `253` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4270) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4273) |
| 322b | B5 | `781` · `924b` | `246b` · `963` · `964a` · `971` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4275) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4279) |
| 323 | B5 | `23a, b` · `331` · `332` | `229` · `347a` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4283) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4286) |
| 324 | B5 | `238` · `256` | `94a` · `325` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4290) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4292) |
| 325 | B5 | `286` · `307` · `324` | `14a, b` · `31` · `976` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4298) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4300) |
| 326 | B5 | `20a` · `24a` · `22a` | `268` · `993` · `995` | C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4304) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4310) |
| 327a | B5 | `322a tr A & B` · `317 tr A & B` | `45b` · `55` · `57` · `68` · `71a` · `82a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4314) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4316) |
| 327b | B5 | `15a` · `23a, b` | `270` · `264` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4318) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4321) |
| 328 | B23 | `770a` · `777` · `797 -*` | `64` · `336a; 351a` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4328) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4332) |
| 329 | B23 | `273` · `330a` · `292` | `139` · `314` · `318 ch A-3 to A-2` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4336) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4339) |
| 330a | B23 | `149` · `3a` · `10b` · `27` | `239` · `253` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4343) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4346) |
| 330b | B23 | `276` · `117` | `330a; 135` · `347b` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4348) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4352) |
| 331 | B6 | `31` · `34` | `324` · `336c tr B & B-3` · `347a` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4359) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4362) |
| 332 | B6 | `23a` · `23b` | `323` · `324` · `327b` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4366) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4369) |
| 333 | B7 | `59` · `236 tr A & A-3` · `1175a` | `267 tr A & A-3` · `1200` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4376) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4379) |
| 334a | B7 | `8a` · `4b` | `287` · `1006b` · `1356` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4385) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4388) |
| 334b | B7 | `379 ch B to B-8` · `377a ch B to B-8` | `73` · `80a, b` · `134a, b` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4390) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4393) |
| 335 | B7 | `1099` · `1119` · `312-4` | `237` · `1203` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4397) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4399) |
| 336a | B7 | `284` · `313` · `328` | `267` · `351a` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4403) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4408) |
| 336b | B7 | `232` · `2c` | `340` · `983 ch A-8 to F-B` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4410) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4416) |
| 336c | B7 | `331 ch B to B-3` · `332 ch B to B-3` | `238` · `688; 31; 244 ch B to B-3` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4418) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4421) |
| 337a | B12 | `256` · `324` | `126 ch B to B-3; 623` · `126 ch B to B-3; 701` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4427) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4430) |
| 337b | B12 | `94a` · `324` | `393` · `406` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4432) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4436) |
| 338 | B12 | `1175a` · `1180` · `1181` | `1195` · `1201` · `568a ch “married to” to “sweetheart of”` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4440) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4443) |
| 339 | B12 | `233` · `719a` · `750` · `917` | `334a` · `336a` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4447) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4450) |
| 340 | B12 | `41a` · `218a` · `218b` | `94a` · `256` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4454) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4457) |
| 341 | B12 | `261` · `239` | `373` · `376` · `393` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4461) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4465) |
| 342 | B21 | `175` · `176a, b, c` | `212b` · `1445` | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4475) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4479) |
| 343 | B21 | `41a, b` · `85a` · `334a, b` | `408` · `412` · `424` | C1、C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4483) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4487) |
| 344 | B21 | `145` · `153` · `170` | `539a` · `548a` | C1、C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4491) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4497) |
| 345 | B21 | `322b ch B to B-3` · `326 ch B to B-3` | `372` · `458a` | C1、C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4501) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4506) |
| 346 | B21 | `23a, b` · `34` | `261` · `264` · `323` · `325` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4510) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4515) |
| 347a | B50 | `287` · `288` · `289` · `293` · `305` · `323` | `377a` · `379` | C1、C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4521) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4525) |
| 347b | B50 | `98` · `117` | `373` · `385a` | C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4527) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4530) |
| 348 | B50 | `347a -*` · `346 -*` | `372` · `376` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4534) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4538) |
| 349 | B50 | `283` · `335` | `501` · `504b` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4542) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4549) |
| 350 | B50 | `1223a ch A to F-B & A-4 to A` · `1223b ch A to F-B, A-4 to A & A-8 to A-3` | `572` · `574a` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4555) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4560) |
| 351a | B50 | `266` · `313` | `379` · `381` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4564) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4568) |
| 351b | B50 | `311` · `335` | `391` · `411a, b` | C1、C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4570) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4574) |
| 352a | B50 | `299` · `311` | `375` · `14` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4578) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4583) |
| 352b | B50 | `300` · `313` | `449` · `451` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4585) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4588) |
| 353 | B50 | `169` · `139` | `424` · `430` | C4、C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4592) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4597) |
| 354a | B50 | `32` · `36` | `452` · `462` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4601) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4605) |
| 354b | B50 | `10c` · `36` | `230` · `379` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4607) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4612) |
| 355 | B50 | `189` · `188a` | `375` · `419` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4616) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4619) |
| 356 | B50 | `104` · `330a ch A to A-3` | `410` · `455a` · `469` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4623) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4626) |
| 357 | B50 | `49` · `105` | `442` · `515` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4630) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4636) |
| 358 | B50 | `232` · `2c` | `391` · `399` | C2、C4、C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4640) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4645) |
| 359 | B50 | `3a, b` · `27` | `381; 396` · `401` | C2、C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4651) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4654) |
| 360a | B15 | `177` · `276` · `316` | `562` · `571` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4661) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4664) |
| 360b | B15 | `20a, b` · `24a, b` | `380` · `405` | C2、C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4666) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4670) |
| 361a | B15 | `215a` · `256` | `585a` · `589` | C1、C4、C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4674) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4679) |
| 361b | B15 | `282a` · `287` | `428` · `431` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4681) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4685) |
| 362 | B15 | `70` · `73` | `419` · `460` | C2、C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4689) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4695) |
| 363a | B15 | `55` · `287` · `302` · `329` · `330a` | `473` · `484a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4699) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4702) |
| 363b | B15 | `295a, b` · `118` | `517` · `532a` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4704) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4707) |
| 364a | B15 | `245 ch A to B & A-3 to B-3` · `305` | `431` · `437` | C1、C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4711) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4715) |
| 364b | B15 | `316` · `320` | `540` · `561` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4717) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4721) |
| 364c | B15 | `255` · `282a` | `551` · `575` | C2、C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4723) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4727) |
| 364d | B15 | `850a, b` · `1075a, b` | `826` · `828` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4729) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4733) |
| 365a | B20 | `9a -*` · `190` | `230` · `373` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4741) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4744) |
| 365b | B20 | `101b` · `599` | `167a` · `432a` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4746) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4750) |
| 365c | B20 | `24a, b ch B to BX` | `432a, b ch B to BX` · `437 ch B to BX` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4752) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4755) |
| 365d | B20 | `188b ch B to BX` · `365a, b, c` | `167a ch B to BX` · `432b ch B to BX` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4757) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4760) |
| 366 | B20 | `302` · `117` | `117; 116; 167a` · `370` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4764) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4767) |
| 367a | B20 | `289` · `1075a` · `1079` | `469` · `524a` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4771) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4773) |
| 367b | B20 | `24a, b, e` | `369` · `428` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4775) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4779) |
| 368a | B20 | `285` · `641` | `205; 361b **-***` · `325` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4783) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4787) |
| 368b | B20 | `659` · `1260 ch A-8 to F-B` | `403` · `558` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4789) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4792) |
| 368c | B20 | `171` · `162a` | `312-1` · `313` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4794) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4797) |
| 368d | B20 | `818d ch A to A-8 & CH to B` · `1051` · `1054` | `449` · `458a` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4799) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4806) |
| 368e | B20 | `270 ch B to B-3` · `278 ch B to B-3` · `528` | `241 ch B to B-3` · `254 ch B to B-3` · `307 ch B to B-3` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4808) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4812) |
| 369 | B21 | `107` · `367a` | `457` · `460` · `501` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4824) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4827) |
| 370 | B21 | `366` · `367b` | `581` · `586` · `575; 918b` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4831) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4835) |
| 371 | B21 | `59` · `368b` | `385a` · `1070 ch B to B-8` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4839) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4841) |
| 372 | B21 | `345` · `348` | `369` · `394` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4845) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4849) |
| 373 | B21 | `341` · `365a` | `418` · `429a` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4853) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4856) |
| 374 | B21 | `9a, b` · `190` · `239` | `413` · `441` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4860) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4863) |
| 375 | B21 | `114` · `491a` · `1060 ch A to B` | `419` · `427` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4867) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4870) |
| 376 | B21 | `253` · `341` | `403` · `410` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4874) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4877) |
| 377a | B21 | `347a` · `421` | `496a` · `499a` | C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4881) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4884) |
| 377b | B21 | `656` · `781` | `388` · `638` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4886) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4891) |
| 378 | B21 | `59` · `234a` | `417` · `473` · `480` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4895) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4898) |
| 379 | B21 | `351b` · `354b` | `388 -*` · `460` · `483a, b; 352b` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4902) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4905) |
| 380 | B21 | `553` · `561` · `562 -*` | `434a` · `446a` · `568d` · `396` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4909) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4913) |
| 381 | B21 | `359` · `367a` | `396` · `420` · `464` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4919) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4923) |
| 382 | B21 | `1002; 988` · `1285b` · `422a` | `440` · `465` · `572` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4927) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4931) |
| 383 | B21 | `8a` · `148` · `234a` | `386` · `391` · `416` · `475` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4935) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4938) |
| 384 | B21 | `574b` · `1009a, b ch B to M-A & SN to A` | `1067` · `1067 ch B to M-A` · `1068` · `518` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4942) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4945) |
| 385a | B21 | `341` · `365a` · `368b` | `520` · `526` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4949) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4952) |
| 385b | B21 | `812a ch A-4 to B-2` · `836 ch A to B & A-2 to B-2` | `552b; 1441b` · `576a, b` | C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4954) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4959) |
| 386 | B21 | `539a` · `542` | `391` · `393` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4963) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4967) |
| 387 | B21 | `484a; 490a` · `370` | `385a` · `474` · `497` · `576a; 498` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4971) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4975) |
| 388 | B21 | `464` · `486a` · `509` · `573b` | `305` · `319` · `322b` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4979) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4985) |
| 389 | B21 | `23c, d` · `27` · `365b` | `245 ch A to SN-A, son of A` · `305 ch B to D-B, daughter of A’s second wife` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4989) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:4997) |
| 390 | B21 | `709 -*` · `808a -* ch B to A-2` · `1044b` | `506b ch A to A-2` | C1、C4、C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5003) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5010) |
| 391 | B21 | `369` · `539a` · `542` | `449` · `499a` | C1、C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5014) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5019) |
| 392 | B21 | `116; 53` · `498` · `515` | — | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5023) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5026) |
| 393 | B21 | `421` · `422a` | `409` · `454` | C2、C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5030) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5036) |
| 394 | B21 | `372` · `395` · `408` · `462` | — | C14 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5040) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5046) |
| 395 | B21 | `378` · `475` | `385a` · `394` · `427` · `440 *-**` · `471` · `473` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5050) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5053) |
| 396 | B21 | `380 -**` · `449` · `553` · `561` · `562` | `563a` · `506b tr A & B` | C7、C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5057) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5061) |
| 397 | B21 | `398a, b` · `418` | `738` · `1069 ch “daughter D-A” to “lover A-3”` · `1151` | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5065) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5068) |
| 398a | B21 | `369` · `370` | `380` · `400` · `418` · `507a, b` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5072) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5077) |
| 398b | B21 | `369` · `370` | `397` · `445a` · `478 tr A & B` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5079) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5082) |
| 399 | B21 | `508` · `524a` | `438` · `457` · `460` · `482` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5088) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5092) |
| 400 | B21 | `444` · `454` | `418 *-**` · `496a` · `499a` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5096) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5099) |

### 401–500

| P | B | PRE 前置 | POST 后续 | C 索引 | 转录位置 |
| --- | --- | --- | --- | --- | --- |
| 401 | B21 | `538 -*` · `581` | `538 *-***` · `545` · `546a` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5103) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5107) |
| 402 | B21 | `49 ch “lovers” to “man and wife”` · `437; 548` · `572` | `573b` · `1390` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5111) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5115) |
| 403 | B21 | `368b` · `376` · `407` · `454` · `493` | `453; 468` · `16a` · `946` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5119) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5123) |
| 404 | B21 | `261` · `290` · `291` | `261 ch B to A & A-3 to B-3` · `327a; 325` · `345 tr B & B-3` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5127) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5130) |
| 405 | B21 | `486 tr B & B-3; 474 ch B to B-3` · `578b tr B & B-3` | `496a` · `504b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5134) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5137) |
| 406 | B21 | `261 ch A-3 to A` · `284 tr A & A-3` | `462` · `489` · `499b` | C7 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5141) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5144) |
| 407 | B21 | `376` · `493` | `403` · `438` · `470` · `516` · `557a, b` · `558` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5148) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5151) |
| 408 | B21 | `378` · `500b` | `417` · `429a` · `464` · `486a` · `473` · `533` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5155) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5158) |
| 409 | B21 | `414` · `422a` · `436` | `423a` · `457` · `460` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5162) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5164) |
| 410 | B21 | `469; 532a; 1293a` · `469; 532a; 583b ch A-3 to A-5` | `411b ch A-3 to A-5` · `669` | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5168) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5171) |
| 411a | B21 | `445a -**` · `434a -*` · `414` | `469; 532a; 1293b` · `445 *-***` · `442` · `446a, b` · `449` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5177) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5179) |
| 411b | B21 | `469` · `492b` | `476b` · `483b` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5181) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5184) |
| 412 | B21 | `376` · `378` · `405` · `413` | `404 tr A & A-3` · `411a` · `418` · `557a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5188) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5193) |
| 413 | B21 | `190` · `261 ch A-3 to A` · `253` | `373` · `404 tr A & A-3` · `409` | C4、C7 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5197) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5203) |
| 414 | B21 | `376` · `916 ch B to B-2; 765 ch B to B-2` | `407` · `441` · `442` · `452` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5207) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5211) |
| 415 | B21 | `472 -*` · `365b, c ch BX to B` | `479` · `481` · `647` · `870a` · `14b ch A to A-3` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5215) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5218) |
| 416 | B21 | `227` · `441 -*` · `475 -*` · `558` · `761b` | `576a` · `578a, b` · `587` · `588` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5222) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5224) |
| 417 | B21 | `378` · `408` · `420` | `371` · `526` · `560` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5228) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5230) |
| 418 | B21 | `530` · `543` · `582` · `592` | `483b` · `507b` · `583b` | C4、C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5234) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5239) |
| 419 | B50 | `372` · `375` | `501` · `519a -*` · `1395` · `1445` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5246) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5250) |
| 420 | B50 | `395` · `406` · `408` · `494` | `429a` · `848 ch B to B-3` · `876 ch B to B-3` · `1209b` · `246 -*` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5254) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5257) |
| 421 | B50 | `131 ch B to B-3; 208 ch B to B-3` · `176a ch B to B-3` | `386` · `393` · `528` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5261) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5264) |
| 422a | B50 | `1002; 1285b` · `988` | `429a` · `465` · `486a` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5270) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5275) |
| 422b | B50 | `59` · `263 tr A & A-3` · `284 tr A & A-3` | `371` · `392` · `425; 1290b ch A to SN-A & F-A to A` | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5277) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5284) |
| 423a | B50 | `418 -*` · `426 -*` · `430` · `400` | `394` · `487` · `500a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5288) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5291) |
| 423b | B50 | `429b` · `484a -*` | `49` · `688 -*` · `897 add B` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5293) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5300) |
| 424 | B50 | `461` · `484a -*` · `523` | `546a` · `532b` · `582` · `574a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5304) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5307) |
| 425 | B50 | `349` · `363a` | `881` · `934` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5311) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5316) |
| 426 | B50 | `378` · `464` · `539a` | `377b` · `489` · `466a ch A-3 to A-2` · `550 ch A-3 to A-2` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5320) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5323) |
| 427 | B50 | `378` · `430` · `432a` · `438` · `463` · `513` | `423a` · `385; 520 ch B-3 to B` · `502` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5327) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5331) |
| 428 | B50 | `354a` · `356` | `424` · `455b` · `532b` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5335) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5338) |
| 429a | B50 | `420` · `422a` · `430 -*` · `471` · `473` | `1225` · `1233` · `1275` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5342) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5345) |
| 429b | B50 | `423b -*` · `471` · `473` | `423b *-****` · `484a` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5347) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5351) |
| 430 | B50 | `455b` · `461` · `491b` | `572` · `719` · `770a; 540` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5357) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5359) |
| 431 | B50 | `748; 700` · `924a` · `997b` | `484; 929` · `488a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5363) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5366) |
| 432a | B50 | `375` · `378` · `382` · `383` | `377b` · `393` · `394` · `419` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5370) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5373) |
| 432b | B50 | `354b` · `365b` · `155 ch AX to A` | `167a ch AX to A` · `486` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5375) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5379) |
| 433a | B50 | `1316` · `1317 ch A-8 to A-3` | `1310` · `1311` · `1323a ch B-3 to B` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5383) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5386) |
| 433b | B50 | `434a` · `450` · `494` | `444` · `434a, b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5388) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5390) |
| 434a | B50 | `553` · `561` · `562` | `434b` · `445a` · `572` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5394) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5397) |
| 434b | B50 | `433b` · `171` | `378 ch A to A-3` · `385 ch A to A-3` · `403 ch A to A-3` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5399) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5402) |
| 435a | B50 | `402 ch A to A-3` · `451` | `743b; 921` · `738` | C3、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5406) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5410) |
| 435b | B50 | `466b` · `510` | `487` · `489` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5412) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5417) |
| 436 | B50 | `458b` · `1061` | `584b` · `554` · `557a` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5421) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5425) |
| 437 | B50 | `681b` · `683` · `734` · `1368` | `402` · `548a` · `571` | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5429) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5431) |
| 438 | B50 | `503a` · `521; 1177 or 1178 or 1185` · `525` · `568b` | `402` · `659` · `884a ch A to B & A-5 to A` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5435) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5438) |
| 439 | B50 | `376` · `403 -*` | — | C6 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5444) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5450) |
| 440 | B50 | `488b` · `1211; 422a` | `917` · `963` | C4、C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5454) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5458) |
| 441 | B50 | `33 ch B to D-B & M-B to B; 258 ch A to B` · `421` · `422a; 422b -*` | `435b` · `440` · `442` · `446a` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5462) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5465) |
| 442 | B50 | `376; 642 -*` · `376; 646` · `403 -*; 739` | `642 *-**` · `599; 534` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5469) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5472) |
| 443 | B50 | `386 -*` · `408` | `394` · `486a; 552a tr A & B; 404 tr A & A-3` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5476) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5481) |
| 444 | B50 | `433b` · `492b` | `213 -*` · `476b` · `540` · `507a` · `568a` · `568b` · `573b` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5485) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5488) |
| 445a | B50 | `553` · `561` | `380 *-***` · `396` · `499a` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5492) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5497) |
| 445b | B50 | `284` · `573a` | `105` · `576b` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5499) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5505) |
| 446a | B50 | `494` · `495` · `580` | `446b ch “lover” to “friend”` · `507a` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5509) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5512) |
| 446b | B50 | `411b ch A-3 to A-2` · `433b ch A-3 to A-2` · `449 ch A-3 to A-2` | `400 ch A-3 to A-2` · `418 ch A-3 to A-2` · `446a` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5514) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5519) |
| 447 | B50 | `90 ch A to A-5` · `59 ch A to A-5` | `669 ch A-5 to “a pal of A-5’s”` · `669 ch A-5 to “a pal of A-5’s”; 738` · `870b ch A-5 to “a pal of A-5’s”` · `870a` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5523) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5528) |
| 448 | B50 | `450; 550` · `450; 1204; 502 tr B & A` | `557a` · `1258` · `1294` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5534) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5536) |
| 449 | B50 | `398b` · `411b -*; 445 *-**` · `433b; 583b` | `411a -*; 410` · `434a` | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5540) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5543) |
| 450 | B50 | `492b -**` · `494` | `451` · `557a` · `1204` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5547) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5550) |
| 451 | B50 | `450` · `418 -*` · `470` | `448` · `471 ch A to A-3` · `550` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5554) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5557) |
| 452 | B50 | `376` · `383; 403 -*` · `521` | `470` · `475` · `516` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5561) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5563) |
| 453 | B50 | `403` · `448` | `468` · `502` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5567) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5570) |
| 454 | B50 | `1a, b, d, e, f, g` · `421` · `422a` · `440 -*` | `400` · `408` · `451` · `467` · `477` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5574) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5578) |
| 455a | B50 | `428` · `455b` · `490a -*` | `430` · `532b` · `1293c` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5582) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5585) |
| 455b | B50 | `428` · `522` | `424` · `69` · `579a` | C1、C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5587) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5590) |
| 456 | B50 | `422b -*` · `430 -*` · `525` | `732` · `1447 tr A & A-8` [†](../Plotto/corrections.html#ref-456-after) · `1461a` | C4、C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5594) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5599) |
| 457 | B13 | `463` · `485` | `475` · `484a` · `499a` · `501` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5606) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5615) |
| 458a | B13 | `260b; 367b` · `326-1; 363a` | `445a -*; 396 -*` · `583c` · `589` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5621) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5625) |
| 458b | B13 | `423b-2` · `687 add B` · `691 add B` | `436` · `688 -*; 307 or 197 ch B to B-3 or 973` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5627) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5631) |
| 459 | B13 | `376` · `434a -*` · `495` · `503a` · `559` | `439` · `503b; 403` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5635) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5638) |
| 460 | B13 | `463` · `553` | `396` · `501` · `539b` · `1395` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5642) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5645) |
| 461 | B13 | `239` · `341` · `585b` | `484b; 770b, c` · `505` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5649) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5652) |
| 462 | B13 | `461` · `491b` | `905` · `907` · `913` · `928a` · `492b` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5656) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5658) |
| 463 | B13 | `408` · `420` · `491` | `419` · `427` · `429a` · `460` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5662) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5665) |
| 464 | B13 | `437` · `509` · `525` | `486b` · `548a, b` · `1200` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5669) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5671) |
| 465 | B13 | `422a; 486a` · `1295` | `572` · `952` · `1172 ch B to A & B-5 to A-5; 1204 ch B to A & B-8 to A-8` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5675) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5678) |
| 466a | B13 | `482` · `493` | `507b; 499a` · `500a` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5682) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5686) |
| 466b | B13 | `503b ch A-3 to A-7` · `495 ch A-3 to A-7` | `435b` · `524b` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5688) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5691) |
| 467 | B13 | `1339` · `1341` | `521` · `540` · `569 -*` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5695) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5699) |
| 468 | B13 | `403` · `486b` · `488b` | `453; 502` · `539b tr A & B` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5703) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5707) |
| 469 | B13 | `428` · `430 -*` | `411b` · `449` · `455a, b` · `532a, b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5713) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5715) |
| 470 | B13 | `407` · `412` | `400` · `418` · `451` · `743b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5719) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5721) |
| 471 | B14 | `450 tr A & A-3` · `451 tr A & A-3` | `473` · `480` · `489` | C3 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5728) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5731) |
| 472 | B14 | `476a` · `488b` · `503a` · `521` | `540` · `568a, b, c, d` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5735) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5738) |
| 473 | B14 | `378` · `420` · `548a tr B & B-3` · `572 ch A to A-3` | `533; 594b` · `486a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5742) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5746) |
| 474 | B14 | `376` · `378` · `420` | `392` · `830` · `880a` | C1、C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5750) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5754) |
| 475 | B14 | `383` · `454` | `1334a` · `1342a` · `1374` · `1375` | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5758) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5762) |
| 476a | B14 | `398a, b` [†](../Plotto/corrections.html#ref-476a-before) · `405` | `397` · `400` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5766) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5769) |
| 476b | B14 | `398b` · `449` · `483b` | `446b ch A-2 to A-3` · `483b` · `507a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5771) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5776) |
| 477 | B14 | `398b ch A-3 to A-2` · `446b` · `580` · `589` | `418 ch A-3 to A-2` · `423a` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5780) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5783) |
| 478 | B14 | `540` · `589` | `506a, b` · `507a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5787) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5789) |
| 479 | B14 | `382` · `386` · `426` | `545` · `557b` | C1、C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5795) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5798) |
| 480 | B14 | `426 -*` · `575` | — | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5802) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5806) |
| 481 | B14 | `64; 415` · `386` | `188b ch A to A-8` · `738` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5810) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5814) |
| 482 | B14 | `528` · `566a` | `546a` · `581` · `587` · `588` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5818) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5824) |
| 483a | B14 | `410 ch A-5 to A-3` · `433b` · `436` | `476b` · `483b; 519a, b` · `433a ch B to B-8` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5828) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5831) |
| 483b | B14 | `398b` · `433b` · `583b` | `411b` · `519b` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5833) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5835) |
| 484a | B22 | `429b` · `436` · `563c` | `420` · `457` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5842) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5845) |
| 484b | B22 | `375` · `491b` · `524a` | `763` · `754` · `770b` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5847) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5850) |
| 485 | B22 | `395` · `464` | `429a` · `499a` · `500a` · `501` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5854) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5857) |
| 486a | B22 | `378` · `382` · `383` | `386` · `368e` · `555b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5861) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5863) |
| 486b | B22 | `395` · `420` · `464` · `525` | `548b` · `1148a` · `1248` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5865) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5869) |
| 487 | B22 | `373` · `412` | `391` · `400` · `429a` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5873) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5877) |
| 488a | B22 | `93a` · `431` | `429b` · `563c` · `929` | C7 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5883) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5886) |
| 488b | B22 | `367a` · `368b` | `528` · `1291a` | C4、C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5888) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5893) |
| 489 | B22 | `486a` · `472` | `496a` · `556` · `886; 563a` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5897) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5900) |
| 490a | B22 | `484a -*` · `966 -*` | `484a *-**` · `576a` · `770a` | C4、C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5904) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5910) |
| 490b | B22 | `484b` · `461` | `1057b` · `1430b` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5912) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5917) |
| 491a | B22 | `372` · `461` | `419` · `420` · `463` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5921) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5924) |
| 491b | B22 | `510` · `585b` | `461` · `505` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5926) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5929) |
| 492a | B22 | `370` · `372` | `492b` · `593` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5933) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5937) |
| 492b | B22 | `370` · `372` | `476b` · `483b` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5939) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5947) |
| 493 | B22 | `485` · `486b` | `477` · `495` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5951) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5954) |
| 494 | B22 | `508` · `547` | `503b` · `568c` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5958) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5961) |
| 495 | B22 | `492a, b` · `494` | `503b` · `505 -*` · `507a, b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5965) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5967) |
| 496a | B15 | `489` · `509` · `539a` · `553` | `396` · `379` · `500a` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5975) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5978) |
| 496b | B15 | `420` · `478` · `486a` | `22b; 22a ch B to B-3` · `515 ch B to B-3` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5980) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5983) |
| 496c | B15 | `473` · `594b` · `395` · `435a` | `548a ch A to A-3` · `573b tr A & A-3` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5985) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5989) |
| 497 | B15 | `546a` · `575` | `498` · `1433b; 504a` · `578a, b` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5993) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:5996) |
| 498 | B15 | `576a` · `567 -*` · `579a; 578a` | `392` · `474` · `526` · `560` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6000) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6003) |
| 499a | B15 | `463` · `460` · `563a` | `494; 505 -*` · `507b` | C14 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6007) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6011) |
| 499b | B15 | `406` · `510` · `547` | `588` · `591` | C1、C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6013) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6016) |
| 500a | B15 | `549` · `553` · `561` | `396` · `575` · `956 ch A-8 to A; 578a` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6020) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6023) |
| 500b | B15 | `606` · `656` | `419` · `491a` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6025) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6029) |

### 501–600

| P | B | PRE 前置 | POST 后续 | C 索引 | 转录位置 |
| --- | --- | --- | --- | --- | --- |
| 501 | B15 | `369` · `373` · `457` | `532a` · `565` | C1、C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6033) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6037) |
| 502 | B15 | `572; 402 -*` · `430` | `548a` · `550` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6041) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6044) |
| 503a | B15 | `582` · `590` | `503b` · `544` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6048) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6051) |
| 503b | B15 | `503a` · `554` | `507b` · `557a` · `568c, d` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6053) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6056) |
| 504a | B15 | `405` · `485` · `492a` · `499b tr A & B` · `579a; 565` · `1133` | `534` · `546a` · `884b` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6062) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6066) |
| 504b | B15 | `493 ch B to B-3` · `528` · `578b tr B & B-3` | `389` · `391 ch B-3 to B-8` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6068) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6072) |
| 505 | B15 | `544` · `563b` · `585b` · `580` · `484b` · `908` | `474` · `455b` | C2、C10、C14 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6076) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6080) |
| 506a | B15 | `540` · `541` · `571` · `582` · `561 tr A & B, ch A-3 to B-3` | `496a, b` · `506b` · `536` · `546a` | C7 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6084) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6088) |
| 506b | B15 | `485` · `506a` · `770a` | `1451a ch A to B` · `1462` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6090) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6093) |
| 507a | B15 | `398a, b` · `411b` · `433b` · `444` | `536` · `568d` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6097) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6101) |
| 507b | B15 | `466a` · `543` | `568c, d` | C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6103) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6107) |
| 508 | B39 | `512` · `513` · `521` · `528` · `539a` · `579b` | `510` · `529b` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6114) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6116) |
| 509 | B39 | `382` · `420` · `500b` | `377a` · `385a` · `386` · `393` · `426` · `556` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6120) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6122) |
| 510 | B39 | `372` · `375` · `378` | `385a` · `393` · `435a` · `511` | C1、C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6126) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6130) |
| 511 | B39 | `513` · `484b -*` | `484b *-**` · `991` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6134) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6137) |
| 512 | B39 | `613` · `991` · `1073` | `900` · `917` · `952` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6141) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6144) |
| 513 | B39 | `511` · `768` | `771a` · `773 ch B to B-8` · `774` · `1077` · `1330` · `1335` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6150) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6154) |
| 514 | B39 | `581` · `565` | `516` · `503b ch “lover A-3” to “child CH”` · `507b` · `594b` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6158) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6161) |
| 515 | B39 | `585b` · `1106` · `1119` | `425` · `576a` · `578b` | C6 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6165) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6168) |
| 516 | B39 | `514` · `521` · `1341; 467 ch A-8 to CH` · `896 ch SN to CH` | — | C6 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6172) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6177) |
| 517 | B40 | `525` · `925 -*` · `957a` | `403` · `553` · `557a -*` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6183) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6188) |
| 518 | B40 | `384` · `543` · `574b` | `554` · `568c` · `578b` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6192) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6195) |
| 519a | B40 | `483a, b` · `519b -*` | `519b *-**` · `576b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6199) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6203) |
| 519b | B40 | `519a` · `591` | — | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6205) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6208) |
| 520 | B40 | `371` · `449 tr A & A-3` · `537` | `535 -* ch B to B-3, A to A-8 & A-3 to A` · `1204 ch B to B-3` · `1151 ch B to B-3` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6212) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6217) |
| 521 | B41 | `382` · `441 tr A & B` · `464` · `467` | `454` · `594c` | C3 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6224) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6226) |
| 522 | B41 | `574a` · `601` · `620` · `631` | `523` · `532a` · `532b` · `579a` · `583b` · `628` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6232) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6235) |
| 523 | B41 | `585b` · `680a` · `681a` | `398a` · `400` · `411b` · `455a` · `628` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6239) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6242) |
| 524a | B41 | `500b` · `1079` · `1132` | `380` · `443` · `474` · `566b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6246) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6250) |
| 524b | B41 | `408` · `466b` | `403` · `474 tr A & B` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6252) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6256) |
| 525 | B41 | `420` · `421` · `461` · `509` | `426` · `438` · `465` · `486b` · `548b` · `555a` · `556` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6260) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6262) |
| 526 | B41 | `474 -*` · `497` | `474 *-**` · `198` · `578b -*` · `588` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6266) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6269) |
| 527 | B41 | `347a` · `579b` | `585a` · `588` · `593` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6273) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6275) |
| 528 | B41 | `365a` · `382` | `393` · `420` · `555b` · `246b` · `368e` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6279) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6283) |
| 529a | B41 | `530` · `531` · `540` · `541` | `568a` · `573a` · `594c` · `496b` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6287) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6290) |
| 529b | B41 | `378` · `395` · `408` | `545` · `546a` | C2、C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6292) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6298) |
| 530 | B41 | `1132 ch A to B` · `1334a ch A to B` | `918b ch A to B` · `1358 ch A to B` · `1366 ch A to B` · `1375 ch A to B` · `529a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6302) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6305) |
| 531 | B41 | `574b` · `1009b ch B to M-A & SN to A` | `529a` · `543` · `557b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6309) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6312) |
| 532a | B41 | `469` · `583a` | `410` · `583b` · `1293a, b, c` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6318) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6321) |
| 532b | B41 | `469` · `522` | `455a` · `739` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6323) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6326) |
| 533 | B41 | `378` · `395` | `420` · `426` · `435a` · `471` · `473` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6330) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6333) |
| 534 | B41 | `376` · `378 tr B & A` · `413` | — | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6337) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6345) |
| 535 | B41 | `667` · `449; 537 ch A to A-3, B to B-3 & B-3 to B; 1070 ch A to A-3` | `695a ch A to A-3` · `557b ch A-2 to A-3` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6349) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6353) |
| 536 | B41 | `370` · `372` · `398a, b` · `433b` | `391 tr A & B & ch B-3 to A-3` · `396` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6357) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6364) |
| 537 | B29 | `378` · `385a` · `395` | `520` · `667 ch B to B-3` · `535 ch B to B-3, A to A-8 & A-3 to A` · `1070 ch B to B-3` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6371) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6376) |
| 538 | B23 | `438` · `561` | `401` · `545` · `546a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6383) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6388) |
| 539a | B23 | `399` · `954` · `966 -*` | `386` · `391` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6394) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6398) |
| 539b | B23 | `429a` · `430` · `460` · `540` | `388 -* tr A & B` · `496b` | C14 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6400) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6403) |
| 540 | B23 | `719` · `770a` · `743b ch B to A` | `506a, b` · `571` · `573b` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6407) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6411) |
| 541 | B23 | `1383` · `1389b` · `1397` · `1400` · `1401` | `1357` · `1425` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6415) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6420) |
| 542 | B23 | `405` · `420` | `377a` · `386` · `391` · `555a, b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6424) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6427) |
| 543 | B23 | `531` · `574b` · `994 ch B to M-A & SN to A` | `507a ch A-2 to M-A, mother of A` · `518` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6431) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6436) |
| 544 | B23 | `462` · `547` | `457` · `646; 594d` · `644; 594d` · `572; 573b` · `540; 506a, b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6440) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6443) |
| 545 | B11 | `528` · `539a; 553` | `576a` · `577` · `578a` | C6 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6450) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6455) |
| 546a | B11 | `706a, b, c` | `497` · `576a` | C6 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6459) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6462) |
| 546b | B11 | `828` · `885a` | `489` · `581` · `933` | C6 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6464) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6469) |
| 547 | B12 | `369` · `406` · `529a` | `499b` · `563a` · `573b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6477) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6480) |
| 548a | B12 | `681b` · `734; 402 -*` | `548b` · `550` | C4、C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6484) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6488) |
| 548b | B12 | `548a` · `486b` | `472` · `705` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6490) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6492) |
| 549 | B12 | `492a` · `494 ch A-3 to A-2` | `496a, b` · `507b ch A-3 to A-2` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6496) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6499) |
| 550 | B12 | `540` · `548a` · `681b` · `770a` | `568b, c, d` · `571` · `573b` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6503) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6505) |
| 551 | B12 | `515` · `397 ch A-3 to A-2` · `549` · `588` · `764` · `79 ch A to A-2 & A-3 to A` | `585a` · `392` · `474` | C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6509) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6511) |
| 552a | B12 | `510` · `547` · `561` | `551` · `568a, b, c, d` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6515) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6517) |
| 552b | B12 | `510` · `554` | `385b` · `568a` | C10、C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6519) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6524) |
| 553 | B12 | `410` · `411a` · `547` | `396` · `418` · `496a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6528) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6530) |
| 554 | B12 | `405` · `412` | `380` · `400` · `434b` · `438` · `503b` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6534) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6536) |
| 555a | B12 | `464` · `481` · `486a` | `377b; 408 ch B to B-3` · `556` · `552a ch B to B-3` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6540) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6544) |
| 555b | B12 | `486` · `1073` | `528` · `1379` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6546) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6550) |
| 556 | B12 | `485` · `486a` · `494 ch A to A-8 & A-3 to A` | — | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6554) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6557) |
| 557a | B12 | `398a` · `413` · `433b` | `665` · `669` · `738` · `743b` · `946` · `956` | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6563) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6567) |
| 557b | B12 | `470; 477` · `441; 477` · `503a ch A-3 to A-2` | — | C4、C6 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6569) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6573) |
| 558 | B26 | `368b; 403 -*` · `376` | `1061 ch A to A-3; 1075a, b ch A to A-3` · `857 ch A to A-3; 557a` · `568d` · `403 *-**` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6579) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6584) |
| 559 | B26 | `376` · `403 -*` | `403 *-**` · `438` · `568d` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6588) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6594) |
| 560 | B57 | `371` · `474` · `498` · `576a` · `577` · `578a` | `392` · `587` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6601) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6605) |
| 561 | B57 | `428` · `433b` · `562` | `434a` · `445a` · `538` · `553` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6609) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6611) |
| 562 | B57 | `381` · `434a -*` · `445a -*` | `377a` · `396` · `397` · `398b` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6615) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6620) |
| 563a | B37 | `460` · `547` | `487` · `499a, b` · `500a` · `501` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6627) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6629) |
| 563b | B37 | `378` · `395` | `443; 394` · `529b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6631) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6635) |
| 563c | B37 | `423b` · `429b` · `954 add B` · `974 add A` | `900 add B` · `963 add B` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6637) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6642) |
| 564a | B37 | `557a` · `569 -*` · `572` | `14b ch A to A-8; 405 ch A to A-8` · `564a tr A & B; 14c` · `20a ch A to A-8` · `31 ch A to A-8` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6648) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6652) |
| 564b | B37 | `373` · `376` · `450` · `452` | `385a` · `418` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6654) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6658) |
| 565 | B37 | `975` [†](../Plotto/corrections.html#ref-565-before) · `957a` · `976` · `1133; 1120` | `504a` · `1427b` · `1445 ch B to A` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6662) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6664) |
| 566a | B37 | `472 -*` · `473` | `410` · `445a` · `469` · `481` · `482` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6668) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6670) |
| 566b | B37 | `524a` · `579a` | `504a` · `1050` | C3 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6672) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6676) |
| 567 | B46 | `483a, b` · `492b` · `583b` | `1318` · `1319` · `1322` · `1323` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6683) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6687) |
| 568a | B46 | `397` · `398a` · `444` · `451` · `494` · `551` · `554` | — | C3 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6691) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6695) |
| 568b | B46 | `466` · `503a; 554` | `438; 550` · `503b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6697) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6701) |
| 568c | B46 | `446b ch A-2 to A-3` · `476a` · `483b` · `495` | `594e ch A-5 to A & last A to A-3` · `610` | C3 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6703) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6706) |
| 568d | B46 | `503a, b` · `550` · `554` · `558` | `705 ch A to A-3` · `712 ch A to A-3` · `738` · `895 ch A to A-3` | C3 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6708) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6711) |
| 569 | B46 | `730 ch A-3 to A-5` · `483a ch A-3 to A-5; 483b ch A-3 to A-5` | `594e` · `1244b ch A to A-5` · `1325 ch A to A-5` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6715) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6719) |
| 570 | B46 | `992 ch F-B to A; 641 ch F-B to A; 378 ch B to SM-B` · `948 ch F-B to A & M-B to SM-B` | `909 ch BR-B to SM-B` · `933` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6723) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6728) |
| 571 | B20 | `548a` · `660a` · `719a` · `750` · `770` | `540` · `550` · `572; 402` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6736) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6739) |
| 572 | B20 | `664` · `681b` · `1389a` | `402` · `502` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6743) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6746) |
| 573a | B20 | `70` · `290` | `445b` · `477` · `481` · `483b` | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6750) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6754) |
| 573b | B20 | `572` · `734; 1368; 548` | `913` · `918b` | C1、C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6756) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6760) |
| 574a | B20 | `601` · `606` | `549` · `579a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6764) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6767) |
| 574b | B20 | `522` · `574a` | `518` · `531` · `543` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6769) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6772) |
| 575 | B20 | `421` · `429b` · `464` | `576a, b` · `578a, b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6776) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6778) |
| 576a | B20 | `567` · `591` | `53` · `498` · `1334a` · `1345` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6782) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6785) |
| 576b | B20 | `49` · `445b` · `460` | — | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6787) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6790) |
| 577 | B20 | `55` · `376` · `377a` · `386` · `492a` | `474` · `497` · `971` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6794) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6798) |
| 578a | B20 | `420` · `464` · `485` | `918a` · `922a` · `923` | C14 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6802) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6805) |
| 578b | B20 | `382` · `421` · `486a` | `526` · `378 ch B to B-3` · `405 tr B & B-3` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6807) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6810) |
| 579a | B20 | `574a` · `566a` | `504a` · `565` · `884b` · `1353` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6816) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6819) |
| 579b | B20 | `347a` · `508` · `527` | `371` · `386` · `398b` · `407` · `491b` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6821) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6824) |
| 580 | B20 | `421` · `462` | `505` · `508` · `443` · `457` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6828) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6831) |
| 581 | B20 | `370` · `482` · `514` | `410` · `445a` · `515` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6835) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6838) |
| 582 | B20 | `427` · `461` · `464` | `394` · `443` · `499a` | C7 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6842) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6845) |
| 583a | B20 | `376` · `413` | `442` · `534` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6849) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6852) |
| 583b | B20 | `532a` · `561` · `585b` | `476b` · `483a, b` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6854) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6858) |
| 583c | B20 | `458a` · `470` | `418` · `476a, b` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6860) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6864) |
| 584a | B20 | `395` · `403 -*` | `403 *-***` · `590` · `1346; 1462` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6868) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6871) |
| 584b | B20 | `421` · `436` · `1061` | `409` · `1082a` · `1104` | C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6873) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6875) |
| 585a | B20 | `553` · `561` | `396` · `538` · `572 tr A & B` · `755` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6879) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6884) |
| 585b | B20 | `488b` · `522` · `523` | `484b` · `492b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6886) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6889) |
| 586 | B20 | `1377b ch B to B-3` · `1383` · `1384 ch B to A` · `1389b` · `1440 ch A to A-8` | `1352` · `1408` · `1425` · `1444` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6893) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6897) |
| 587 | B20 | `537` · `539a` · `577` | `922` · `984` | C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6903) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6907) |
| 588 | B20 | `376` · `420` · `515` | `441` · `451` · `467` · `492b` · `503a ch A-3 to A-2` · `551` | C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6911) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6914) |
| 589 | B20 | `540` · `555b` | `496b` · `506a` · `539b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6918) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6920) |
| 590 | B20 | `426 -*` · `584a` | `387` · `403` · `422b` · `552b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6924) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6927) |
| 591 | B20 | `483a, b` · `1137a; 179a` | `519a, b` · `851` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6931) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6934) |
| 592 | B20 | `398a -*` · `405` · `486a` · `485` | `398a *-**` · `398b *-**` · `403` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6938) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6940) |
| 593 | B20 | `441` · `454` · `492a` · `503a` | `450` · `484b` · `491b` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6944) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6946) |
| 594a | B20 | `542` · `566a` · `581` | `403` · `582` · `593` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6950) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6953) |
| 594b | B20 | `378` · `471` · `473` · `550 tr A & A-3` · `533` | `417` · `496c` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6955) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6959) |
| 594c | B20 | `485` · `493` · `555a, b` | `499a` · `500a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6961) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6964) |
| 594d | B20 | `410` · `532a; 1293a` · `1293b` | `499a, b` · `500a` · `695a, b` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6966) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6969) |
| 594e | B20 | `568d ch A-3 to A-5` · `569` | `738` · `743b` · `801 ch A to A-8` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6971) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6973) |
| 594f | B20 | `528` · `486a` | `534` · `1309b ch A-3 to B-3` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6975) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6979) |
| 594g | B20 | `475 ch A to A-2 & B to B-2` · `510 ch A to A-2 & B to B-2` | `57` · `279` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6981) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6985) |
| 595 | B21 | `935` · `1065 -*` | `85a` · `114` · `235` · `1065 *-**` · `1088` · `1243` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:6997) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7001) |
| 596 | B21 | `612` · `646 ch B to A & AX to A-5` · `1114` | `705` · `854 ch A-9 to A-5` · `884a` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7005) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7008) |
| 597 | B21 | `898` · `925 -*` · `1159 ch B to A-8 & A-4 to A` | `669 ch B to A & A-5 to A-7` · `750` · `775` · `783` · `1064` | C1、C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7012) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7016) |
| 598 | B21 | `1074` · `1090` · `1092` | `2b` · `786` · `803a` · `815a` · `817` · `822` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7020) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7024) |
| 599 | B21 | `442; 534 -**` · `793a` · `838` · `1168` | `534 **-***` · `365b` · `603a` · `594f` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7028) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7034) |
| 600 | B21 | `647` · `1198` | `848a; 664` · `12a` · `31` · `1218` · `1226` · `1230 ch A to A-8` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7038) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7041) |

### 601–700

| P | B | PRE 前置 | POST 后续 | C 索引 | 转录位置 |
| --- | --- | --- | --- | --- | --- |
| 601 | B21 | `111` · `704` · `981` | `257b ch A-3 to A-2` · `574b` · `621 ch A-5 to A-2` · `656` · `1337` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7045) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7048) |
| 602 | B21 | `176c` · `225` · `1338` | `361a` · `500a` · `850b` · `874` · `918a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7052) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7054) |
| 603a | B21 | `1273; 174 ch A-3 to A-2` · `426` · `446b` · `601` · `607` | `568c, d ch A-3 to A-2` · `280b ch A-3 to A-2` · `601` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7058) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7061) |
| 603b | B21 | `169` · `779` | `168` · `701` · `754` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7063) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7066) |
| 603c | B21 | `770b` · `793a, b` | `794` · `868` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7068) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7072) |
| 603d | B21 | `906` · `913` · `1174` · `1013 ch A-6 to A-2` | `997; 1007` · `1160` · `1168` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7074) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7077) |
| 604 | B21 | `299 ch F-B to A-8` · `409 ch A-3 to A-8` | `750` · `1279b ch A to A-8` | C1、C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7083) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7087) |
| 605 | B21 | `652a` · `1248` | `1220` · `1228 -*` · `1325` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7091) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7095) |
| 606 | B21 | `114` · `461` · `574a` · `602` · `958` | `500b` · `574b` · `700` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7099) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7102) |
| 607 | B21 | `937` · `1115` | `972` · `1007` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7106) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7109) |
| 608 | B21 | `652a` · `731` | `91` · `109` · `163` · `635` · `695a` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7113) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7117) |
| 609 | B21 | `196` · `201` · `982b` | `193` · `728 -**` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7121) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7124) |
| 610 | B21 | `654` · `750` · `754` | `651` · `707` · `717` · `1176` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7128) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7132) |
| 611a | B21 | `249` · `623` · `695a` | `864` · `1275` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7136) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7139) |
| 611b | B21 | `949a` · `954` | `815b` · `818b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7141) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7145) |
| 612 | B21 | `658` · `704` | `635` · `725` · `859` | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7149) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7154) |
| 613 | B21 | `926` · `927` · `928a` | `894` · `998 ch A-4 to A-5` | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7158) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7162) |
| 614 | B21 | `709` · `763` · `778` · `1166a` | `771a` · `1200` · `1222b` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7166) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7172) |
| 615 | B21 | `1g` · `78` · `857` · `1061` · `1150` · `1219 ch A to A-8` | `1104` · `1227b, c` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7178) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7183) |
| 616 | B21 | `679` · `743b` · `946` · `1244b` | `144` · `666` · `801` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7187) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7190) |
| 617 | B21 | `2a` · `59` · `412` · `768` · `1187` | `709; 786` · `814` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7194) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7198) |
| 618 | B21 | `1063` · `1071` · `1094` · `1126` | `1163a, b` · `1184` · `1164 ch A to A-2` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7202) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7205) |
| 619 | B21 | `601` · `602` · `606` · `212a` · `461` · `1343` | `621` · `865` · `879` · `1373` · `1388` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7209) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7212) |
| 620 | B21 | `113` · `131` · `726a` | `628 ch B to A-9, “A’s employer”` · `753` · `779` · `836` · `832` · `902` · `903` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7216) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7219) |
| 621 | B21 | `127a` · `522` · `619` · `246b ch A to AX` | `1455b` · `1424a` | C1、C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7223) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7229) |
| 622 | B21 | `611 ch A to SN` · `928b` | `698` · `628 ch A to SN & B to A` · `297 ch B to SX` · `674` · `734 ch A to SX` · `1053` · `1056` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7233) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7235) |
| 623 | B21 | `109` · `163` · `513` · `611a` · `798` · `815a` | `859` · `1168` · `1228` · `1264 tr A & A-2` · `1265a tr A & A-3` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7239) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7242) |
| 624 | B21 | `597` · `699a` · `712` · `750` · `777` · `787` · `857` · `1449` | `635` · `1448` · `1451a` · `1456` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7246) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7249) |
| 625 | B21 | `1202a` · `1220a` · `1227b, c` | `641` · `1155` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7253) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7258) |
| 626 | B21 | `959; 966-3` [†](../Plotto/corrections.html#ref-626-before) · `925 -*` | `627 ch B to D` · `227 ch B to D, A to A-8 & F-B to A` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7264) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7267) |
| 627 | B21 | `416` · `626 ch D to B` | `578a, b` · `633; 634` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7271) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7275) |
| 628 | B21 | `111` · `522` · `523` · `615` · `838` · `1086` · `1101` | `651` · `699a, b` | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7279) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7282) |
| 629 | B21 | `711a` · `726a` · `1162 ch A-5 to A` · `1163a ch A-4 to A-2` | `635 ch A-5 to A-2` · `1337` | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7286) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7291) |
| 630 | B21 | `1226` · `1214; 1227a -**` | `1268` · `1269 tr A & A-2` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7295) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7299) |
| 631 | B21 | `461` · `602` | `505` · `619` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7303) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7305) |
| 632 | B21 | `687` · `692` | `898 ch A to A-4` · `899 -* ch A to A-4` · `957c tr A & A-4` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7309) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7313) |
| 633 | B21 | `1338` · `1342a` · `1344` · `1347` · `1356` · `1357` · `1360` | `1391` · `1428` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7317) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7321) |
| 634 | B21 | `130` · `480` · `732` · `776` · `1350` | `762` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7325) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7328) |
| 635 | B21 | `249` · `608` · `612` · `624` · `629 ch A-2 to A-5` · `859` | `854` · `884a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7333) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7336) |
| 636 | B21 | `763` · `1166a` · `1196` · `1267a` · `1335` | `681b` · `705` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7340) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7344) |
| 637 | B21 | `778` · `1023` · `1024` · `1027` · `1029` · `1268` | `866` · `1209c tr A & A-2` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7350) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7354) |
| 638 | B21 | `259-2` · `377b` · `681a` · `732` · `753` | — | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7358) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7360) |
| 639 | B21 | `758 -*` · `768` · `898` · `925 -*` | `781` · `880` · `918a, b` | C1、C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7364) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7370) |
| 640 | B21 | `126` · `488a, b` · `904` · `1278a` | `557a` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7374) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7377) |
| 641 | B21 | `285` · `992` | `14a` · `223` · `368a` · `676` · `993` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7381) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7384) |
| 642 | B21 | `491b` · `585b` · `766` | `767` · `792a` · `870a` | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7388) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7393) |
| 643 | B21 | `60` · `470` · `1416` | `645` · `870a` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7397) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7404) |
| 644 | B21 | `147` · `544` | `179a, c` · `594d` · `824` | C1、C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7408) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7413) |
| 645 | B21 | `737b -*` · `737c; 737b *-**` | `648` · `669 ch A-5 to A` · `1135b` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7417) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7421) |
| 646 | B21 | `147` · `544` | `660b` · `669` · `743b` · `211` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7425) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7429) |
| 647 | B21 | `279` · `470` | `14a` · `738` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7435) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7439) |
| 648 | B21 | `645` · `647` · `1050` | `21` · `69` · `186` · `817` · `822` · `828` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7443) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7447) |
| 649 | B21 | `628 ch A to BR-B` · `770b, c ch A to BR-B` · `977` | `746` · `909` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7451) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7454) |
| 650 | B13 | `687` · `689` · `690` · `691` | `714` · `244` · `878a` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7461) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7464) |
| 651 | B13 | `1193` · `1282` · `1298` | — | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7468) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7480) |
| 652a | B13 | `651 -*` · `153` · `321b` · `385a` · `639 -**` | `651 *-**` · `639 **-***` · `650` · `658` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7484) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7487) |
| 652b | B13 | `180` · `212a; 726b` · `793a` | — | C6 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7489) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7493) |
| 653 | B13 | `651 -*` · `652b -*` · `655 -*` · `661` · `1267a` · `1419b` · `662 ch A-2 to A-5` | `651 *-**` · `652b *-**` · `655 *-**` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7497) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7501) |
| 654 | B13 | `40a` · `182b` · `208` · `385a` · `610` · `615` · `655 -*` · `732` · `787` | `655 *-**` · `656` · `657` · `826` · `853` · `1016a` · `1176` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7505) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7507) |
| 655 | B13 | `600` · `758 -*` | `619` · `681a` · `724` · `763; 655 ch “seriously wounded” to “killed”` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7511) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7514) |
| 656 | B13 | `751` · `961` · `1000` · `1079` | `500b` · `860` · `874` · `1029` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7520) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7524) |
| 657 | B13 | `23c` · `245` · `718a` | `771b` · `1222a, b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7528) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7532) |
| 658 | B13 | `612` · `1038` · `1130` · `1177` · `1247` · `1306` · `1233 -*` · `1275 -*` | `652b` · `1233 *-**` · `1275 *-**` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7536) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7540) |
| 659 | B13 | `10a, b, c` | `88` · `253` · `368b` · `1293b, c` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7544) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7548) |
| 660a | B14 | `1248` · `1130 ch AX to A-4` | `571` · `635 ch A-5 to A-4` · `653 ch A-5 to A-4` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7555) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7559) |
| 660b | B14 | `646; 147` · `252a, b` | `875b` · `884a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7561) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7565) |
| 661 | B14 | `898` · `957a` | `715a` · `1146 ch A to AX` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7569) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7572) |
| 662 | B14 | `1394 ch A to A-2` · `1436` | `653 ch A-5 to A-2` · `701 tr A & A-2` · `704` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7576) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7580) |
| 663 | B14 | `654` · `883 -*` | `628 ch B to A-3` · `883 *-**` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7584) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7587) |
| 664 | B14 | `130` · `314 -*` · `572` · `600` · `752` · `786` · `863a` | `799` · `824` · `856` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7591) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7594) |
| 665 | B14 | `557a` · `946` | `669 ch A-5 to A-3` · `945` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7600) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7605) |
| 666 | B14 | `27` · `152b` · `616` · `679` · `1244b` | `144` · `885a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7609) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7614) |
| 667 | B29 | `50` · `446a -*` · `449 ch A to A-8 & A-3 to A` · `520 ch B-3 to B` | `535 ch A to A-8 & A-3 to A` · `1461a ch A to B` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7621) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7625) |
| 668 | B29 | `285 ch F-B to M-B` · `976` · `978` | `33` · `368b` · `785` · `892 ch B-3 to M-B` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7629) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7632) |
| 669 | B29 | `410` · `447 ch A-5 to A-8` · `557 ch A-3 to A-5` · `597 ch A to B` · `667 -*` | `784` · `870b` | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7636) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7640) |
| 670 | B29 | `641 ch F-B to M-B` · `740` | `33` · `659` · `720 ch A to B` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7644) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7647) |
| 671 | B26 | `663 ch A to A-2` · `672; 764 -*` | `672; 671 -**; 764` · `671 -**; 807` · `841` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7654) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7659) |
| 672 | B26 | `671 -**` · `853` | `671` · `805 ch A-4 to A-2` · `807` · `809 ch A-5 to A-2` · `839` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7663) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7668) |
| 673 | B26 | `743a` · `1298` | `817` · `869` · `1209a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7672) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7678) |
| 674 | B18 | `622` · `755` · `1450` | `1053` · `1056` | C14 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7686) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7690) |
| 675 | B18 | `200` · `1108` | `215b` · `1134` · `1163a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7694) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7698) |
| 676 | B18 | `285` · `641` | `14a; 223` · `741` · `743a` · `871` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7702) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7706) |
| 677 | B18 | `145` · `455b` · `679` | `28a` · `183` · `239` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7710) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7713) |
| 678 | B18 | `668 ch M-B to SR-B` · `670 ch M-B to SR-B` | `14a` · `137b` · `737a` · `743b` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7717) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7720) |
| 679 | B18 | `1121` · `1244b` | `616` · `677` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7724) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7728) |
| 680a | B36 | `654` · `734` | `199` · `608` · `1188` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7735) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7738) |
| 680b | B36 | `680a` · `715b` · `257b` | `199` · `345` · `690` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7740) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7743) |
| 681a | B36 | `49` · `211` | `106` · `900` · `918b` · `963` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7747) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7750) |
| 681b | B36 | `313` · `572` | `548a` · `879` · `1368` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7752) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7755) |
| 682 | B36 | `687` · `689` · `690` · `937` | `244` · `728 -**` · `728 **-***` · `901` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7759) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7764) |
| 683 | B36 | `385a; 918a` · `732` · `857` · `897` | `560` · `1344` · `1345` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7770) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7774) |
| 684 | B36 | `930` · `921 ch B to F-B` · `1209a ch A to F-B` | `922a` · `681b` | C8、C11 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7778) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7785) |
| 685 | B19 | `130` · `176a, c` · `212a` · `438` · `711c` | `713` · `762` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7792) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7796) |
| 686 | B19 | `109` · `718b` | `197` · `918b` · `904` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7800) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7803) |
| 687 | B19 | `650` · `689` | `682` · `901` · `915` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7807) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7811) |
| 688 | B19 | `49` · `690 add B` | `226` · `244` · `307` · `458b` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7815) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7819) |
| 689 | B19 | `691` · `926` · `937` | `197` · `331` · `650` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7823) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7825) |
| 690 | B19 | `109` · `957a` | `682` · `686` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7829) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7832) |
| 691 | B19 | `1379` · `1388` · `1394` | `650` · `689` · `1426b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7836) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7838) |
| 692 | B19 | `690 -*` · `719b` | `632` · `690 *-**` · `878b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7842) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7844) |
| 693 | B19 | `1082a, b` · `1408` | `713` · `728 **-***` · `728 -** ch A to A-2 & CH to A` · `1419a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7848) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7851) |
| 694 | B19 | `470` · `676` · `740` · `916` · `1033` · `1207` | `31` · `179a, c` · `885a -*` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7857) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7861) |
| 695a | B20 | `385a` · `787` · `822` · `829` | `635` · `833` · `1064` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7868) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7872) |
| 695b | B20 | `608` · `623` | `299` · `1183` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7874) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7878) |
| 696 | B20 | `715c` · `695b` | `823` · `826` · `859` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7882) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7885) |
| 697a | B20 | `990` · `1006b` | `756` · `791` · `950 -*` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7889) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7892) |
| 697b | B20 | `818c ch A to A-8 & CH to A` · `818d ch A to A-8 & CH to A` | `245` · `944` · `1051` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7894) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7897) |
| 698 | B20 | `622` · `898` | `674` · `705` · `732` · `746 ch B to A` · `1068 ch B to A` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7901) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7904) |
| 699a | B20 | `608` · `610` · `623` · `1298` · `1300` | `624` · `635` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7908) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7912) |
| 699b | B20 | `651` · `652a` · `653` | `1142b` · `1209a` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7914) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7918) |
| 700 | B20 | `748` · `958` | `431` · `924a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7922) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7926) |

### 701–800

| P | B | PRE 前置 | POST 后续 | C 索引 | 转录位置 |
| --- | --- | --- | --- | --- | --- |
| 701 | B20 | `1249` · `1296` · `1304` | `832` · `987` · `1461a` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7930) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7933) |
| 702 | B20 | `863b, c` | `178 ch A to A-4` · `1162 ch A-5 to A-4` · `1164` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7937) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7941) |
| 703 | B20 | `68` · `96` · `486a` | `279 tr A & B, ch “husband of B-3” to “wife of A-8”` · `348` · `393` · `951` · `1461a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7947) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7950) |
| 704 | B20 | `139` · `601` · `607` · `716` | `770b tr A & A-2` · `790a` · `840` · `1227a` · `1402` · `1216 tr A & A-2` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7954) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7957) |
| 705 | B20 | `150` · `248` · `255` · `288` · `548b` · `568c` · `698` | `868 tr A & A-2` · `879` | C6 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7961) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7963) |
| 706a | B20 | `115` · `793a` | `546a` · `603a` · `726b` · `779` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7967) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7972) |
| 706b | B20 | `810` · `898` | `918b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7974) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7977) |
| 706c | B20 | `959` · `966-4` | `1233 ch A to A-2` · `808a tr A & B` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7979) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7983) |
| 707 | B20 | `610` · `866` | `1066` · `1311 ch A to A-4 & A-3 to A` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7987) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7989) |
| 708 | B20 | `770a` · `797` · `859` · `918a` · `952` · `864` · `611a` | `1275` · `1453` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7993) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:7996) |
| 709 | B20 | `836` · `1021a` · `1058` | `774` · `807` | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8000) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8003) |
| 710 | B20 | `130` · `180` · `726a` · `1356` | `757` · `1162 ch A-5 to A` · `1163a` · `1163a; 1163c` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8007) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8011) |
| 711a | B20 | `130` · `188a` · `525` | `856` · `875a tr A & A-2 and eliminate “prison cell”` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8015) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8018) |
| 711b | B20 | `798` · `985` | `808a` · `1161 tr A & A-4` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8020) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8024) |
| 711c | B20 | `154a` · `185` · `209 -*` · `347a` · `382` · `598` · `603a` · `607` | `826` · `209 *-**` · `827` · `828` · `866` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8026) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8029) |
| 712 | B20 | `1248` · `1282` | `1011 ch A to A-6 & A-5 to A` · `1013` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8035) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8038) |
| 713 | B20 | `662` · `685` · `692` · `693` | — | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8042) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8045) |
| 714 | B20 | `650` · `687` · `863a; 690` · `878a` | `197` · `244; 878c; 904` | C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8049) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8052) |
| 715a | B20 | `661` · `925 -*` | `635` · `963` · `1348a; 1455b` | C5、C11 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8056) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8061) |
| 715b | B20 | `680b` · `113; 257b` | `345` · `690` · `944` | C1、C14 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8063) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8067) |
| 715c | B20 | `212a` · `1323b` | `696` · `826` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8069) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8072) |
| 716 | B20 | `830 tr A & A-2` · `865 tr A & A-2` | `790a` · `1016a ch A-5 to A-2` · `1016b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8076) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8080) |
| 717 | B20 | `866` · `1162 tr A & A-2, ch A-5 to A-6` · `1180 ch A-4 to A-6` | `885a -*` · `1173 -*` · `1176` | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8084) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8087) |
| 718a | B20 | `255` · `257a` | `248` · `657` · `959` | C11 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8091) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8095) |
| 718b | B20 | `800 ch SN to A` · `928b -* ch SN to A & A to A-8` | `759` · `768` · `769` · `783` · `918b` | C14 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8097) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8101) |
| 719a | B20 | `130` · `314 -*` · `430` · `770a` | `540` · `571` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8105) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8108) |
| 719b | B20 | `690 -*` · `1116 -*` | `692` · `878b` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8110) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8114) |
| 720 | B20 | `288` · `1061` | `862` · `1374` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8118) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8121) |
| 721 | B20 | `706a, b, c` · `903` | `546a` · `1256` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8127) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8130) |
| 722 | B20 | `833` · `834` · `1298 ch A to A-5` | `634` · `664` · `693` · `711a` · `712 ch A to A-5 & A-6 to A` · `1013 ch A to A-5 & A-6 to A` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8134) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8137) |
| 723 | B20 | `998 ch A to A-5 & A-4 to A` · `1016a -*` | `1011` · `983 ch A to A-5 & A-8 to A` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8141) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8144) |
| 724 | B20 | `1227a -**` · `1377a` | `614` · `711b` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8148) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8152) |
| 725 | B20 | `833` · `1303 ch A-9 to A-5` | `1228 ch A-3 to A-5` · `1232 ch A to A-3 & A-5 to A` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8156) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8160) |
| 726a | B20 | `1060` · `1082a` | `710` · `809 -* tr A & A-5` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8164) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8167) |
| 726b | B20 | `180` · `782` | `652a, b` · `793a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8169) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8172) |
| 727 | B20 | `3a` · `297` · `425; 813; 821` · `800 ch B to A; 821` | `790b` · `833` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8176) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8179) |
| 728 | B20 | `686` · `687` · `1319b -*` | `875b` · `1319b ch A-2 to A` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8183) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8188) |
| 729 | B20 | `601` · `1334a` · `1382b` | `778 ch A to A-5; 1144 ch A to A-5; 1166 ch A to A-5` · `803b` · `944` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8192) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8196) |
| 730 | B20 | `918a` · `959` · `1014 ch A-5 to A-3` | `569 ch A-5 to A-3` · `802b tr A & B` · `977a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8200) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8205) |
| 731 | B20 | `109` · `608` · `708` · `808a` | `695b` · `815a ch A to A-8 & A-4 to A` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8211) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8214) |
| 732 | B20 | `288` · `654` · `683` · `698` | `634` · `638` · `1365` · `1374` · `1375` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8218) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8221) |
| 733 | B20 | `718b` · `723` | `652a` · `655` · `731` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8225) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8230) |
| 734 | B20 | `222b` · `315` · `430` | `437` · `548a` · `1128a -*; 918b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8234) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8238) |
| 735 | B20 | `912a ch A to A-8` · `913 ch A to A-8 & A-2 to A` | `762 tr A & A-8` · `815a ch A to A-8 & A-4 to A` · `822 ch A to A-8 & B to A` | C7 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8243) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8247) |
| 736 | B20 | `322a` · `737a` · `740` | `162a` · `594a` · `742` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8251) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8254) |
| 737a | B20 | `12b` · `36` · `60` · `62` · `162a` · `182a` · `225` · `226` · `643` | `93a` · `114` · `346` · `403` · `785` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8258) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8261) |
| 737b | B20 | `470` · `976` | `645` · `885b` · `890` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8263) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8268) |
| 737c | B20 | `470` · `1154a` | `645` · `792b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8270) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8275) |
| 738 | B20 | `60` · `223` · `397` · `435a` · `647` · `665` | `879 ch A to B` · `188b` · `880 ch A to B & A-2 to B-2` | C6 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8279) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8281) |
| 739 | B20 | `947` · `1293b` | `806 ch B-4 to B` · `792a; 21` · `1384 ch B to A` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8285) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8289) |
| 740 | B20 | `15a` · `327a` · `736` · `848b ch B to M-B` | `221a; 264` · `221a` · `738` · `746` · `872` · `892 ch B-3 to A` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8295) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8299) |
| 741 | B20 | `223` · `676` | `183` · `743a` · `869` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8303) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8306) |
| 742 | B20 | `57` · `585a` · `743a` | `758` · `955` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8310) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8316) |
| 743a | B20 | `223` · `435a` · `676` | `742` · `673` | C6 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8320) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8323) |
| 743b | B20 | `403` · `594e` · `646` | `750 ch A to B` · `921` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8325) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8328) |
| 744 | B20 | `816b` · `844a` · `1105` | `1240 ch A-3 to A` · `1391 ch A to B` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8332) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8334) |
| 745 | B20 | `947` · `948` | `14a` · `1207` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8338) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8341) |
| 746 | B20 | `89` · `212b` · `649` · `698 ch A to B` · `740` | `766` · `1328` · `1441a ch A to B` · `1373 ch A to B` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8345) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8348) |
| 747 | B21 | `41a` · `125a` · `111` | `604` · `606` · `619` · `979` | C7 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8358) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8362) |
| 748 | B21 | `941` · `958` | `111` · `700` · `929` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8366) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8370) |
| 749 | B21 | `965` · `966-1` · `1074` | `1238` · `1357 *-**` · `1391; 1461b` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8374) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8377) |
| 750 | B21 | `224` · `597` | `108` · `237` · `624` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8381) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8384) |
| 751 | B21 | `1061` · `1210` · `1102` | `811` · `918b` · `1104` · `1134 *-**` | C7 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8388) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8394) |
| 752 | B21 | `113` · `126` · `923` | `801 tr A & B` · `856` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8398) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8402) |
| 753 | B21 | `484b` · `524a` | `620` · `638` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8406) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8408) |
| 754 | B21 | `380` · `484b` · `807` | `829` · `832` · `865` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8412) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8414) |
| 755 | B21 | `49` · `585a` · `622` | `357` · `576b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8418) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8421) |
| 756 | B21 | `697a` | `1153 ch B to A; 1248` · `1388` · `1434` · `949a` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8425) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8428) |
| 757 | B21 | `114` · `710` · `726a, b` [†](../Plotto/corrections.html#ref-757-before) | `1163a` · `1163c` · `1164 tr A & A-4` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8432) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8435) |
| 758 | B21 | `57` · `742` | `21` · `817` · `955` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8441) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8446) |
| 759 | B21 | `718b` · `898` | `782` · `820 ch A-2 to A-8` · `830 ch A-2 to A-8` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8450) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8453) |
| 760 | B21 | `954` · `925` | `1d, f, g` · `231` · `44b` · `207` · `377b` · `595` · `625` · `751` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8457) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8459) |
| 761a | B21 | `1126; 779` · `793a` · `836` | `601; 705` · `793a; 603d tr A & A-2` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8463) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8465) |
| 761b | B21 | `383` · `837` | `385a` · `416` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8467) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8470) |
| 762 | B21 | `735 tr A & A-8` · `845 ch A-2 to A-3` · `1430a` | `868 ch A to A-8 & A-2 to A` · `1423 ch A to A-8 & AX to A` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8474) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8478) |
| 763 | B21 | `1146` · `1175a` | `868 ch A to A-8 & A-2 to A` · `963` · `1087` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8482) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8486) |
| 764 | B21 | `671 -**` · `672` | `671 **-***` · `1344 ch A-2 to A-3` · `1355` | C4、C7 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8490) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8495) |
| 765 | B21 | `376 ch B to B-2; 414 tr B & B-2` · `916` | `31` · `870a` · `891` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8499) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8502) |
| 766 | B21 | `56` · `1106` · `1121` | `642` · `746` · `893` · `1067` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8506) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8509) |
| 767 | B21 | `1152 ch B to B-2; 642 -**` | `642 **-***` · `918b ch A to B` | C1、C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8513) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8518) |
| 768 | B22 | `718b` · `1060 -*` | `617` · `639` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8526) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8529) |
| 769 | B22 | `675` · `718b` · `1060 -*` | `606 ch A to A-2; 1058` · `672; 906` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8533) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8536) |
| 770a | B22 | `430` · `461` | `540` · `550` · `571` · `708` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8540) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8544) |
| 770b | B22 | `490b` · `601` | `649 ch BR-B to A` · `704 tr A & A-2` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8546) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8549) |
| 770c | B22 | `524a` · `606` | `701` · `753` · `754` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8551) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8554) |
| 771a | B22 | `513` · `614` · `1337` · `1386a` | `780` · `802a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8558) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8561) |
| 771b | B22 | `299` · `657 -**` · `798` | `820 tr A & A-2` · `657 **-***` · `829` | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8563) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8568) |
| 772 | B22 | `600` · `608` · `612 ch A-5 to A-4` | `613 ch A-5 to A-4` · `623` · `635 ch A-5 to A-4` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8572) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8575) |
| 773 | B22 | `817` · `837` · `1154a` · `1159` · `1173` | `828` · `1171` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8579) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8582) |
| 774 | B22 | `513` · `709` · `772` | `780 ch A to A-4 & A-8 to A` · `859` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8586) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8591) |
| 775 | B22 | `1144 ch A to A-7` · `1212c ch A to A-7 & A-9 to A` | `1166b ch A to A-7` · `1008 ch A to A-7 & A-9 to A` | C4、C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8595) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8598) |
| 776 | B22 | `732` · `711b -*` | `634` · `1078` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8602) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8606) |
| 777 | B22 | `624` · `783` · `787` · `1199 -*` · `1342a` · `1389a` | `681b` · `705` · `1199` | C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8612) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8615) |
| 778 | B22 | `1143a ch A to A-8` · `1152` | `1144` · `1217a` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8619) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8622) |
| 779 | B22 | `289` · `840 -*` | `840 *-**` · `620` · `761a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8626) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8629) |
| 780 | B22 | `771a` · `1317` · `1386a` | `802a` · `1340 ch A-4 to A-8` | C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8633) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8637) |
| 781 | B22 | `898` · `983` | `377b` · `639` · `811` | C14 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8641) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8645) |
| 782 | B22 | `718b` · `759` | `807 ch A-2 to A-8` · `830 ch A-2 to A-8` · `839 ch A-2 to A-8` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8649) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8653) |
| 783 | B22 | `597` · `718b` · `777` | `775` · `1456 ch A-5 to A-7` | C1、C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8657) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8661) |
| 784 | B22 | `403` · `669` · `787 ch A to B` | `468` · `635 ch A to B` · `870b` | C7 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8665) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8668) |
| 785 | B22 | `668; 33` · `670; 33` | `420 ch B to M-B; 453 ch B to M-B` · `892 ch B-3 to A & B to M-B` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8672) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8676) |
| 786 | B23 | `598` · `833` · `1389a` | `664` · `828` · `1188 -*` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8683) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8686) |
| 787 | B23 | `1291b` · `1449` | `296` · `624` · `695a, b` · `1064` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8690) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8693) |
| 788 | B23 | `21` · `1127 ch CN to B` | `422b` · `647 ch A-6 to A` | C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8699) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8702) |
| 789 | B23 | `633` · `1331 -*` | `759` · `1331 *-**` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8706) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8709) |
| 790a | B23 | `830` · `865` | `919a` · `921 ch B to A` · `1183` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8713) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8718) |
| 790b | B23 | `838` · `1115` | `949b` · `952` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8720) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8725) |
| 791 | B23 | `697a` · `926` | `1434` · `1447` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8729) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8733) |
| 792a | B23 | `642 -**` · `739; 1401` | `21` · `822` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8737) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8744) |
| 792b | B23 | `737c` · `1154a` · `1172 ch B-5 to B-8` | `645` · `1204 **-***` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8746) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8750) |
| 793a | B20 | `599` · `603c` | `653` · `761a` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8757) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8761) |
| 793b | B20 | `79 ch A-3 to A-2` · `809 ch A-5 to A-2` | `108` · `715c` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8763) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8767) |
| 794 | B24 | `603d` · `671` · `1291b` | `1344` · `1371` | C7 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8774) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8777) |
| 795 | B24 | `110-3` · `182b` · `431` | `313` · `488a` · `918b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8783) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8785) |
| 796 | B24 | `687` · `973` · `976 ch B to A` · `1038 ch A-8 to A-3` · `1274 -*` | `1163c ch A-4 to A-3` · `1289b **-***` · `1274 *-**` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8789) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8792) |
| 797 | B24 | `930 ch F-B to A & B to D-A` · `919b` · `1298` | `964b` · `1461c ch B to D-A` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8796) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8800) |
| 798 | B24 | `1319a ch A to A-8 & A-3 to A` · `1438b` | `623` · `711b` · `1382a` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8804) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8809) |
| 799 | B24 | `24b` · `58a ch AX to A` · `185` · `737b ch B to A` · `773` · `786` | `249` · `347b` · `658` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8813) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8817) |
| 800 | B24 | `514 ch CH to SN` · `594c ch CH to SN` · `551 ch CH to SN` | `718b ch A to SN` · `821 ch A to B` · `853 ch A to SN` · `896` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8821) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8824) |

### 801–900

| P | B | PRE 前置 | POST 后续 | C 索引 | 转录位置 |
| --- | --- | --- | --- | --- | --- |
| 801 | B24 | `24a, b, c, d, e` · `27` | `45a` · `61` · `69` · `147` · `648` · `665` | C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8828) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8831) |
| 802a | B61 | `771a` · `780` · `1444 ch B to B-8` | `669; 738` · `741; 738` · `324; 738` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8838) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8840) |
| 802b | B61 | `833` · `841 ch A-2 to B` · `1417` | `422b` · `568a ch A to A-8` · `1154a` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8842) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8844) |
| 803a | B61 | `1337` · `1444` | `79 ch A to A-8` · `568c ch A to A-8` · `568d ch A to A-8` · `1456` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8848) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8851) |
| 803b | B61 | `606` · `729` | `792a` · `1166 ch A to A-8` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8853) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8856) |
| 804 | B21 | `926` · `928a` · `709 ch A-2 to A-4` | `608` · `623` · `808a` | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8866) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8872) |
| 805 | B21 | `600` · `613 -* ch A-5 to A-4` · `772 -*` | `613 *-** ch A-5 to A-4` · `608` · `623` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8876) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8879) |
| 806 | B21 | `162b` · `1157 ch B to B-4 & A to A-5` · `1241a, b` · `1244b` · `1220b ch A to A-8` | `801` · `152b` · `1159` · `1208 ch B to B-4` | C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8883) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8886) |
| 807 | B21 | `906 -*` · `913` | `906 *-**` · `603a, b, c, d` · `867` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8890) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8892) |
| 808a | B21 | `804 -** ch A-4 to B` · `778 -* ch A to A-5; 1214 ch A-2 to B; 1227 ch A-2 to B` | `21` · `706c ch A to B` | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8896) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8901) |
| 808b | B21 | `747 ch A to B & A-2 to B-2` · `773` · `766` · `800` | `747 *-** ch A to B` · `799` · `812a` · `870a` · `828` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8903) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8908) |
| 809 | B21 | `599 ch A-2 to A-5` · `612 -*` · `662 -* ch A-2 to A-5` · `793b -* ch A-2 to A-5` | `612 *-**` · `662 *-** ch A-2 to A-5` · `793b *-** ch A-5 to A-2` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8912) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8915) |
| 810 | B21 | `461` · `619` · `695a` · `929 -*` | `674` · `729 *-**` | C2、C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8919) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8925) |
| 811 | B21 | `751-1` · `781` | — | C11、C14 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8929) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8936) |
| 812a | B21 | `646 -* ch AX to A-4` · `808b` | `646 *-** ch AX to A-4` · `669 ch A-5 to A-4` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8942) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8945) |
| 812b | B21 | `982a ch A to F-B & NW to A` · `997a ch A to F-B` | `22a` · `115` · `367a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8947) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8951) |
| 813 | B50 | `425` · `551 ch CH to SN` · `594c ch CH to SN` | `821` · `881` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8958) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8961) |
| 814 | B50 | `114` · `176b` · `225` | `281c` · `367b` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8965) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8967) |
| 815a | B15 | `598` · `985; 623` · `890 ch B to A-4 & A-4 to A` | `866` · `998` · `1161` · `1163 tr A & A-4` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8974) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8978) |
| 815b | B15 | `611b` · `631` | `821 ch A to F-A & SN to A` · `1166b ch A-9 to F-A` | C2、C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8980) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8984) |
| 816a | B15 | `174` · `834` | `772` · `1265b` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8988) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8993) |
| 816b | B15 | `647` · `669` | `744` · `817` · `850a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8995) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:8998) |
| 817 | B15 | `598` · `610` · `955` | `801` · `837` · `870b ch A-6 to A` · `885a` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9002) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9006) |
| 818a | B15 | `598` · `610` · `1169` | `14a` · `828` · `870a; 870b ch A-6 to A & A-5 to A-4` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9010) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9015) |
| 818b | B15 | `887b` · `1329` | `837 tr A & B` · `1075b` · `850b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9017) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9020) |
| 818c | B15 | `905` · `914` | `305 ch B to CH` · `1089` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9024) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9028) |
| 818d | B15 | `898` · `926` | `245 ch A to CH` · `948 ch B to CH` · `1106 ch B to CH` · `1458 ch B to CH` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9030) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9033) |
| 819 | B15 | `646 ch AX to A` · `844a` · `850a` · `263 ch A-3 to A-5` | `1075b; 918b` · `922a` · `952` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9037) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9045) |
| 820 | B25 | `898` · `913` · `949b` | `790b` · `906` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9052) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9055) |
| 821 | B25 | `623 ch A to SN` · `628 ch A to SN` · `718b ch A to SN; 770a ch A to SN` | `1290b ch A to SN & F-A to A` · `601 ch A-2 to SN` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9059) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9062) |
| 822 | B25 | `648` · `737b` · `792a` · `876a` · `1172` | `1167` · `1171` · `1192` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9066) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9069) |
| 823 | B25 | `918a` · `955` · `972` | `876a` | C6 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9073) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9077) |
| 824 | B27 | `644; 147` · `1016a -* ch A to A-6 & A-5 to A` | `878c` · `943b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9084) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9086) |
| 825 | B26 | `641 ch B to D & F-B to A` · `1285a ch A to NW-A` | `1041` · `1270` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9093) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9096) |
| 826 | B26 | `793b` · `1228` · `1323b` | `1244b ch A to A-3` · `1278b ch A to A-3, B to B-3 & B-3 to B` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9100) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9103) |
| 827 | B26 | `711c` · `603b, c, d; 1334b` · `855` | `918b` · `1365` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9109) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9116) |
| 828 | B26 | `16a` · `818a -**` | `818a **-***` · `851 -*` | C9、C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9120) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9124) |
| 829 | B26 | `75a; 163` · `663` · `793b ch A-2 to A-3` · `1228` · `1323b` | `352b tr A & B` · `1244b ch A to A-3` | C1、C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9128) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9131) |
| 830 | B26 | `474 ch A to A-2` · `1021b` | `1323c-2 ch A to A-5 & A-8 to A` · `1337 ch A-8 to A-5` | C3 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9135) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9139) |
| 831 | B16 | `1024` · `1027` | `815 -* ch A-4 to A-2` · `824 ch B to A-2` · `1269` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9146) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9149) |
| 832 | B16 | `754` · `809 ch A-5 to A-2` · `1085` | `601; 631` · `601; 654; 628` · `730 ch A-3 to A-2` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9153) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9158) |
| 833 | B57 | `1334c` · `1337` | `1371` · `1413a` · `1449` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9165) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9167) |
| 834 | B53 | `1214` · `837 ch B to A-2` | `865 ch A to A-8 & A-2 to A` · `1227a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9174) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9176) |
| 835 | B43 | `116` · `1074` · `1090` · `1096` · `1111a` | `281c` · `749` | C1、C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9183) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9186) |
| 836 | B28 | `601 -*` · `671 -**` · `716` | `601 *-**` · `671 **-***` · `704` · `764` · `790a, b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9194) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9197) |
| 837 | B28 | `179a, b, c` · `188b -*` · `230 -*` · `382 -*` · `773 -*` · `851 -*` | `45a, b` · `188b -**` · `230 *-**` · `382 *-**` · `773 *-**` · `861 *-**` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9201) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9203) |
| 838 | B28 | `220 tr A & A-2` · `716` · `793a` | `790a, b` · `807` · `840` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9207) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9210) |
| 839 | B28 | `1061 ch A to A-2` · `1062 ch A to A-2` · `1063 ch A to A-2` | `607` · `918a ch A to A-2` · `922a ch A to A-2` · `1104 ch A to A-2` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9214) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9219) |
| 840 | B28 | `126 ch A to A-2` · `619 ch A to A-2` · `1314 ch A to A-2` | `779 tr A & A-2` · `880a tr A & A-2` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9223) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9228) |
| 841 | B28 | `313 ch A to A-2; 705 ch A to A-2` · `720 ch A to A-2; 705 ch A to A-2` | `868` · `1160` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9232) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9236) |
| 842a | B28 | `847` · `911` · `923` · `963` · `1061` | — | C6 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9240) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9242) |
| 842b | B28 | — | `257b` · `715b` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9244) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9248) |
| 843 | B28 | `59 ch B to B-2` · `239 ch B to B-2` | `294b ch A to B, A-2 to B-2 & B to A` · `849 ch B-4 to B-2` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9252) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9256) |
| 844a | B28 | `850a, b` · `1083` | `17a, b` · `257a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9260) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9262) |
| 844b | B28 | `256` · `324` | `243 ch B-2 to B-3` · `24a, b ch B to B-2` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9264) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9268) |
| 845 | B30 | `755 ch A to A-2; 922b ch A to A-2` · `926` | `876a ch B to A-2; 850b ch B to A & A to A-2; 880b tr A & A-2; 601` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9276) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9279) |
| 846 | B30 | `710 ch A to A-2` · `1145 ch A to A-2; 1161 ch A-4 to A-2` | `662` · `1058` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9283) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9286) |
| 847 | B30 | `911` · `914` | `842a, b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9290) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9293) |
| 848a | B30 | `74b` · `928a` · `970` | `772 ch A-4 to B` · `773` · `792a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9297) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9299) |
| 848b | B30 | `974` · `1118` | `505 -*` · `740 ch B to D-B & M-B to B` · `872` · `1445` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9301) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9304) |
| 849 | B30 | `173` · `1343 ch A to B` | `1245` · `839 ch A to B & A-2 to B-4` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9308) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9311) |
| 850a | B30 | `85a, b` · `114` · `115` · `718b` · `812a -* ch A-4 to A` | `801 tr A & B` · `814` · `844a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9315) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9318) |
| 850b | B30 | `818b -*` · `1075a` · `1126` · `1329` | `818b *-**` · `1075b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9320) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9323) |
| 851 | B21 | `87` · `176b` · `232` · `375` · `600` | `31` · `367b` · `500a` · `885a` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9333) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9339) |
| 852 | B21 | `1366` · `1428 -*` · `1433a, b, c` | `1428 *-**` · `1358` · `1375` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9343) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9345) |
| 853 | B21 | `1374 -*` · `1377b` · `1389b` · `1418b -*` | `1418b *-**` · `1374 *-**` · `1060` · `1134` · `1330` | C14 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9349) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9353) |
| 854 | B21 | `1346 ch A to A-9; 596 ch A-5 to A-9` · `1303` · `1290a ch A to A-9; 596 ch A-5 to A-9` | `884a ch A-5 to A-9` · `887a ch A-3 to A-9` | C1、C3 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9357) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9361) |
| 855 | B21 | `661` · `681a` · `1347` · `1391` | `732` · `1348a` · `1375` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9365) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9368) |
| 856 | B21 | `690` · `693` · `1419b` | `682` · `1419a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9372) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9375) |
| 857 | B21 | `858` · `862` · `1061` · `1078` · `1110` | `951` · `1104` · `1350` · `1374` · `1375` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9379) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9382) |
| 858 | B21 | `558 tr A & A-3` · `1061` | `439 tr A & A-3` · `1082a` · `1104` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9386) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9388) |
| 859 | B21 | `249` · `385a` · `623` · `786` | `828 tr A & B & ch B-5 to A-5` · `829` · `1291a ch A to A-5` · `1447` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9392) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9394) |
| 860 | B21 | `601` · `606` · `656` | `230` · `378` · `422b` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9398) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9401) |
| 861 | B21 | `718a` · `332 tr B & A` | `31` · `282b` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9405) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9409) |
| 862 | B21 | `288` · `937` · `1064` · `1075a` | `963` · `1075b` | C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9413) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9416) |
| 863a | B50 | `618` · `726a` · `954` · `1071` · `1094` | `690` · `719b` · `897` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9424) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9427) |
| 863b | B50 | `768` · `965` | `702` · `1164` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9429) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9432) |
| 863c | B50 | `461` · `606` | `1161 ch A to A-8` · `1162 ch A-5 to A-4` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9434) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9438) |
| 864 | B50 | `611a` · `770a` · `952` | `708` · `1199` | C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9442) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9451) |
| 865 | B50 | `216` · `314 -*` · `619` | `314 *-**` · `880a` · `867 tr A & A-2` | C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9455) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9458) |
| 866 | B50 | `92` · `637` | `707` · `717` | C1、C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9462) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9466) |
| 867 | B50 | `807` · `865 tr A & A-2` · `808a ch B to A-2` · `709` · `1319a` · `1214` | `1227a` · `839` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9470) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9474) |
| 868 | B50 | `601 ch A to A-2 & A-2 to A-8; 705 ch A to A-2` · `838` | `906` · `944` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9478) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9481) |
| 869 | B50 | `949a` · `955` | `641; 743a` · `647; 743a` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9485) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9488) |
| 870a | B50 | `62` · `134a` · `220` · `415` · `447` | `83` · `86` · `870b` · `1151` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9492) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9495) |
| 870b | B50 | `669` · `784` · `817 ch A to A-6` · `818 ch A to A-6` | — | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9497) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9500) |
| 871 | B50 | `313` · `676` | `1241b` · `1244b` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9506) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9510) |
| 872 | B50 | `740` · `1334a ch A to B` · `1342a ch A to B` | `1067` · `1069` · `1445` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9514) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9517) |
| 873 | B50 | `227` · `305` · `1458` | `802a` · `870b` · `893` · `1051` · `1055` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9521) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9524) |
| 874 | B15 | `430` · `606` · `680a` | `540` · `770a` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9531) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9535) |
| 875a | B15 | `823 -*` · `824 ch A to A-2` · `731 ch A to A-2` | `823 *-**` · `1344 tr A & A-2` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9539) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9542) |
| 875b | B15 | `233` · `660a` · `662` · `664` · `719a` · `179a tr A & B` | `367b` · `850a` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9544) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9546) |
| 876a | B15 | `3a` · `949b; 801` | `69` · `359` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9550) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9553) |
| 876b | B15 | `85b` · `97` · `134b` | `140` · `360a` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9555) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9559) |
| 877 | B15 | `895 ch A to A-2` · `1070 ch A to A-2` | `535 ch A to A-8 & A-3 to A-2` · `826 ch A to A-2` | C14 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9563) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9568) |
| 878a | B15 | `691` · `687` | `714` · `714; 197` | C1、C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9572) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9576) |
| 878b | B15 | `692` · `719b` | `686` · `690` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9578) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9581) |
| 878c | B15 | `244` · `331` · `714` | `347a` · `901` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9583) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9585) |
| 879 | B15 | `188b ch B to A & A to A-4` · `705` | `840 ch A-2 to A-4` · `850a ch B to A-4` · `865 ch A-2 to A-4` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9589) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9592) |
| 880a | B15 | `216` · `314` · `840 tr A & A-2` · `865` | — | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9598) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9602) |
| 880b | B15 | `805 ch A-4 to A & A to A-2` · `894 ch A-5 to A & A to A-2` | `831; 1269` · `1264` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9604) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9607) |
| 881 | B15 | `813` · `928b -*` | `928 *-**` · `499a` · `790b ch A-2 to SN` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9611) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9615) |
| 882 | B15 | `946 ch B to A` · `914` · `1239` | `665 ch B to A` · `963` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9619) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9623) |
| 883 | B15 | `1209a` · `1298` · `955` | `923 ch A-5 to A-3` · `1022` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9627) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9631) |
| 884a | B15 | `136 ch A-3 to A-5` · `596` · `660b` | `1344 -* ch A-2 to A-5` · `1132` | C1、C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9635) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9639) |
| 884b | B15 | `579a` · `976` · `1427b` · `1133` | `1375` · `1128a -*` · `922a` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9641) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9644) |
| 885a | B15 | `666` · `837` · `879 ch A to B & A-4 to A` | `31` · `191` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9648) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9651) |
| 885b | B15 | `144` · `146` · `306` · `483b` · `737b` | `31` · `870a, b` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9653) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9657) |
| 886 | B15 | `676 ch F-B to M-B` · `739` · `741 ch F-B to M-B` · `908` · `996; 1105` | `785` · `1067` · `1246` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9661) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9665) |
| 887a | B20 | `677 ch B to A; 1309a ch B to A & A to A-3` · `677 ch B to A; 568c` | `870a ch B to A` · `695a` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9672) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9676) |
| 887b | B20 | `682; 880b` · `937` | `1093` · `1132` · `1291b; 1195` · `1291b` · `1345` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9680) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9684) |
| 888 | B20 | `1418a; 1427a` · `1436; 1427a` · `1441a; 1427a` · `1426b -*` | `1366` · `1368; 1061` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9688) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9694) |
| 889 | B20 | `115` · `591` · `633` · `681a` · `708` · `1082b` | `888` · `1411` · `1418a; 1422a` | C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9698) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9701) |
| 890 | B20 | `87; 1100` · `470` · `1154a` · `1172` | `1025` · `1417` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9705) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9708) |
| 891 | B20 | `32; 35 ch A to A-3` · `765` | `31 tr A & B` · `94a` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9712) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9715) |
| 892 | B20 | `220` · `218a` · `340` · `946` | `53` · `405 tr B & B-3` | C6 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9719) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9722) |
| 893 | B20 | `27` · `124` · `227` · `514` · `594c` · `665` · `800 ch SN to CH` | — | C6 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9726) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9730) |
| 894 | B25 | `613` · `926` · `939` | `918a ch A to A-5` · `918b ch A to A-5` · `923 ch A to A-5 & A-5 to A-8` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9737) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9740) |
| 895 | B25 | `568d ch A-3 to A & A to A-5` · `667` · `1070` | `108` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9744) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9747) |
| 896 | B25 | `467 ch A-8 to SN` · `623 ch A to SN` | `516 ch CH to SN` · `725 ch A to B & A-5 to A` · `1291a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9751) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9756) |
| 897 | B21 | `618` · `954` · `1094` | `682` · `900` | C14 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9766) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9771) |
| 898 | B21 | `106 -*` · `492a` | `106 *-**` · `307` · `372` · `597` · `632` · `661` · `698` · `918b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9775) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9779) |
| 899 | B21 | `99` · `902` | `322b` · `377b` · `747` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9783) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9786) |
| 900 | B21 | `1330` · `1350` | `150` · `634` · `1348a` | C8、C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9790) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9794) |

### 901–1000

| P | B | PRE 前置 | POST 后续 | C 索引 | 转录位置 |
| --- | --- | --- | --- | --- | --- |
| 901 | B21 | `687; 244` · `878a` · `937` | `682` · `922b` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9798) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9801) |
| 902 | B21 | `675` · `718b` · `913` · `991` · `1079` · `1124` · `1148` · `1150` | `620` · `629` · `753` · `957b` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9805) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9809) |
| 903 | B21 | `850a` · `1143b` | `1143b; 1386b; 1408` · `1386b` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9813) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9816) |
| 904 | B21 | `197` · `244` | `347a` · `901` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9820) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9823) |
| 905 | B21 | `656; 927` · `768` | `628` · `1213` | C11 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9827) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9831) |
| 906 | B21 | `157 ch A-3 to A-2` · `836` · `838` | `80a ch A-3 to A-2` · `603b, c, d` · `807` · `841` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9835) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9839) |
| 907 | B21 | `918a` · `922a` | `943a` · `944` | C6、C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9843) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9847) |
| 908 | B21 | `65 -*` · `372` · `585b` | `65 *-**` · `310` · `505` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9853) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9856) |
| 909 | B21 | `649` · `628 ch A to BR-B` · `977a, b` | — | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9860) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9864) |
| 910 | B31 | `736 ch B to D-A` · `1105 ch B to D-A` | `1067 ch B to D-A` · `1151 ch B to D-A` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9871) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9875) |
| 911 | B31 | `698` · `914` · `914; 918a` | `912a` · `842a, b` · `922a; 923` | C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9879) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9882) |
| 912a | B31 | `695a` · `695b` | `735 tr A & A-8` · `762` · `911` · `1059` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9886) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9889) |
| 912b | B31 | `1311` · `1314` | `815a ch A to A-3 & A-4 to A` · `829 ch A-3 to A-8 & B to A-3` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9891) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9893) |
| 913 | B31 | `379` · `457 ch A to A-2` | `157 ch A-3 to A-2` · `603b, c, d` · `807` · `820` · `981` · `1007` · `1035` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9897) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9900) |
| 914 | B31 | `817 ch B to CH` · `911` | `847` · `963` · `1087` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9904) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9907) |
| 915 | B31 | `623` · `1186` · `1282` | `237` · `635` · `635; 708` · `864` · `1199` · `1209a` | C2、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9911) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9915) |
| 916 | B31 | `60` · `816b` | `88` · `143` · `414` · `694` · `765` · `844a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9919) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9922) |
| 917 | B32 | `512` · `952` · `971` | `259-3` · `967` | C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9929) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9934) |
| 918a | B32 | `80a` · `150` · `312-1` · `602` | `683` · `708` · `864` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9940) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9944) |
| 918b | B32 | `718b` · `898` | `639` · `686` · `751` · `767 ch B to A` · `819` · `894 ch A to A-8 & A-5 to A` | C14 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9946) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9948) |
| 919a | B32 | `940` · `949a` · `960` · `1082a` | `919c` · `928b ch A to F-A & SN to A` | C6 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9952) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9956) |
| 919b | B32 | `930 ch B to D-A & F-B to A` · `734` · `967` | `548a` · `550` · `684 ch F-B to A` · `797` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9958) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9962) |
| 919c | B32 | `615` · `1061` | `930 ch F-B to A & eliminate “whom she mistakenly thinks is dead”` · `928b ch A to F-A & SN to A` · `958` · `963` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9964) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9967) |
| 920 | B32 | — | `1275` · `931 ch B to A & M-B to F-A` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9971) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9978) |
| 921 | B32 | `279 -*` · `435a` | `279 *-**` · `743b` · `665` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9982) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9986) |
| 922a | B35 | `578a` · `819` · `894 tr A & A-5` · `918b` | `963` · `964a` | C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9993) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9997) |
| 922b | B35 | `158` · `606` | `259-2` · `263` | C14 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:9999) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10002) |
| 923 | B35 | `224` · `578a` | `894` · `998 ch A to A-5 & A-4 to A` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10006) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10009) |
| 924a | B35 | `700` · `1062` | `431` · `929` | C7 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10015) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10018) |
| 924b | B35 | `898` · `899` | `322b` · `751` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10020) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10024) |
| 925 | B35 | `139; 245 ch A to A-2 & A-3 to A` · `433b ch A to A-2 & A-3 to A; 411b ch A to A-2 & A-3 to A` | `922a` · `963` | C14 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10028) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10032) |
| 926 | B35 | `954` · `970` | `188b` · `613` · `791` · `804` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10036) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10039) |
| 927 | B35 | `926` · `928a` | `613` · `905` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10043) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10046) |
| 928a | B35 | `764 -*` · `769` · `772 -*` · `773 -*` · `805` | `764 *-**` · `772 *-**` · `773 *-**` · `807` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10050) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10053) |
| 928b | B35 | `800 ch B to A` | `568c ch A to A-8 & A-3 to SN` · `821` · `919a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10055) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10058) |
| 929 | B35 | `431; 488a` · `924a` | — | C7 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10062) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10065) |
| 930 | B35 | `919b -* ch A to F-B` · `1142b ch A to F-B` | `684` · `797 ch A to F-B & D-A to B` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10069) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10073) |
| 931 | B35 | `65 -*` · `83` · `143` · `766` · `1105` · `1106` | `1246` | C7 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10077) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10081) |
| 932 | B50 | `1111a` · `1074` | `598` · `835` · `1460` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10088) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10092) |
| 933 | B50 | `104` · `189` | `356` · `931` | C7 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10096) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10099) |
| 934 | B17 | `181b -*` · `425 -*` | `881` · `181b *-**` · `425 *-***` · `330b ch F-A to A & A to SN` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10107) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10110) |
| 935 | B17 | `718b` · `948 ch B to A` | `595` · `756` · `918b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10114) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10116) |
| 936 | B17 | `512` · `513` · `1006b` · `1073` | `991` · `1148a` | C11 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10120) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10124) |
| 937 | B17 | `687` · `689` · `690` | `197` · `244` · `682` · `901` · `973` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10128) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10132) |
| 938 | B17 | `941` · `1122` | `943a` · `944` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10136) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10139) |
| 939 | B17 | `485` · `922a` · `926` | `907` · `772` · `1167` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10143) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10146) |
| 940 | B17 | `939` · `900 -*` | `918b` · `919a, c` | C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10150) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10154) |
| 941 | B17 | `171` · `748` | `942` · `943a` · `922b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10158) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10161) |
| 942 | B17 | `903` · `941` | `601` · `632` · `944` | C1、C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10165) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10168) |
| 943a | B17 | `700` · `715b` · `729` | — | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10172) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10175) |
| 943b | B17 | `824` · `987` · `1014` · `1022` | `80b` · `136` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10177) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10180) |
| 944 | B17 | `171` · `549` · `715b` · `729` · `938` · `942` | `907` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10184) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10190) |
| 945 | B17 | `121` · `244` · `179a` · `162b -*` · `665` | `211` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10196) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10201) |
| 946 | B17 | `162b` · `211` · `279` · `403` · `557a` | `665` · `669` · `892` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10205) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10207) |
| 947 | B17 | `96` · `745` · `647` · `976` | `242` · `645` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10211) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10213) |
| 948 | B17 | `947` · `978` | `745` · `935 ch A to B` · `993` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10217) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10221) |
| 949a | B34 | `395` · `420 -*` · `915` | `148` · `155` · `420` · `628` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10228) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10231) |
| 949b | B34 | `246b -*` · `322b` | `833` · `834` · `838` · `876a` · `1209b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10233) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10237) |
| 950 | B34 | `1082b` · `1090` · `1111b` · `1131` | `900` · `1091` · `1098` · `1104` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10241) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10246) |
| 951 | B34 | `68` · `255` · `703` · `1304` · `1306` | `1295` · `1461a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10250) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10253) |
| 952 | B34 | `465` · `601; 1277b` · `606; 1277b` | `440` · `864` | C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10257) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10261) |
| 953 | B34 | `74a -*` · `604` · `651` | `664` · `719a` · `1409` · `1423` · `1225` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10265) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10268) |
| 954 | B34 | `106 -*` · `539a` · `863a` | `106 *-**` · `391` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10272) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10275) |
| 955 | B34 | `1298` · `1300` | `817` · `869` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10281) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10286) |
| 956 | B20 | `279` · `669 ch A-5 to A-8` · `557a` · `377a ch A to A-8` | — | C6 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10293) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10297) |
| 957a | B20 | `898 -*` · `899 -*` | `517` · `565` · `661` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10301) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10305) |
| 957b | B20 | `902` | `919b, c` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10307) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10311) |
| 957c | B20 | `692 ch A to A-4` · `719b ch A to A-4` | `632 tr A & A-4` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10313) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10317) |
| 958 | B33 | `748` · `918a` | `127b` · `311` · `326-3` · `700` · `905` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10324) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10328) |
| 959 | B33 | `861` · `954` · `1088` | `255` · `271` · `579b tr B & A` · `919c` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10332) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10334) |
| 960a | B33 | `922a -*` · `928b ch A to F-A & SN to A` | `919b` · `919c; 928b ch A to F-A & SN to A` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10338) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10341) |
| 960b | B33 | `902` | `705` · `919b, c` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10343) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10347) |
| 961 | B33 | `606` · `1079` | `628` · `656` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10351) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10353) |
| 962 | B33 | `740` · `946` | `737a` · `975` · `848b; 1445` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10357) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10360) |
| 963 | B36 | `322b` · `715a` · `763` · `862` · `914` · `922a` | `188b` · `563c` | C14 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10368) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10372) |
| 964a | B36 | `839 tr A & A-2` · `888` · `898` · `1418b -*` | `963` · `1418b *-**` | C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10376) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10379) |
| 964b | B36 | `540` · `797` · `1209a` | `963` · `964a` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10381) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10386) |
| 965 | B37 | `1060` · `1088` · `1091` | `749` · `863b` · `1101` · `1103` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10393) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10396) |
| 966 | B37 | `539a` · `965` · `1150` | `1058` · `1065` · `1075a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10400) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10405) |
| 967 | B37 | `770a` · `917` · `919b` · `864` · `797` · `763` · `918a` | `869` · `923` · `1199` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10409) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10413) |
| 968 | B37 | `926` · `939` | `773` · `786` · `937` · `74a, b` · `188b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10417) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10420) |
| 969 | B37 | `620; 962 ch B to A` · `620; 974 ch B to A` | `608` · `625` · `683` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10424) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10426) |
| 970 | B37 | `922a -*` · `926` · `927` · `928a` | `848a` · `613` · `612` · `707 tr A & A-4` · `772` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10430) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10433) |
| 971 | B37 | `322b` · `577` · `681a` · `863a` · `969` | `664` · `683` · `686` · `690` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10437) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10440) |
| 972 | B37 | `922b; 820` · `922b; 859 ch A to A-2` · `922b; 824 ch B to A-2` | `823` · `833` · `836` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10446) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10449) |
| 973 | B37 | `650` · `687` · `689` · `937` | `888` · `796` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10453) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10456) |
| 974 | B37 | `969 ch A to B` · `921` | `31` · `31; 763` · `563c` · `848b` · `916` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10460) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10463) |
| 975 | B37 | `741` · `743b` · `873` | `893` · `945` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10467) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10471) |
| 976 | B37 | `145` · `268` · `325` · `372` · `565` | `242` · `737b` · `796 ch A to B & A-3 to B-3` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10475) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10478) |
| 977a | B37 | `992 ch F-B to M-B` | `668` · `649` · `993` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10482) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10485) |
| 977b | B37 | `977a` · `976` | `730 ch A to BR-B` · `909` | C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10487) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10490) |
| 978 | B37 | `668` · `670` · `948` | `647` · `659` · `935 ch A to B` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10494) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10497) |
| 979 | B21 | `747; 606` · `769` · `898` | `610` · `635` · `1148b` | C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10507) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10512) |
| 980 | B21 | `1382a ch A to A-4; 985` · `718b` | `608 ch A to A-8` · `683 ch A to A-8` · `709 ch A to A-8 & A-2 to A` · `1161 ch A to A-8` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10516) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10519) |
| 981 | B21 | `830 tr A & A-2` · `865` | `601` · `836` · `838` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10523) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10526) |
| 982a | B21 | `611a ch A to NW` · `999 tr A & A-2` | `658` · `701 ch A-2 to NW` · `812b ch A to NW & F-B to A` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10530) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10533) |
| 982b | B21 | `193 -*` · `926` | `609` · `193 *-**` · `639 ch A to CH` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10535) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10538) |
| 983 | B21 | `433b ch A to A-8 & A-3 to A` · `1251 -*` | `313 ch F-B to A-8, A to A-2 & A-3 to A` · `380 ch A to A-8 & A-3 to A` · `1251 *-**` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10542) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10545) |
| 984 | B21 | `1001b -*` | `1001b *-**` · `1019` · `1044a` · `1001b -*; 1041 ch A to U` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10549) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10551) |
| 985 | B21 | `793b -* ch A-2 to A-4` · `805` · `809 ch A-5 to A-4` | `608` · `1438b` · `793 *-**` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10555) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10558) |
| 986 | B21 | `16a` · `1258` · `1293a` · `1293b` · `1309b` · `403 ch A to A-8; 468 ch A to A-8` | `363a` · `359` | C14 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10562) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10566) |
| 987 | B38 | `1319a` · `1214` | `867` · `1227a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10573) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10577) |
| 988 | B38 | `1023` · `1027` | `1211` · `1285b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10583) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10586) |
| 989 | B39 | `697a` · `990` · `991` · `996 ch B to A & M-B to M-A` | `936` · `1097a` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10593) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10596) |
| 990 | B39 | `258` · `697a` | `991` · `1130` · `1434` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10600) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10604) |
| 991 | B39 | `513` · `990` | `1433b; 719b; 878b; 650; 714; 197; 957a` · `1433b; 1082b; 24a; 181c; 1363` · `433b; 109` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10608) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10613) |
| 992 | B39 | `268 -*` · `976` | `368a` · `641` · `993` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10617) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10620) |
| 993 | B39 | `601 ch A to F-B; 705 ch A to F-B` · `606 ch A to F-B; 705 ch A to F-B` | `88` · `1032` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10624) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10628) |
| 994 | B39 | `574b ch A to SN, B to B-8 & M-A to B` · `1009a` | `543 ch B to B-8, A to SN & M-A to B` · `800` · `1067` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10632) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10635) |
| 995 | B39 | `747 ch A to F-B; 705 ch A to F-B` · `770a ch A to F-B; 634 ch A to F-B` | `828 ch A to B, B to F-B & B-5 to A-5` · `993` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10639) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10642) |
| 996 | B39 | `285 ch F-B to M-B` · `948` | `659` · `670` · `785` · `1151 ch B to M-B & D-B to B` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10646) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10649) |
| 997a | B20 | `830 tr A & A-2` · `865` | `139` · `820` · `846` · `906` · `1003` · `1007` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10656) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10659) |
| 997b | B20 | `925 -* ch A to U` · `926` · `958` · `700` | `431` · `865` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10663) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10669) |
| 998 | B20 | `613 ch A-5 to A-4` · `1277a ch A to A-4` | `923 ch A to A-4 & A-5 to A` · `1232 ch A to A-4 & A-3 to A` · `1267a ch A to A-4` | C3 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10673) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10677) |
| 999 | B20 | `611a ch A to NW` · `1024 ch A to NW` | `793a tr A & A-2` · `982a tr A & A-2` | C1、C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10681) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10685) |
| 1000 | B41 | `905` · `925 -*` | `1260a tr A & A-8` · `1291c` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10692) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10695) |

### 1001–1100

| P | B | PRE 前置 | POST 后续 | C 索引 | 转录位置 |
| --- | --- | --- | --- | --- | --- |
| 1001a | B41 | `127a` · `1123` · `1127` | `1201` · `1290b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10699) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10702) |
| 1001b | B41 | `117 ch F-A to U` · `1432 ch A to U & NW to A` | `984` · `116 ch B to B-8` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10704) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10709) |
| 1002 | B41 | `106 -*` · `988 -*` | `140` · `106 *-**` · `988 *-**` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10713) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10716) |
| 1003 | B41 | `818a -**` · `983 tr A & A-8` · `997a` | `818a **-***` · `1014` | C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10720) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10723) |
| 1004 | B41 | `249` · `263` · `1194 -*` · `1248` | `1194 *-**` · `1196` · `1221` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10727) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10730) |
| 1005 | B41 | `913 ch A-2 to BR-A` · `137a ch A-3 to BR-A` · `1021b ch A-2 to BR-A` | `157 ch A-3 to BR-A` · `446a, b ch A-2 to BR-A` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10734) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10737) |
| 1006a | B41 | `446b ch A-2 to A-5; 1291a ch A to A-5` · `1290b ch A to A-5` | `828 ch B to A & A-5 to A-8` · `1311 ch A-3 to A-5` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10743) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10745) |
| 1006b | B41 | `287` · `334a` · `756` · `936` | `900` · `942` · `950` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10747) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10750) |
| 1007 | B41 | `132` · `607` · `997a` | `296 ch A-3 to A-2` · `315` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10754) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10758) |
| 1008 | B41 | `775` · `1212c` · `775 ch A to A-9 & A-7 to A` | `610` · `614` · `1209a` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10762) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10766) |
| 1009a | B41 | `908` · `574b ch A to SN-B, M-A to B & B to B-8` | `384 ch B to B-8 & M-A to B` · `933` · `1009b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10772) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10775) |
| 1009b | B41 | `531 ch B to B-8, M-A to B & A to SN` · `994` · `1009a` | `543 ch B to B-8, M-A to B & A to SN` · `738` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10777) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10780) |
| 1010 | B41 | `152b` · `666` | `144` · `1309a ch A to A-5` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10784) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10787) |
| 1011 | B40 | `723` · `712 ch A to A-5 & A-6 to A` · `1013 ch A to A-5 & A-6 to A` | `1016a` · `1284` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10794) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10798) |
| 1012 | B40 | `276 ch A to GCH & F-A to A` · `288 ch A to GCH & “ancestor” to A` | `118 ch A to GCH & GF-A to A` · `628 ch A to GCH & B to A` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10802) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10806) |
| 1013 | B40 | `722 ch A to A-6 & A-5 to A` | `712` · `817 ch B to A-6` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10810) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10815) |
| 1014 | B40 | `171 ch A-3 to A-5` · `959` | `730 ch A-3 to A-5` · `884a` · `1003` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10821) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10825) |
| 1015 | B40 | `1174 ch A to A-5 & A-2 to A-8` · `1175a ch A to A-5` | `1175b ch A to A-5` · `1174 ch A to A-5; 1222a ch A to A-6 & A-3 to A-5` · `1282 ch A to A-5` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10829) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10833) |
| 1016a | B40 | `817 ch A to A-5 & B to A; 1011` · `1013 ch A to A-5 & A-6 to A; 1011` | — | C6 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10837) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10841) |
| 1016b | B40 | `972 tr A & A-2` · `1021b` | — | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10843) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10847) |
| 1017 | B40 | `712 ch A to A-5 & A-6 to A` · `816a ch A to A-5 & A-4 to A` | `713 ch A to A-5` · `918b ch A to A-5` | C1、C6 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10851) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10860) |
| 1018 | B42 | `606 ch A to F-A; 705 ch A to F-A or 638 ch A to F-A` | `268 tr B & A` · `943a` · `944` | C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10867) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10870) |
| 1019 | B42 | `791` · `1434` | `1287` · `1351` · `1414a` · `1422a` · `1424a` · `1427a` | C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10874) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10878) |
| 1020 | B42 | `70` · `445b` · `1075a, b` · `1125b` | `576b` · `802b` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10882) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10884) |
| 1021a | B42 | `769` · `836` · `265b -*; 836` | `603a tr A & A-2` · `807` · `744 ch B to A-2` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10888) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10892) |
| 1021b | B42 | `716` · `782 ch A-8 to A-2` | `1016b` · `1021a` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10896) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10899) |
| 1022 | B42 | `136 -*` · `883` | `136 *-**` · `280a; 136 *-**` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10903) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10906) |
| 1023 | B21 | `113` · `461` · `606` | `753` · `860` · `1290a` · `1373` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10916) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10919) |
| 1024 | B21 | `718b` · `1297` | `628` · `1084` · `1101` · `1144` · `1386a` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10923) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10926) |
| 1025 | B21 | `470` · `890` · `1033` · `1100` · `1154a` · `1172` | `933` · `1309a` · `1417` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10930) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10934) |
| 1026 | B20 | `622 ch A to F-A & SN to A` · `1024` | `1217b` · `1226 ch A to A-8 & A-5 to A` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10941) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10945) |
| 1027 | B20 | `770a` · `1023` | `637` · `1341` · `1354a` · `1373` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10949) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10951) |
| 1028 | B20 | `113` · `114` | `1146 ch A to A-9` · `1163a ch A to A-9 & A-4 to A` · `1168 ch A-2 to A-9` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10955) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10959) |
| 1029 | B20 | `522` · `523` · `620` · `656` · `1257` | `1217a` · `1236` · `1254` · `1256` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10963) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10966) |
| 1030 | B20 | `608` · `623` | `73` · `130` · `174` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10970) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10974) |
| 1031 | B20 | `926` · `1248` | `1194` · `1447` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10978) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10981) |
| 1032 | B20 | `745` · `993` | `1207` · `1454` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10985) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10989) |
| 1033 | B20 | `532a` · `659` · `739` | `368b` · `1159` · `1293a` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10993) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:10995) |
| 1034 | B21 | `957c ch A to A-8` · `1107a ch A to A-8` | `1052b ch A to A-8` · `1116 ch A to A-8` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11005) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11009) |
| 1035 | B21 | `139` · `1021b` · `1234 tr A & A-2` | `794` · `786 ch A to A-2` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11013) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11015) |
| 1036 | B20 | `702 ch A to A-8` · `1187` | `1161` · `1173` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11022) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11025) |
| 1037 | B20 | `1146` · `1164 ch A to A-9, A-4 to A-8 & A-8 to A` · `1224` | `998 ch A-4 to A-8` · `1232 ch A-3 to A-8` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11029) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11031) |
| 1038 | B20 | `1170` · `1177` | `1146 ch A to A-8` · `1448 ch A to A-8, A-5 to A & A-8 to A-4` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11035) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11038) |
| 1039 | B20 | `1314` · `1316` | `1035 ch A-2 to A-4` · `1311 ch A-3 to A-4` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11042) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11045) |
| 1040 | B20 | `130` · `174` · `599 tr A & A-2` | `500a` · `681b` · `711b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11049) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11052) |
| 1041 | B20 | `118 ch A to A-8 & GF-A to A` · `825` · `389 -***` · `899` · `1433a` | `389 ***-*****` · `1432` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11056) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11058) |
| 1042a | B20 | `619` · `1195` | `879` · `1448 tr A & A-5` | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11062) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11066) |
| 1042b | B20 | `153` · `63 tr A & B` | `321a` · `636 ch A-5 to A-9` | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11068) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11072) |
| 1043 | B20 | `601` · `606` · `652a` | `1255b` · `1255b; 1040` · `1255b; 1040 ch A to A-8` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11076) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11080) |
| 1044a | B20 | `513` · `923` · `1167` · `1177` · `1186` | `550` · `608` · `917` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11086) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11091) |
| 1044b | B20 | `370 ch A to A-2` · `378 ch A to A-2` | `390` · `390 -**; 594c ch A to A-2` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11093) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11097) |
| 1045 | B20 | `1444; 1364a` · `1444; 1384` | `828` · `1453` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11101) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11105) |
| 1046 | B20 | `677 ch B to A` · `664 ch A to A-4` · `1389b` | `1364a ch B to A` · `1369` · `1394` · `1400` · `1425` · `1435` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11109) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11113) |
| 1047 | B20 | `666 ch A to A-8` · `848a` | `27` · `801` · `1220b ch A to A-5` · `1128` · `1253 ch A-3 to A-5` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11117) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11121) |
| 1048 | B20 | `1304` · `1296` · `1298` | `1279b` · `1291b` · `1325` · `1309a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11125) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11129) |
| 1049 | B20 | `675` · `747 -*` · `815 -*` | `747 *-**` · `815a *-**` · `836` · `837` · `848a` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11133) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11137) |
| 1050 | B20 | `3a` · `524a` | `69` · `566b` · `623 ch A to B` | C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11141) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11144) |
| 1051 | B15 | `245` · `364a -*` · `697b` · `1089` | `364 *-**` · `368b` | C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11151) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11155) |
| 1052a | B15 | `1369 ch A-4 to A-8` · `1371` · `1437` | `845 ch A-2 to A-8` · `1451b` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11159) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11163) |
| 1052b | B15 | `692` · `719b` · `1367b` | `1034` · `1116 ch A to A-8` [†](../Plotto/corrections.html#ref-1052b-after) | C1、C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11165) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11169) |
| 1053 | B15 | `622` · `755` · `1378 ch A to SN & FA to A` | `928b` · `1291a ch A to SN; 1461c ch A to SN & B to A; 928b` | C2、C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11175) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11178) |
| 1054 | B15 | `245` · `870a` · `1089` · `1458` | `448` · `1451c` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11182) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11185) |
| 1055 | B15 | `245; 1051` · `245; 1054` · `801; 828` | `366` · `367b` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11189) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11191) |
| 1056 | B15 | `622; 674; 953` · `750; 953 *-**` · `755` · `1378` | — | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11195) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11200) |
| 1057a | B21 | `152a` · `937 -*` | `249` · `914` · `1229` | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11210) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11214) |
| 1057b | B21 | `490b` · `1224` | `1218 ch A to CH & A-2 to A` · `1289c` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11216) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11219) |
| 1058 | B21 | `982a` · `985 ch A-4 to A-2` | `980` · `812b ch F-B to A & A to A-8` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11223) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11226) |
| 1059 | B21 | `912a` · `177 ch F-B to A-4` | `43 ch F-B to A-4` · `762 ch A-8 to A-4` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11230) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11234) |
| 1060 | B21 | `768` · `1134 -*` · `1418 -*` | `769` · `1134 *-**` · `1187` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11238) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11242) |
| 1061 | B21 | `115` · `203` · `435` | `584b` · `615` · `839 tr A & A-2` · `842a` · `888` · `919a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11246) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11250) |
| 1062 | B21 | `115` · `311` · `1063` | `839 tr A & A-2` · `1444; 1093` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11254) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11256) |
| 1063 | B21 | `311` · `1131` | `595` · `604` · `620` · `839 tr A & A-2` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11260) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11263) |
| 1064 | B21 | `787; 1461b` · `1291b; 1291a ch A to A-5` | `952` · `1075a` · `1101` · `1334a` | C1、C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11267) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11271) |
| 1065 | B21 | `114` · `235` · `595` | `814` · `839 tr A & A-2` · `1354b` · `1374` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11275) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11280) |
| 1066 | B21 | `610` · `707` | `866` · `1309 ch B to A & A-3 to A-6; 1142b` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11284) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11288) |
| 1067 | B21 | `384` · `872` · `908` | `921` · `956` · `976` | C14 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11294) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11300) |
| 1068 | B21 | `384` · `908` | `581` · `1069 ch D-A to CH` · `1240` | C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11304) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11307) |
| 1069 | B21 | `378` · `466a ch CH to D-B` | `401` · `410` | C14 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11311) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11315) |
| 1070 | B29 | `371 ch B to B-8` · `1163c` | `535 ch A to A-8 & A-3 to A` · `877 tr A & A-2` · `635` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11322) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11326) |
| 1071 | B43 | `1072` · `1073` · `1094` · `1095` | `863a` · `1163a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11333) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11336) |
| 1072 | B43 | `926` · `963` | `949b` · `1167` · `1170` · `1184` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11340) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11343) |
| 1073 | B43 | `512` · `991` | `555b` · `690` · `917` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11347) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11351) |
| 1074 | B43 | `114` · `258` · `675` | `598` · `749` · `835` · `1103` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11355) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11358) |
| 1075a | B43 | `850b` · `902` | `838 ch A to B & A-2 to A` · `850a, b` · `1075b` · `364d` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11362) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11364) |
| 1075b | B43 | `857` · `862` | `819` · `844a` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11366) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11369) |
| 1076 | B43 | `837 tr A & B` · `818b` | `1209a` · `1329` | C14 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11375) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11379) |
| 1077 | B43 | `1385` · `1403; 1400` · `1440 ch A to A-2` · `1283` | `1166b` · `1384` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11383) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11387) |
| 1078 | B43 | `776` · `857` · `1111a` · `1332` | `888` · `1350` · `1351` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11391) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11394) |
| 1079 | B43 | `127a` · `656` | `367a` · `524a` · `902` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11398) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11401) |
| 1080 | B43 | `1092` · `1101` | `979 ch A to A-4` · `1301 ch A to A-4; 1340` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11405) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11408) |
| 1081 | B43 | `1129c` | `1219` · `1223a, b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11412) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11416) |
| 1082a | B43 | `115` · `584b` · `858` | `918b` · `1082b` · `1104` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11420) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11423) |
| 1082b | B43 | `289` · `1061` | `1082a` · `181c` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11425) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11429) |
| 1083 | B43 | `114` · `1075a` | `225` · `844a` · `839 ch A to B & A-2 to A` · `850a` · `963` · `1278a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11433) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11437) |
| 1084 | B43 | `113` · `126` | `92` · `1309b ch B to A & A-3 to A-6; 699a` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11441) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11445) |
| 1085 | B43 | `606 ch A to A-2` · `639 -* ch A to A-2` · `672` | `832` · `1277b` · `1281 tr A & A-2` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11449) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11452) |
| 1086 | B43 | `905` · `914` · `927` | `628` · `1027` · `1028` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11456) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11459) |
| 1087 | B43 | `763` · `894 tr A & A-5` · `898` | `923` · `1097a` · `1239` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11465) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11468) |
| 1088 | B43 | `959` · `965` | `85a` · `595` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11472) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11476) |
| 1089 | B43 | `914` · `818c` | `818d` · `697b ch A to CH` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11480) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11484) |
| 1090 | B43 | `115` · `950` | `598` · `835` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11488) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11490) |
| 1091 | B43 | `950 -*` · `965` | `1111b` · `1444` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11494) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11497) |
| 1092 | B43 | `1060` · `1071` · `1074` | `598` · `1073` · `1075a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11501) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11504) |
| 1093 | B43 | `1444` · `115` · `887b` · `1062` | `1076` · `1174 ch A to A-5; 1282 ch A to A-5 & A-6 to A` · `1283` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11508) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11515) |
| 1094 | B43 | `900` · `1071` | `618` · `863a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11519) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11522) |
| 1095 | B43 | `71a -*` · `101a` · `1002` · `1094` | `71a *-**` · `83 ch B to A; 207` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11526) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11529) |
| 1096 | B43 | `1074` · `1090` · `1092` | `598` · `711a` · `835` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11533) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11535) |
| 1097a | B43 | `990` · `991` · `1018` | `1374` · `1375` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11539) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11544) |
| 1097b | B43 | `1021b` · `1376` | `807` · `834` · `836` | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11546) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11550) |
| 1098 | B43 | `115` · `1396` · `1444` | `1426b; 181c` · `1376; 1097b` · `1435` · `1413a, b` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11556) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11560) |
| 1099 | B43 | `32` · `102` · `145` · `325` [†](../Plotto/corrections.html#ref-1099-before) · `335` | `818a` · `358` · `870a` · `1154a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11564) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11572) |
| 1100 | B43 | `82a` · `87` · `1207` | `61` · `1454` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11576) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11580) |

### 1101–1200

| P | B | PRE 前置 | POST 后续 | C 索引 | 转录位置 |
| --- | --- | --- | --- | --- | --- |
| 1101 | B44 | `111` · `1024` | `628` · `1080` · `1084` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11587) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11590) |
| 1102 | B44 | `751-1 -*` · `1024 ch A to A-2` | `751 *-**` · `1023 ch A to A-2` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11594) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11598) |
| 1103 | B44 | `1074` · `1090` · `1092` | `669 ch B to A` · `1238` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11602) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11605) |
| 1104 | B44 | `584b` · `615` · `839 tr A & A-2` · `857` · `858` · `1082a` | `1407` · `1408` · `1409` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11609) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11615) |
| 1105 | B44 | `910 ch D-A to B` · `916` | `86` · `182a` · `252a` · `310` · `931` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11619) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11622) |
| 1106 | B44 | `740` · `766` · `948` | `58a` · `642` · `931` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11626) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11629) |
| 1107a | B37 | `117` · `1432 ch A to U & NW to A; 1201 ch A to A-8 & CN to A` | `1034 ch A to A-8` · `1414b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11637) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11641) |
| 1107b | B37 | `606` · `1129a ch A-4 to A-9` | `805 tr A & A-4` · `809 ch A to A-4 & A-5 to A` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11643) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11647) |
| 1108 | B37 | `675` · `1149 -* ch A to SN` | `622; 674` · `821` · `1149 *-** ch A to SN` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11651) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11654) |
| 1109 | B37 | `1314` · `1315` | `857` · `831 -* ch A to A-3 & A-2 to A` · `832 ch A to A-3 & A-2 to A` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11658) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11662) |
| 1110 | B37 | `68` · `1178` · `1306` | `857` · `1291a, b` · `1259` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11666) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11669) |
| 1111a | B37 | `675` · `749` · `1074` · `1090` | `1391; 1455b` · `1391; 1461b` · `1103` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11673) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11675) |
| 1111b | B37 | `1091` · `125a; 1444` | `1426a, b` · `1435` · `1418b; 1433b; 1330` · `1397` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11677) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11681) |
| 1112 | B37 | `756` · `1060` · `1091` | `605` · `627` · `1004` · `1031` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11685) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11687) |
| 1113 | B37 | `934` · `959` · `966` · `1389b` | `1333a` · `1363` · `1375` · `1422b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11691) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11693) |
| 1114 | B37 | `949a` · `1060` | `718a ch A to A-9; 596 ch A-5 to A-9` · `1194 ch A to A-9` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11697) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11701) |
| 1115 | B37 | `1021b` | `221a; 139` · `601` · `607` · `662` · `1269 tr A & A-2` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11705) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11707) |
| 1116 | B37 | `97` · `100; 1209a` · `1107a` | `793a; 623` · `1034 ch A to A-8` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11711) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11716) |
| 1117 | B37 | `1389a, b` | `562` · `1111b` · `1438a` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11722) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11725) |
| 1118 | B37 | `974` · `1137b` | `848b` · `1151` · `1172` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11729) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11732) |
| 1119 | B37 | `335` · `676` | `364b` · `743a` · `749 ch A to B` · `1153` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11736) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11739) |
| 1120 | B37 | `565` · `1133` | `1353` · `1433b; 1353` · `918b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11743) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11745) |
| 1121 | B37 | `766` · `1099` · `1119` | `679` · `1067` · `1100` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11749) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11752) |
| 1122 | B20 | `926` · `941` · `964a` | `938` · `943a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11759) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11764) |
| 1123 | B20 | `111` · `31 ch B to SR-A & A to A-8` | `213 ch A to A-8, B to SR-B & A-7 to A` · `892 ch B to SR-A & B-3 to A` · `1001a` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11768) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11772) |
| 1124 | B20 | `1177` · `1178` · `1291a, b` | `1289d` · `1282` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11776) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11780) |
| 1125a | B20 | `56` · `61` · `176a` · `736` · `744` · `808a` · `850a` | `261` · `843 tr B & B-2` · `893 ch CH to A` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11784) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11787) |
| 1125b | B20 | `73` · `422b -****` | `576b` · `422b ****-*****` · `1020` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11789) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11792) |
| 1126 | B20 | `98` · `289` · `850b` | `761a` · `779` · `1326; 779` · `364d` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11796) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11799) |
| 1127 | B20 | `1299` · `1432 ch A to A-8 & NW to CN` | `50` · `1162 tr A & A-2 & ch A-5 to CN` · `1195` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11805) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11808) |
| 1128a | B20 | `607` · `446b` | `856; 878c` · `1142a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11812) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11816) |
| 1128b | B20 | `898` · `1043` | `918b` · `1047` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11818) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11821) |
| 1129a | B20 | `1217a` · `1152 ch B to B-4` | `1144` · `1191` · `1197 ch A-8 to A-4` · `1166a, b ch A-9 to A-4` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11825) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11827) |
| 1129b | B20 | `1298 ch A to A-5` · `1304 ch A to A-5 & A-2 to A` | `1081` · `1219` · `1129c` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11829) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11833) |
| 1129c | B20 | `1165` · `1304 ch A-2 to A-5` | `1081` · `1219` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11835) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11838) |
| 1130 | B20 | `926` · `1073` | `660a ch A-4 to AX` · `1447` · `660b ch A-5 to AX` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11842) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11845) |
| 1131 | B20 | `158` · `1062` · `1063` | `114` · `225` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11849) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11851) |
| 1132 | B20 | `887b` · `1061` | `1075a, b` · `1332` · `1334a, b` · `1350` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11855) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11858) |
| 1133 | B20 | `565` · `1120` | `1353` · `1443b` · `1445 ch B to A` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11862) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11864) |
| 1134 | B20 | `1418b -*` · `718b; 1061; 839 tr A & A-2` | `111` · `768` · `769` · `1418b *-**` | C14 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11868) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11873) |
| 1135a | B20 | `737a` · `1010` | `885a` · `1309a ch A to A-5` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11877) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11882) |
| 1135b | B20 | `645` · `1335 ch A to B` | `885a, b` · `1448 ch A to B & A-8 to AX` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11884) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11887) |
| 1136 | B20 | `41a, b, c` · `335` · `460` | `499a, b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11893) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11896) |
| 1137a | B20 | `890 ch A-4 to A` · `1389b` | `179a, c` · `1433c` · `1451c` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11900) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11905) |
| 1137b | B20 | `677` · `872` | `916` · `962` · `1118` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11907) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11911) |
| 1138 | B45 | `1129a ch A-4 to B` · `1333b ch A to A-8 & B to F-B` | `20a` · `739` · `1217c` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11918) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11922) |
| 1139 | B45 | `1023` · `1026` | `1162 ch A-5 to F-A` · `1226 ch A to A-8 & A-5 to A` · `1217b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11926) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11930) |
| 1140 | B45 | `898 -*` · `899 -*` | `1220b ch B to A-8` · `1260a` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11934) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11939) |
| 1141 | B50 | `1095` · `1133` · `1427b -*` | `1427b *-**` · `1343` · `1360` · `1365` · `1366` · `1375` · `1377a` · `830` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11949) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11952) |
| 1142a | B50 | `557a` · `601; 638` · `1128a; 1455a` · `1128a` | `918a` · `1313b` | C3 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11956) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11960) |
| 1142b | B50 | `651` · `699b` | `699a` · `923` · `930` · `1066` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11962) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11965) |
| 1143a | B50 | `778 ch A to A-5; 1217a ch A to A-5 & A-8 to A` · `1144 ch A to A-5` | `729` · `1166a ch A to A-5` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11969) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11973) |
| 1143b | B50 | `903 -*` · `1370b ch A to GF-B` · `1370c ch A to F-B` | `903 *-**` · `1444` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11975) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11978) |
| 1144 | B50 | `778; 729 ch A to A-8` · `1143a ch A to A-8` | `1166a` · `1217a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11982) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11985) |
| 1145 | B50 | `1181` | `1165 ch A to A-8 & A-5 to A` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11989) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11992) |
| 1146 | B50 | `59` · `1152` | `763` · `661 ch AX to A` · `1144` · `1166a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11996) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:11999) |
| 1147 | B50 | `758 -* ch A to A-8` · `899 -* ch A to A-8; 1129a ch A to A-8` | `1433a ch A to A-8; 1443b ch A to A-8` · `1439b` | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12003) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12008) |
| 1148a | B50 | `486a` · `1184 -*` · `1185` | `1170` · `1216 tr A & A-2` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12012) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12018) |
| 1148b | B50 | `979` · `770a` · `1377b` | `1451a, b` · `1408` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12020) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12024) |
| 1149 | B50 | `466a ch CH to A, B to M-A & A to F-A` · `1108 ch A to F-A & SN to A` | `499a ch CH to A, A to F-A & B to M-A` · `622 ch A to F-A & SN to A` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12030) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12034) |
| 1150 | B50 | `1061` · `1132` | `615` · `1433b; 1330` · `1336` · `1433b; 1363` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12038) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12041) |
| 1151 | B50 | `644` · `669` · `737b` · `1240` | `870a` · `870b` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12045) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12050) |
| 1152 | B50 | `778` · `1129a ch A-4 to B` | `767 ch B to B-2` · `1144` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12054) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12059) |
| 1153 | B50 | `335` · `413` · `739` · `850a tr A & B` · `1099` · `1119` · `1121` | `364b` · `1203` | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12063) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12066) |
| 1154a | B50 | `179a, b, c` · `470` | `792b` · `1025` · `1446b` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12070) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12073) |
| 1154b | B50 | `138; 94a -*` · `1229 ch B to B-3` · `1265a ch A to B-3 & A-3 to A` | `844b` · `944` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12075) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12078) |
| 1155 | B50 | `163` · `606` | `93a` · `801` · `850a, b` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12082) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12085) |
| 1156 | B50 | `645` · `646` · `647` | `665` · `669` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12089) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12092) |
| 1157 | B50 | `1159` · `1220b` | `806 ch B-4 to B` · `1192` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12096) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12100) |
| 1158 | B50 | `766` · `870a` · `947` · `1242a` | `801` · `1309b ch A-3 to AUX` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12104) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12106) |
| 1159 | B50 | `1033` · `1220b` | `801 ch A to A-4` · `1192` · `1192; 224` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12110) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12113) |
| 1160 | B29 | `841` · `1021b` · `1291b` | `1461a` · `1462` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12121) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12126) |
| 1161 | B29 | `724 ch A to A-4; 816a` · `707 tr A & A-4` · `787 ch A to A-4; 816a` | `711a, b, c` · `1168 ch A-2 to A-4` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12130) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12134) |
| 1162 | B29 | `793a tr A & A-2` · `981 tr A & A-2` | `1148a ch AX to A-5` · `1164 ch A-8 to A-2 & A-4 to A-5` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12138) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12141) |
| 1163a | B29 | `615` · `618` | `1424b; 249` · `639 -* ch A-5 to A-4` · `1163b, c` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12145) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12148) |
| 1163b | B29 | `101a` · `1095` | `72 ch A to A-4 & A-2 to A` · `182a ch A-3 to A-4` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12150) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12153) |
| 1163c | B29 | `1163a` | `1180 tr A & A-4` · `1192 ch A to A-4 & A-4 to A-8` · `1197 ch A to A-4 & A-8 to A` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12155) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12158) |
| 1164 | B29 | `710 ch A to A-4` · `711a ch A to A-4` | `603a ch A-2 to A-8` · `610 ch A to A-8` · `717 ch “officer A-6” to “celebrity A-8”` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12162) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12165) |
| 1165 | B47 | `1145 ch A to A-5 & A-8 to A` · `1161 ch A to A-8 & A-4 to A-5` | `224 ch A to A-5` · `1146 ch A to A-5` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12172) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12177) |
| 1166a | B47 | `1129a` · `1144` | `614` · `1166b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12181) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12185) |
| 1166b | B47 | `1166a -*` | `1166 *-**` · `1343` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12187) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12191) |
| 1167 | B48 | `598` · `939` | `249` · `635` · `1044a` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12199) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12203) |
| 1168 | B48 | `599` · `1161 ch A-4 to A-2` | `603a` · `822 ch B to A-2` · `1044a` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12207) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12211) |
| 1169 | B48 | `1073` · `1096` · `818a -*` | `818a *-***` · `625` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12215) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12219) |
| 1170 | B48 | `485` · `513` · `949b` · `1072` · `1073` · `1148a` | `773` · `786` · `876a` · `1148a *-**` · `1209b` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12223) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12227) |
| 1171 | B48 | `623 ch A to F-B` · `773 ch A to F-B & B to B-5` · `822` | `635` · `1291 ch A to A-5` | C1、C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12231) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12236) |
| 1172 | B48 | `890` · `1025` · `1118` | `69` · `792b` · `822` · `828` · `1154a` | C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12240) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12244) |
| 1173 | B49 | `2b, c, d, e, g, h` · `1187; 2f` | `773; 772 ch A to B & A-4 to A` · `806 ch B-4 to B` · `1462` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12251) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12255) |
| 1174 | B49 | `1165 ch A to A-8, A-5 to A & add A-2` · `1311 add A-2` | `603c, d` · `1015 ch A to A-8 & A-5 to A` · `1282` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12259) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12263) |
| 1175a | B49 | `59` · `1146` | `69` · `90a` · `333` · `338` · `763` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12267) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12270) |
| 1175b | B49 | `1021b` · `1168` | `1015 ch A to A-8 & A-5 to A` · `1282 ch A to A-5` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12272) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12275) |
| 1176 | B49 | `610` · `654` | `963` · `1142b` · `1209a` | C1、C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12281) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12285) |
| 1177 | B49 | `263 ch A to A-8 & A-3 to A` · `438` · `658` | `1038` · `1044a` · `1124` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12289) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12292) |
| 1178 | B49 | `568c ch A-3 to A-8` · `1291b ch A-2 to A-8` · `1309b ch B to A & A-3 to A-8` | `1291a` · `1302` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12296) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12300) |
| 1179 | B49 | `866` · `1189` · `1316 ch A-3 to A-5` | `923` · `1209c ch A-2 to A-5` · `1309b ch B to A & A-3 to A-5` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12304) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12309) |
| 1180 | B49 | `1146` · `1181` | `338` · `717 ch A-6 to A-4` · `1163c` · `1173 ch A to A-4` · `1271` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12313) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12317) |
| 1181 | B49 | `126` · `1146` | `1145` · `1180` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12321) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12324) |
| 1182 | B49 | `608` · `611a` · `623` | `830 ch A-2 to F-A` · `1199` | C1、C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12328) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12332) |
| 1183 | B49 | `695a` · `695b; 1160` | `31; 1461a` · `1461a; 1461c` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12336) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12341) |
| 1184 | B49 | `420` · `1072` · `1073` | `917` · `1181` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12345) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12348) |
| 1185 | B49 | `249` · `1177` · `1178` | `98` · `438` · `1148a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12352) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12355) |
| 1186 | B49 | `249` · `1184` | `152a` · `818a` | C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12359) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12363) |
| 1187 | B49 | `513` · `768` | `2a` · `617` · `1173` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12367) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12370) |
| 1188 | B49 | `680a` · `1023` · `1024` | `1196` · `1212b` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12376) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12381) |
| 1189 | B49 | `637` · `664` · `866` | `717` · `923` · `1173` · `1179` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12385) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12389) |
| 1190 | B49 | `1169` · `1170` | `1053` · `1147` · `1161` · `1196` · `1199` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12393) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12396) |
| 1191 | B49 | `1129a` · `1132` | `1255a ch A to A-4 & A-3 to A` · `1276 ch A to A-4 & A-5 to A` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12400) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12404) |
| 1192 | B49 | `1159` · `1220b` | `338` · `822` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12408) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12411) |
| 1193 | B49 | `1076 ch A to A-3` · `70; 1459 ch B to A` · `70; 1459 ch B to A & A-3 to F-B` | `1451b ch A-8 to A-3` · `1439a ch A-2 to A-3` | C4、C11 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12415) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12419) |
| 1194 | B49 | `1004` · `1031` | `338` · `636` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12423) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12427) |
| 1195 | B49 | `887b` · `1127` · `1290b -*` | `339` · `1001a` · `1290b *-**` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12431) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12434) |
| 1196 | B49 | `636` · `1004 ch A-8 to B` · `1188` · `1190` | `1197 ch A-8 to SN` · `1201 ch CN to SN` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12438) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12442) |
| 1197 | B49 | `1163c ch A to A-8 & A-4 to A` · `1129a` | `1146` · `1163a ch A to A-8 & A-4 to A` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12446) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12449) |
| 1198 | B49 | `598` · `1167` | `608` · `717` · `786` | C11 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12453) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12457) |
| 1199 | B49 | `205` · `864` · `915` · `967` | `211` · `1182` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12463) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12467) |
| 1200 | B49 | `59` · `1194` · `1196 ch SN to A-8` | `236 tr A & A-3` · `333` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12471) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12475) |

### 1201–1300

| P | B | PRE 前置 | POST 后续 | C 索引 | 转录位置 |
| --- | --- | --- | --- | --- | --- |
| 1201 | B49 | `1414a ch A to CN` · `1414b ch A to CN` | `95` · `794 ch A-2 to CN` | C4、C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12479) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12482) |
| 1202a | B49 | `1168 -*` · `1169` | `625` · `1168 *-**` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12486) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12489) |
| 1202b | B49 | `926` · `928a` | `681a` · `922b` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12491) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12496) |
| 1203 | B49 | `335` · `1153` | `364b` · `1208 ch B-2 to B-4` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12500) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12504) |
| 1204 | B49 | `450` · `921` · `1172` · `1220b` | `435a` · `1244b` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12508) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12512) |
| 1205 | B49 | `1160 ch A-2 to BR-B & F-A and M-A to B` · `1168 ch A-2 to BR-B` | `21` · `31` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12516) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12520) |
| 1206 | B49 | `784 -*` · `946` | `784 *-**` · `870a, b` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12524) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12530) |
| 1207 | B49 | `745` · `1032` · `1100 -*` | `61` · `1454` · `1100 *-**` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12534) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12537) |
| 1208 | B49 | `1172 ch B-5 to B-2` · `1203 ch B-4 to B-2` | — | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12541) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12545) |
| 1209a | B50 | `100` · `673 -*` | `52b` · `673 *-**` · `684 ch F-B to A` · `915` · `964b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12555) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12558) |
| 1209b | B50 | `420` · `485` · `949b` · `1170` · `1184` | `681b` · `711b` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12560) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12565) |
| 1209c | B50 | `820` · `1212a` | `1179 ch A-5 to A-2` · `1174` · `1216` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12567) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12570) |
| 1210 | B50 | `898` · `925 -*` · `858 -*` | `751` · `865` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12574) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12578) |
| 1211 | B50 | `440 -*` · `988` · `1087` | `440 *-**` · `422a` · `1239` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12582) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12584) |
| 1212a | B50 | `723 ch A to A-2 & A-5 to A` · `981 tr A & A-2` | `1218 tr A & A-2` · `1209c` · `1264` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12588) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12590) |
| 1212b | B50 | `622 ch A to A-8 & SN to A` · `1188` · `1414b ch A to SN` | `1200 ch A-8 to SN` · `1291a ch A to SN` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12592) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12594) |
| 1212c | B50 | `1107b` · `1181` · `1146 ch A to A-9` | `1008` · `352a -*` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12596) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12602) |
| 1213 | B50 | `905` · `927` | `1423 ch AX to A-7` · `1424a ch AX to A-7` · `1216 tr A & A-2 & ch AX to A-7` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12606) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12610) |
| 1214 | B50 | `1129a ch A to A-5 & A-4 to A-2; 1268 ch A to A-5` | `834` · `1227a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12614) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12617) |
| 1215 | B50 | `1231` · `1212a` | `273 ch A to A-8; 230 -*` · `1278a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12621) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12625) |
| 1216 | B50 | `86` · `1148a ch A to A-2` | `1146 ch A-8 to AX` · `1184` · `1187` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12631) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12635) |
| 1217a | B50 | `778` · `1129a ch A-4 to A-8` · `1144` | `1143a ch A to A-8` · `1166a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12639) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12643) |
| 1217b | B50 | `1026` · `1139` | `1195` · `1290b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12645) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12649) |
| 1217c | B50 | `1138` · `1129a ch A-4 to B` | `20a` · `808a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12651) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12654) |
| 1218 | B50 | `600` · `639 -*` | `653` · `1281` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12658) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12662) |
| 1219 | B50 | `1081` · `1129c` | `1287 ch A to A-5` · `793a ch A to A-5 & A-2 to A` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12666) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12669) |
| 1220a | B50 | `947` · `1138` · `1140 ch A-8 to B` | `738` · `951` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12673) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12676) |
| 1220b | B50 | `1157` · `1220a` | `1159` · `1192` · `1204` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12678) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12682) |
| 1221 | B50 | `600` · `652a` | `664` · `834` · `835` | C3 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12686) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12690) |
| 1222a | B50 | `266` · `657` · `1175b ch A to A-3` | `1461a ch A to A-3` · `1456 ch A-5 to A-3` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12694) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12698) |
| 1222b | B50 | `635 -*` · `833` · `1222a` | `635 *-** ch A-5 to A-3` · `894 ch A-5 to A-3` · `887a ch A to A-3` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12700) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12703) |
| 1223a | B50 | `1090` · `1102 ch A-2 to A-4` · `1111b` | `1161 ch A to A-8` · `1162 ch A-2 to A-4` · `1163a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12707) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12710) |
| 1223b | B50 | `77 ch A to A-4, A-3 to A-8 & F-B to A` · `1081` | `295a ch A to A-4` · `209 ch A to A-4 & A-3 to A-8` | C14 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12714) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12718) |
| 1224 | B50 | `1146` · `1162 ch A to A-2, A-2 to A & A-5 to A-8` | `1057b` · `1167 ch A-5 to A-8` · `1147 -* ch A to A-4 & X to CH` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12722) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12725) |
| 1225 | B50 | `429a` · `734` · `953` · `1378 ch F-A to A & A to SN` | `719a` · `1056` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12729) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12733) |
| 1226 | B50 | `79 ch A-3 to A-5` · `600` · `1275` | `630` · `1193 ch A-3 to A-5` | C3 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12737) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12740) |
| 1227a | B50 | `252a` · `704` · `1214` | `867` · `808a ch B to A-2` | C3 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12744) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12748) |
| 1227b | B50 | `234a` · `252a` | `234b` · `367b` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12750) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12754) |
| 1227c | B50 | `234a` · `252a` | `367b` · `81` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12756) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12759) |
| 1228 | B50 | `725 ch A-5 to A-3` · `1447` | `623` · `826` · `829` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12763) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12767) |
| 1229 | B50 | `1057a` · `1430b` | `249 ch B to B-8` · `1154b ch B to B-8` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12771) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12774) |
| 1230 | B50 | `1268 ch A to A-5` · `1311 ch A-3 to A-5` | `1252 ch A to A-5 & A-8 to X` · `1313b ch A-3 to A-5` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12778) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12781) |
| 1231 | B50 | `125a` · `311` | `606` · `1215` | C7 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12785) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12789) |
| 1232 | B50 | `725 ch A to A-3 & A-5 to A` · `998 ch A to A-3 & A-4 to A` | `719a ch A to A-3` · `875b ch A to A-3` · `1130 ch A to A-3` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12793) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12796) |
| 1233 | B50 | `79` · `804` · `980 -*` · `985` · `1265a tr A & A-3` | `980 *-**` · `1226` | C1、C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12802) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12807) |
| 1234 | B50 | `838` · `1046` · `1050` | `786` · `808a ch B to A-2` · `1035 tr A & A-2` · `1337` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12811) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12815) |
| 1235 | B50 | `1216` · `1227a -*` | `1249` · `1295` | C8、C11 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12819) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12823) |
| 1236 | B50 | `213 -* ch A to A-8, B to SR-A & A-7 to A` · `1123; 126 ch B to B-3; 24a ch A to A-8 & B to SR-A; 262a ch B to SR-A & A to A-8` | `1291a` · `1295` · `1443b` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12827) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12830) |
| 1237a | B50 | `1314` · `1316` | `1039` · `1311` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12834) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12839) |
| 1237b | B50 | `484b` · `606` · `631` | — | C6 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12841) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12850) |
| 1238 | B50 | `654` · `839 tr A & A-2` · `1074` | `868 tr A & A-2` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12854) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12859) |
| 1239 | B50 | `1087` · `1211` | `882` · `923` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12863) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12866) |
| 1240 | B50 | `449` · `583b` | `410` · `1151` | C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12870) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12874) |
| 1241a | B50 | `916` · `1033` | `677` · `802b tr A & B` · `890` · `933` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12880) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12885) |
| 1241b | B50 | `284` · `871` · `1220b ch A to F-B` | `676` · `741` | C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12887) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12890) |
| 1241c | B50 | `664 ch A to B` · `1135b` | `669` · `1151` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12892) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12895) |
| 1242a | B50 | `470` · `1033` | `84a` · `86` · `1025` · `1158` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12899) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12902) |
| 1242b | B50 | `117 ch F-A to B` · `118 ch GF-A to B & B to B-8` | `1041 ch A to B` · `1462` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12904) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12909) |
| 1243 | B50 | `125a` · `189` | `188a` · `814` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12913) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12916) |
| 1244a | B50 | `241` · `812b` | `806 ch B-4 to B` · `1241a, b, c` · `1242a` · `1243` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12920) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12922) |
| 1244b | B50 | `152b` · `946` · `1220b -*` | `666` · `679` · `826` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12924) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12927) |
| 1245 | B50 | `849` · `173` · `1343 ch A to B` | `89` · `1400` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12931) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12936) |
| 1246 | B50 | `766` · `908` · `1105` | `931` · `933` | C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12940) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12944) |
| 1247 | B13 | `98` · `658` · `1177` · `1185` | `1084` · `1101` · `1103` · `1110` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12951) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12955) |
| 1248 | B13 | `756` · `925 -*` · `1146` | `660a` · `712` · `1031` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12959) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12962) |
| 1249 | B13 | `701` · `1304` | `1160` · `1162` · `1235` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12968) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12971) |
| 1250 | B13 | `280a` · `655 -*` · `663` · `607 ch A-2 to A-3` · `1255b ch A-8 to A-3` | `1189 ch A-6 to A-3` · `1222b` · `1232` · `1237a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12975) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12978) |
| 1251 | B13 | `983` · `998 ch A to A-8 & A-4 to A` | `1239` · `1247` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12982) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12985) |
| 1252 | B13 | `1291b ch A-2 to A-8` · `1290a ch A-2 to A-8` · `1309b ch B to A & A-3 to A-8` | `1291a` · `1302` · `1344 -* ch A-2 to A-8` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12989) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12992) |
| 1253 | B13 | `1255a -**` · `1265a` | `1255 **-***` · `1261` · `1272 ch A-9 to A-3` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12996) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:12999) |
| 1254 | B13 | `1085` · `1086` · `1297` | `1295` · `1302` · `1447 tr A & A-8` · `1461a` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13003) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13008) |
| 1255a | B13 | `75a` · `1253` · `1278a ch A-8 to A-3` | `236` · `280b` | C1、C3 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13012) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13017) |
| 1255b | B13 | `1029` · `1043` · `1128b` | `711b -**` · `685` · `1250 ch A-3 to A-8` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13019) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13023) |
| 1256 | B13 | `903` · `1029` · `1257` | `814` | C1、C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13027) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13031) |
| 1257 | B13 | `721` · `938` | `1256` · `1395` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13035) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13038) |
| 1258 | B13 | `448` · `1309b` | `3b` · `10a` · `16a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13042) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13045) |
| 1259 | B13 | `974` · `1267a ch A to A-5` | `1335 ch A to A-5` · `850b` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13049) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13052) |
| 1260a | B14 | `1140` · `1000 -* ch A to A-8` | `1000 *-**` · `1443b` · `1439b tr A & A-8` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13060) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13064) |
| 1260b | B14 | `380 ch A to A-8 & A-3 to A` · `898 -*` | `48 tr A & A-8` · `269 ch A-3 to A-8` | C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13066) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13069) |
| 1261 | B14 | `280a tr A & A-3` · `1191 ch A-4 to A-3` | `1253 tr A & A-3` · `1255a tr A & A-3` | C11 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13073) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13076) |
| 1262 | B14 | `96` · `98` | `753` · `628` · `1261 tr A & A-3` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13080) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13083) |
| 1263 | B14 | `447 ch A to A-8` · `1293a` | `870b ch A-5 to A` · `1309a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13087) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13090) |
| 1264 | B14 | `1168 -* tr A & A-2` · `1277b ch A to A-2` · `1288 -*` | `1168 tr A & A-2` · `1265a ch A-3 to A-2` · `1288 *-**` · `1272 ch A to A-2 & A-9 to A` · `1275 ch A to A-2 & A-5 to A` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13094) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13097) |
| 1265a | B14 | `75a tr A & A-3` · `1264 ch A-2 to A-3` | `623 ch A to A-3` · `1154b ch A to A-3 & B-3 to A` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13101) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13104) |
| 1265b | B14 | `174; 816a` · `711a` | `603a ch A-2 to A-3` · `701 ch A to A-3 & A-2 to A` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13106) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13109) |
| 1266 | B14 | `98 ch A to A-3; 1326` · `554` | `1311 -*` · `1311` · `1325 ch B to A & A to A-3` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13113) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13116) |
| 1267a | B14 | `409 tr A & A-3` · `1314 tr A & A-3` | `1264 ch A to A-8 & A-2 to A` · `1265a ch A to A-8 & A-3 to A` · `1266 tr A & A-3` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13120) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13123) |
| 1267b | B14 | `1241a` · `1267c` | `885a` · `890` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13125) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13128) |
| 1267c | B14 | `1278b ch A to A-8` · `1438b` | `1432` · `1461b ch A to B & AX to A` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13130) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13134) |
| 1268 | B14 | `1023` · `1024` | `637` · `664` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13140) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13143) |
| 1269 | B14 | `831` · `832 tr A & A-2` | `1039 ch A to A-2 & A-3 to A` · `1313a tr A & A-2` · `1313b ch A to A-2 & A-3 to A` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13147) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13150) |
| 1270 | B14 | `825` · `1024 ch A to NW` | `117 ch A to NW & F-A to A` · `1432` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13154) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13158) |
| 1271 | B14 | `1180` · `1184` | `1174` · `1251 tr A & A-8` · `1253 ch A-3 to A-8` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13162) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13166) |
| 1272 | B14 | `604 ch A-8 to A-9` · `1267a` · `1264 ch A to A-9 & A-2 to A` | `866; 1322 ch A-3 to A-9` · `329 ch A-2 to A-9; 850a` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13170) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13173) |
| 1273 | B14 | `922b` · `1082b` · `1389b` | `1220a ch B to A-9` · `1278e ch A-8 to A-9` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13177) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13181) |
| 1274 | B14 | `689` · `937` · `1289b -*` | `973` · `1289b *-***` · `1319b tr A & A-3` | C2、C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13185) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13190) |
| 1275 | B52 | `572` · `708` | `658` · `1226` | C3 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13197) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13200) |
| 1276 | B52 | `612` · `1191 ch A to A-5 & A-4 to A` | `750` · `1017 ch A to A-6 & A-5 to A` | C3 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13204) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13207) |
| 1277a | B51 | `568c` · `1291b ch A-2 to A-3` · `1316` · `1341 ch A-4 to A-3` | `1247` · `1332` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13214) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13217) |
| 1277b | B51 | `952` · `1085` | `1211` · `1222a tr A & A-3` · `1239` | C4、C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13221) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13224) |
| 1278a | B51 | `125a` · `126` | `110-2` · `1278c` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13228) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13231) |
| 1278b | B51 | `153 -*` · `1461d` | `218b` · `153 *-**` · `826 ch A to A-3 & B to B-3` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13233) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13236) |
| 1278c | B51 | `125a` · `1278a` | `225` · `367b` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13238) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13242) |
| 1278d | B51 | `1143a ch A to A-4; 1144` · `1188 -*` | `698 ch A to A-4; 1378 ch A to A-4; 1212b ch A-8 to A-4` · `1166a` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13244) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13250) |
| 1278e | B51 | `1212a ch A to A-8 & A-2 to A` · `1273 ch A-9 to A-8` | `1222a ch A-3 to A-8` · `1232 ch A-3 to A-8` | C1、C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13252) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13257) |
| 1279a | B51 | `124 -*` · `135` | `11b` · `103` · `124 *-**` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13261) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13265) |
| 1279b | B51 | `1048` · `1304` | `701` · `1309b ch A-3 to A` · `1309a` | C3、C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13267) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13273) |
| 1280 | B53 | `1254 ch A to A-3` · `1303 ch A-9 to A-3` · `1305 ch A-5 to A-3` | `1265a tr A & A-3` · `1323b` | C3、C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13280) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13284) |
| 1281 | B53 | `1218` · `1085` | `885a ch A to A-2` · `3a -* ch A to A-2` | C1、C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13288) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13292) |
| 1282 | B53 | `1093 ch A to A-6` · `1174` | `651` · `712` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13296) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13300) |
| 1283 | B53 | `1181` · `1268` · `1440 ch A to A-2; 1077` | `1146` · `1166a, b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13306) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13310) |
| 1284 | B53 | `983 ch A to A-5 & A-8 to A` · `997 ch A-2 to A-5` · `1011` | `1209c ch A to A-5` · `1319a ch A-3 to A-5 & tr A & A-5` | C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13314) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13321) |
| 1285a | B20 | `1123` · `1127` · `1289c -*` | `1289c *-**` · `1197` · `1201` · `1285b` · `1290a, b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13328) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13330) |
| 1285b | B20 | `988` · `1002` | `422a` · `1295` · `647 ch A-5 to A` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13332) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13336) |
| 1285c | B20 | `680a` · `1248` | `711c` · `1278d` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13338) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13342) |
| 1286 | B20 | `600` · `1451d` | `802b ch B to F-A` · `1018` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13346) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13349) |
| 1287 | B20 | `1019` · `1219 ch A to A-8` | `1006a` · `1223b ch A to A-9 & A-4 to A` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13353) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13357) |
| 1288 | B20 | `245 ch A-3 to A-2` · `380 ch A-3 to A-2` · `1267a ch A to A-2` | `603a tr A & A-2` · `624 ch A to A-2` | C6 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13361) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13367) |
| 1289a | B20 | `830 ch A to A-2` · `1199 -* ch A to SN` | `1199 *-** ch A to SN` · `1432 ch NW to SN` · `1432` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13371) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13374) |
| 1289b | B20 | `687` · `689` · `1274 -*` | `1274 *-**` · `197` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13376) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13380) |
| 1289c | B20 | `490b ch A-2 to U` · `1057b` · `1285a` | `781 ch A to U` · `867 ch A-2 to U` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13384) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13388) |
| 1289d | B20 | `1124` · `1337 ch A to A-6 & A-2 to A` · `1341` | `1011 ch A to A-6 & A-5 to A` · `1284 ch A to A-6 & A-5 to A` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13390) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13395) |
| 1290a | B21 | `1001a` · `1285a` | `51a, b` · `1252 ch A-8 to A-2` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13405) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13408) |
| 1290b | B21 | `1195` · `1217b` | `705` · `1006a ch A to A-8 & A-5 to A` | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13410) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13414) |
| 1291a | B21 | `1236` · `1277a, b` · `1278c` · `1290a` | `802b ch A to A-6` · `803a ch A to A-6` · `787 ch A to A-8` | C8、C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13418) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13422) |
| 1291b | B21 | `1276 ch A-5 to A-2` · `1269` | `1168` · `1183` · `1277a ch A-3 to A-2` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13424) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13427) |
| 1291c | B21 | `1000` · `1432 ch A to F-A & NW to A` | `1353` · `1358` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13429) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13433) |
| 1292 | B21 | `3a` · `397` · `448` | `359` · `665` · `669` | C1、C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13437) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13440) |
| 1293a | B21 | `179a, c` · `532a` | `69` · `410` | C4、C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13444) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13448) |
| 1293b | B21 | `668` · `993` · `1033` | `669` · `743b` · `801` · `921` · `946` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13450) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13453) |
| 1293c | B21 | `532a` · `659` · `1308` | `1440 ch A to B; 1384 ch B to B-4` · `1204` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13455) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13459) |
| 1294 | B21 | `446a` · `448` · `1309b` | `1308; 1309a` · `1293c; 1309a` | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13463) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13467) |
| 1295 | B20 | `1110` · `1236` · `1254` · `1285b` | `422a` · `842a` · `1160` · `1211` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13474) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13477) |
| 1296 | B20 | `1021b` · `923` | `701` · `1235` · `1291b` | C4、C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13481) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13485) |
| 1297 | B20 | `111` · `113` · `484b -*` · `723` | `484b *-**` · `1278c` · `1254` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13491) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13495) |
| 1298 | B20 | `900; 31` · `922b` · `954` | `52b` · `100` · `651` · `673` · `699a` · `722 ch A to A-6 & A-5 to A` · `883` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13499) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13501) |
| 1299 | B20 | `1123 ch SR-A to A-8` · `1127 ch CN to A-8 & A-8 to A-4` | `1236 ch SR-A to B-8` · `1290a ch A-2 to A-8 & SR-A to B-8` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13505) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13507) |
| 1300 | B20 | `1277b` · `1291b` | `699a` · `955` · `1013` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13511) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13515) |

### 1301–1400

| P | B | PRE 前置 | POST 后续 | C 索引 | 转录位置 |
| --- | --- | --- | --- | --- | --- |
| 1301 | B20 | `1277a` · `1282` · `1285` · `1289b -*` | `866` · `883` · `887a` · `923` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13519) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13521) |
| 1302 | B20 | `1291c` · `1340` · `1341` | `1344` · `1355` · `1360` · `1365` · `1366` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13525) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13528) |
| 1303 | B20 | `802b` · `803a` · `1114` | `725 ch A-5 to A-9` · `596 ch A-5 to A-9` · `854` | C3 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13532) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13535) |
| 1304 | B20 | `1079` · `1085 ch A-2 to B` | `488b` · `701` · `1048` · `1160` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13539) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13542) |
| 1305 | B20 | `968` · `970` · `1111b` | `1234` · `1451b ch A-8 to A-5` · `1460 ch A-4 to A-5` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13546) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13548) |
| 1306 | B20 | `68` · `658` | `951` · `1110` · `1291a` | C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13552) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13556) |
| 1307 | B20 | `616` · `898` | `144` · `801` · `885b` · `1010` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13560) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13565) |
| 1308 | B20 | `988` · `1002` | `642 -*` · `739` · `812a` · `850 ch A to A-8` | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13571) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13575) |
| 1309a | B20 | `407` · `890` · `947` | `60` · `887a ch A to B & A-3 to A` | C3 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13579) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13581) |
| 1309b | B20 | `400` · `483b` · `495` · `126 ch A to A-3` | `635 ch A to B` · `648` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13583) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13586) |
| 1310 | B21 | `66a, b, c` · `433a` · `1320 tr A & A-8` | `647 ch A-5 to A` · `648` · `669 ch A-5 to A` · `818a tr A & A-4` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13596) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13599) |
| 1311 | B21 | `1237a` · `1317 ch A-8 to A-3` | `1039` · `1319a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13603) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13606) |
| 1312 | B46 | `695b ch A to A-8` · `696 ch A to A-8` | `1372a, b` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13613) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13616) |
| 1313a | B46 | `139` · `446b` · `601` | `1216` · `1260a ch A-8 to A-2` · `1264` · `1265 ch A-3 to A-2` · `1269` · `1288` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13620) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13624) |
| 1313b | B46 | `79` · `557a` · `1142a` · `1275 ch A-5 to A-3` · `1277b` | `1291a ch A to A-3` · `1334a ch A to A-3` · `1332 ch A to A-3` · `1344 ch A to A-3 & A-2 to A` · `1358 ch A to A-3` | C3 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13626) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13629) |
| 1314 | B46 | `1003` | `1109` · `1309a ch B to A & A to A-3` · `912b` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13633) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13636) |
| 1315 | B46 | `123 ch F-B to A-3` · `245` · `1109 -*` | `1109 *-**` · `840 tr A & A-2` · `1222a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13640) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13642) |
| 1316 | B46 | `1323c ch A to A-3 & A-8 to A` · `1333a ch A to A-3` | `433a` · `1039` · `1237a` · `1277a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13646) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13649) |
| 1317 | B46 | `313 ch F-B to A-8` · `171; 223 ch F-B to A-8` | `780` · `1319 ch A-3 to A-8` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13653) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13656) |
| 1318 | B46 | `79` · `247 ch A to A-3` · `411b` · `567` | `433a` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13660) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13663) |
| 1319a | B46 | `567 -*` · `1269 ch A to A-3 & A-2 to A` | `987` · `1344` | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13667) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13671) |
| 1319b | B46 | `887b` · `300; 887b` | `653 ch A to A-2 & A-5 to A` · `728 ch CH to A-2` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13673) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13676) |
| 1320 | B46 | `818a -*` · `1138` · `1310 ch A to A-8` | `818a *-** ch A-4 to A-8` · `1217c ch A to A-8 & A-5 to A` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13682) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13687) |
| 1321 | B46 | `812a ch B to SR-A` · `1326 ch B to SR-A` | `737c ch B to SR-A & A to A-8` · `801 ch B to SR-A` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13691) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13695) |
| 1322 | B46 | `567` · `1228` | `1222a` · `1237a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13699) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13702) |
| 1323a | B46 | `433a` · `662 ch A-2 to A-3` · `1323b` | — | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13706) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13714) |
| 1323b | B46 | `157` · `260a` | `715c` · `829` · `1280` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13716) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13719) |
| 1323c | B46 | `1310 ch B to A-8` · `1317` | `797` · `1298` · `817` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13721) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13726) |
| 1324a | B46 | `1324b -*` · `1299 ch A to A-3` · `1261 tr A & A-3` | `1324b *-**` · `1250` · `1253` · `1267a ch A to A-3` | C3 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13730) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13733) |
| 1324b | B46 | `1324a` · `1310 ch A to A-3 & B to A` · `1313a ch A to A-3 & A-2 to A` | `1262 ch A to A-3` · `1313b ch A-3 to A-8` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13735) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13741) |
| 1325 | B46 | `98` · `605` · `1422b` | `1268` · `1445` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13745) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13748) |
| 1326 | B46 | `162b` · `225 ch A to A-8` | `188b` · `294a; 294b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13752) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13754) |
| 1327 | B46 | `1324b -*` · `1323b` | `1324b *-**` · `1329` | C1、C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13760) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13763) |
| 1328 | B46 | `98` · `246a` | `746` · `802b` · `893` | C6 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13767) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13769) |
| 1329 | B46 | `777` · `942` · `1327` | `1225` · `1275` · `1324a` | C1、C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13773) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13777) |
| 1330 | B21 | `853` · `900 -*` · `1150` | `231` · `513` · `900 *-**` · `1111b` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13787) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13791) |
| 1331 | B21 | `98` · `565` · `568b` · `1342a` | `545` · `789` · `1345` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13795) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13799) |
| 1332 | B21 | `1061` · `1078` · `1132` · `1344` | `855` · `857` · `1104` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13803) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13805) |
| 1333a | B21 | `96` · `387 -*` · `1113` · `1310` | `387 *-**` · `371` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13809) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13812) |
| 1333b | B21 | `1410` · `1384 ch B to A` | `1461b` · `1433c` · `1438b ch A to B` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13814) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13819) |
| 1334a | B21 | `475` · `576a` · `872 ch B to A` · `1064` · `1132` | `1350` · `1351` · `1356` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13823) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13826) |
| 1334b | B21 | `603b, c, d` | `827` · `830 tr A & A-2` · `839 tr A & A-2` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13828) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13831) |
| 1334c | B21 | `1277b ch A to A-2` · `1348b ch A to A-2` | `1222a` · `833` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13833) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13836) |
| 1335 | B21 | `74a` · `513` · `1248` · `1283` | `636` · `1272` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13840) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13844) |
| 1336 | B21 | `922b` · `1150` | `1084` · `1134` · `1148a` | C11 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13848) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13854) |
| 1337 | B21 | `750` · `1234` | `808a ch B to A-8` · `807` · `820` · `833` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13858) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13861) |
| 1338 | B21 | `1215 ch A-8 to A` · `1344` | `602` · `1357` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13867) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13870) |
| 1339 | B21 | `1129b ch A to A-4 & A-5 to A` · `1129c ch A to A-4 & A-5 to A` | `1193 ch A-3 to A-4` · `1209a` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13874) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13877) |
| 1340 | B21 | `623 ch A to A-4` · `1080` · `1301 ch A to A-4` | `635 ch A to A-4` · `1302` · `1203 ch A to A-4` | C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13881) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13885) |
| 1341 | B21 | `1027` · `1277a ch A-3 to A-4` | `467` · `1302` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13889) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13893) |
| 1342a | B21 | `1357 -*` · `1374 -*` · `1389` | — | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13897) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13907) |
| 1342b | B21 | `1291a` · `1301` · `1311` · `1324a` · `1449 ch A-2 to A-3` | `1366` · `1375` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13909) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13911) |
| 1343 | B21 | `1380` · `1382a -*` [†](../Plotto/corrections.html#ref-1343-before) · `1383` | — | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13915) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13923) |
| 1344 | B21 | `683` · `1291b` | `633` · `794` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13927) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13930) |
| 1345 | B21 | `53` · `567` [†](../Plotto/corrections.html#ref-1345-before) · `683` · `887b` · `681a` | `1331` · `1332` · `1351` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13934) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13937) |
| 1346 | B21 | `723 ch A-5 to A-3` · `735 -* ch A-8 to A-3` · `764` · `775 ch A-7 to A-3` | `1263 ch A to A-7 & B to A` · `1269 ch A to A-7 & A-2 to A` · `1114 ch A to A-7 & A-9 to A` | C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13941) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13946) |
| 1347 | B21 | `853` · `855` · `858` | `633` · `1357` · `1375` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13950) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13953) |
| 1348a | B21 | `899` · `925` · `715a -*` | `681b` · `715a *-***` · `918b` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13959) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13964) |
| 1348b | B21 | `1387` · `1389b` · `1418a; 1433b` | — | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13966) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13970) |
| 1349 | B21 | `98; 1326 ch A to A-7` · `1177` · `1178` · `1262` | `1266 ch A-3 to A-7` · `1267a` · `1266 ch A to A-7 & A-3 to A` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13974) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13979) |
| 1350 | B21 | `567` [†](../Plotto/corrections.html#ref-1350-before) · `857` | `634` · `1375` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13983) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13988) |
| 1351 | B21 | `1019` · `1078` · `1334a` | `1350` · `1367a` · `1374` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13992) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:13996) |
| 1352 | B21 | `1343` · `1347` · `1380` | `1375` · `1400` | C1、C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14000) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14007) |
| 1353 | B21 | `579a` · `1120` · `1134` · `1291c` | `918a, b` | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14011) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14017) |
| 1354a | B21 | `1027; 1421` · `1441a` · `1451b ch A-8 to AX` · `1418b` | `1432` · `1433b` | C1、C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14021) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14026) |
| 1354b | B21 | `1444; 1377b` · `125a` | `212b` · `225` · `307` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14028) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14031) |
| 1355 | B21 | `599; 1330` · `830 tr A & A-2; 807` · `1337; 820` | `732` · `1302` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14035) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14038) |
| 1356 | B21 | `234a` · `1344` · `1352 -*` | `633` · `710` · `1334a` · `1334b tr A & A-2` · `1352 *-***` · `1375` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14044) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14051) |
| 1357 | B21 | `541` · `1343` · `1344` · `1347` | `1348a, b` · `1351` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14055) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14058) |
| 1358 | B21 | `1433a, b` · `1418a` · `1427b` | — | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14062) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14065) |
| 1359 | B21 | `1325` · `1326 ch A to A-8` · `1422b` | — | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14069) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14073) |
| 1360 | B21 | `586` · `600` · `1342` | `1354a` · `1356` · `1357` | C1、C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14077) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14080) |
| 1361a | B21 | `171; 1433b` · `1366` | `1311` · `1317 ch A-8 to A-3` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14084) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14087) |
| 1361b | B21 | `1142b; 1342a` · `1377b; 1160` | `836` · `1166a` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14089) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14093) |
| 1362 | B21 | `1124 ch A to A-5` · `1247 ch A to A-5; 1289d ch A to A-5` | `1284` · `1222b ch A-3 to A-5` · `1289d *-** ch A to A-5 & A-6 to A` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14097) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14101) |
| 1363 | B21 | `1330` · `1343` · `1347` | `1433b; 918b` · `1375` | C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14105) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14110) |
| 1364a | B21 | `1046 ch A to B` · `1383 ch A to B` | `328` · `1154a` | C1、C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14114) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14119) |
| 1364b | B21 | `461` · `1424b` | `1055` · `1462` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14121) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14124) |
| 1365 | B50 | `732` · `827 -*` · `1361a` · `1344` | `1357` · `1374` · `1375` · `827 *-**` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14132) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14136) |
| 1366 | B50 | `852` · `1141` · `1361a` | `1374` · `1377` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14140) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14143) |
| 1367a | B50 | `1380` · `1382a` · `1383` | `1342a` · `1375` · `1381` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14147) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14150) |
| 1367b | B50 | `1083` · `1287` | `1414b` · `1419b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14152) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14156) |
| 1368 | B50 | `231` · `233` | `7a, b` · `437` | C14 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14160) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14163) |
| 1369 | B50 | `1382a` · `1397` · `1143b ch A to A-8 & B to B-4; 739 ch B to B-4; 1384 ch B to A` | `1286` · `1436 ch A-2 to A-4` · `1451a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14167) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14170) |
| 1370a | B50 | `793a` · `1093` · `1212a` · `1427b` | `833` · `1234` · `1453` · `1456; 1377a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14174) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14179) |
| 1370b | B50 | `1354b-2` · `1374` | `1394 ch A to A-8` · `1369 ch A to A-8` · `1401 ch A to A-8` | C6 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14181) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14186) |
| 1370c | B50 | `1298` · `1358` | `1143b ch A to A-8` · `1383 ch A to A-8` · `1384 ch B to A-8` | C1、C6 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14188) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14192) |
| 1371 | B50 | `1290a ch A to A-5` · `1334c` | `1222a ch A-3 to A-5` · `1413a` · `1456` [†](../Plotto/corrections.html#ref-1371-after) · `1413 ch A-3 to A-5` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14196) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14199) |
| 1372a | B50 | `695b` · `696` · `1312` · `1323b` | `711c` · `1372b` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14205) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14209) |
| 1372b | B50 | `1312` · `696` | `919c` · `1021b; 1016 tr A & A-2` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14211) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14214) |
| 1373 | B13 | `1027` · `1418a; 1433b` | `1354a` · `1357` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14221) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14223) |
| 1374 | B13 | `475` · `720` · `857` · `1064` | `853` · `1418b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14227) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14232) |
| 1375 | B13 | `53` · `475` · `732` · `853` · `855` | `1141` · `1365` · `1366` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14236) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14239) |
| 1376 | B13 | `485` · `598` · `820` · `822` · `1098 -*` · `1161` · `1209b` | `635` · `658` · `854` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14243) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14248) |
| 1377a | B13 | `1141; 1377b ch A to A-2` · `1384 ch B to A` · `1400` · `1405 ch A-4 to A-5` | `724` · `1425` · `1427b` | C3 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14252) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14257) |
| 1377b | B13 | `1380` · `1380; 114` · `1075a; 1380` | `1075b` · `1098` · `1104` · `1354b` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14259) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14263) |
| 1378 | B13 | `681b` · `1327` · `1329` | `698 ch A to F-A & CH to A` · `1212b ch A to A-4 & A-8 to F-A` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14267) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14271) |
| 1379 | B54 | `259-3` · `555b` | `691` · `693` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14278) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14282) |
| 1380 | B54 | `7a` · `1377b` | `8a` · `1134` · `1330` · `1343` · `1352` · `1354b` · `1360` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14288) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14291) |
| 1381 | B54 | `562` · `1211 ch A to A-5` · `1387` · `1389a, b` | `1400` · `1424a` · `1435` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14295) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14299) |
| 1382a | B54 | `789` · `980 -*` · `985` · `1343` · `1369` | `867 tr A & A-2` · `980 *-**` · `1367a` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14303) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14308) |
| 1382b | B54 | `1384 ch B to A` · `1401` · `1400` | `729` · `1144 ch A to A-5` · `803b` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14310) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14314) |
| 1383 | B54 | `1389b` · `1427b` | `541` · `561` · `1343` · `1367a` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14318) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14322) |
| 1384 | B54 | `739 ch B to B-8` · `1293c ch B to B-8 & A to A-8` · `1440` | `1444` · `586` · `1044b ch A to B & A-2 to B-2` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14326) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14330) |
| 1385 | B55 | `603b, c, d; 168` · `1160` · `1334b, c` | `5` · `1275` | C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14337) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14341) |
| 1386a | B55 | `1023` · `1388 ch A-4 to A-8` | `771a` · `802a` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14345) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14349) |
| 1386b | B55 | `903` · `1143b` | `1394` · `1399` · `1403` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14351) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14355) |
| 1387 | B55 | `233` · `1389` · `1400` | `1381` · `1418a` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14359) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14363) |
| 1388 | B55 | `111` · `656` · `1085` | `662 ch A-2 to A-4` · `1387` · `1386a ch A-8 to A-4` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14369) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14373) |
| 1389a | B55 | `179a, c` · `233` · `265a` · `572` · `786` | `1374` · `1381` · `1117` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14377) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14380) |
| 1389b | B55 | `586` · `1113` · `1137a` | `541` · `853` · `1046` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14382) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14385) |
| 1390 | B55 | `548a` · `681b` · `734` | `1036` · `1124` · `1128a` | C14 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14389) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14392) |
| 1391 | B55 | `749` · `1061` · `1074` · `1111a` | `1451d` · `1455b` · `1461b` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14396) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14399) |
| 1392 | B55 | `110; 3` · `1401` · `1441a` | `1400` · `1403` · `1408` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14403) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14406) |
| 1393 | B55 | `1024` · `1029` | `1388 ch A-4 to AX` · `1404a ch A-4 to AX` · `1405 ch A-4 to AX` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14410) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14413) |
| 1394 | B56 | `47a -*` · `1384; 1444` · `1386b` · `874` · `1046` | `47a *-**` · `662` · `691` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14420) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14423) |
| 1395 | B56 | `419` · `460` | `501` · `1394` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14427) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14430) |
| 1396 | B56 | `1093` · `1111b` | `1098` · `1330` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14434) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14438) |
| 1397 | B56 | `513` · `1111b` | `541` · `561` · `1369` · `1400` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14442) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14446) |
| 1398 | B56 | `1427b` · `1444` · `1459; 1444` | `1411` · `1437` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14450) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14453) |
| 1399 | B57 | `110-3` · `117` · `1286` | `1451b` · `1452` · `1461d tr A & B` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14461) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14465) |
| 1400 | B57 | `541` · `1046` · `1245` · `1352 -*` · `1382a` | `1077` · `1352 *-**` · `1392` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14469) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14471) |

### 1401–1462

| P | B | PRE 前置 | POST 后续 | C 索引 | 转录位置 |
| --- | --- | --- | --- | --- | --- |
| 1401 | B57 | `739` · `1370b ch A to A-8` | `792a` · `1384 ch B to A` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14475) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14479) |
| 1402 | B57 | `701 tr A & A-2` · `705 ch A to A-2` · `1021b` | `704` · `807` · `841` · `1334c` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14483) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14486) |
| 1403 | B57 | `109` · `1392` | `832 tr A & A-2` · `1077` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14490) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14493) |
| 1404a | B57 | `619 ch A to A-4` · `1393 ch AX to A-4` | `1391 ch AX to A-4` · `1461b ch AX to A-4` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14497) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14500) |
| 1404b | B57 | `1111b` · `1369` · `1414a ch A to A-4` · `1444` | `1400` · `1143b ch A to A-4 & B to B-4` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14502) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14506) |
| 1405 | B57 | `1175a ch A to A-4` · `1194 -* ch A to A-4` | `774` · `1283` · `1413a ch A-5 to A-4` · `1448 ch A-5 to A-4` · `1194 *-**` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14510) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14514) |
| 1406 | B57 | `1372a ch A to A-5` · `1437` | `1435` · `1451b` | C3 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14518) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14521) |
| 1407 | B57 | `675; 1080` · `1080` | `596` · `828` · `1019` · `1076 ch A to A-8` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14525) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14527) |
| 1408 | B57 | `109` · `147` · `874` | `47a` · `1148b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14531) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14534) |
| 1409 | B57 | `147` · `600` · `953` | `608` · `623` · `1414a` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14540) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14542) |
| 1410 | B57 | `1403` · `1414a ch A to A-8` · `1414b ch A to A-8` | `1386b` · `1404b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14546) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14549) |
| 1411 | B57 | `1398` · `1427b` | `1242b` · `1328` · `1355` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14553) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14559) |
| 1412a | B57 | `1383` · `1444 ch B to BX` | `1375` · `1411` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14563) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14569) |
| 1412b | B57 | `816b; 744` · `1360` · `1433b ch A to B` | `1387` · `1389a` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14571) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14577) |
| 1413a | B57 | `1302 ch A to A-5` · `1305` · `1334c` | `1451d` · `1461b ch AX to A-5` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14581) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14583) |
| 1413b | B57 | `1097b ch A-2 to A-5` · `1261 ch A-3 to A-5` | `1222a ch A-3 to A-5` · `1228 ch A-3 to A-5` | C5、C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14585) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14590) |
| 1414a | B58 | `770a` · `897` · `953` | `917` · `918a` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14597) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14600) |
| 1414b | B58 | `1347` · `1367b -*` | `1367b *-**` · `1357; 705` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14602) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14605) |
| 1415 | B58 | `837; 1446c` · `1220b ch A to A-5; 806 ch B-4 to B` | `1447 ch A to A-2` · `1456 ch A-6 to B` | C14 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14609) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14613) |
| 1416 | B58 | `540 ch B to B-8 & B-3 to B` · `977a` · `1069` | `643` · `743b` · `1105` · `1446c tr A & B` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14619) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14622) |
| 1417 | B58 | `470` · `1025` | `802b` · `1207` · `1240` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14626) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14629) |
| 1418a | B59 | `922b` · `925` | `918b` · `1418b` · `1419b` · `1433b` · `1438a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14636) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14639) |
| 1418b | B59 | `853` · `964a` · `1374` | `1134` · `1387` | C9、C14 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14641) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14645) |
| 1419a | B59 | `693` · `856` · `1379` | `888` · `918b` · `1426a` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14649) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14652) |
| 1419b | B59 | `1367b` · `1433b` | `197` · `713` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14654) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14658) |
| 1420 | B59 | `1330` · `1342a` · `1418a` | `1424b` · `1455b` · `1416` [†](../Plotto/corrections.html#ref-1420-after) | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14662) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14665) |
| 1421 | B59 | `619` · `1027` | `1330` · `1354a` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14669) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14673) |
| 1422a | B59 | `1421` · `1423` · `1427b` | `51a, b` · `1019` · `1424b` · `1433a` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14677) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14681) |
| 1422b | B59 | `1113` · `1353` | `1325` · `1333a` · `1359` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14683) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14686) |
| 1423 | B59 | `1389b` · `1422a` | `1332` · `1424a` · `1455a, b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14690) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14694) |
| 1424a | B59 | `1334a` · `1342a` | `1347` · `1348a` | C2、C12 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14698) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14703) |
| 1424b | B59 | `540` · `1414a` | `249` · `1163a` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14707) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14710) |
| 1425 | B59 | `541` · `586` | `1054` · `1075a` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14714) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14719) |
| 1426a | B59 | `74a, b` · `953` · `1409` | `54a` · `1414a` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14723) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14727) |
| 1426b | B59 | `691` · `1082b` · `1404b` | `181c` · `888` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14729) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14734) |
| 1427a | B59 | `1061` · `1082a, b` | `888` · `1019` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14738) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14741) |
| 1427b | B59 | `898` · `899` | `1342a` · `1343` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14743) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14746) |
| 1428 | B59 | `852` · `1433a` · `1443a` | — | C6 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14750) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14752) |
| 1429 | B60 | `730 ch A to A-8` · `832 ch A to A-8; 705 ch A to A-8` | `819 ch A-5 to A-8` · `906 ch A-2 to A-8` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14759) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14762) |
| 1430a | B60 | `245` · `697b` | `1051` · `1054` · `1055` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14766) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14769) |
| 1430b | B60 | `898` · `926` | `911` · `914` · `1229` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14771) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14773) |
| 1431 | B60 | `1180` · `1199 -*` | `801` · `822` · `828` · `833` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14777) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14781) |
| 1432 | B60 | `1127 ch A to A-8 & CN to NW` · `1270` | `1001b ch U to A & A to NW` · `1107a ch A to NW` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14785) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14789) |
| 1433a | B60 | `51a` · `852` | `1040` · `1358` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14795) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14797) |
| 1433b | B60 | `991` · `1366` | `1348a, b` · `1433a` | C10、C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14799) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14802) |
| 1433c | B60 | `1389b` · `1433b` | `1137a` · `1333b` · `1446b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14804) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14806) |
| 1434 | B60 | `756` · `791` | `1019` · `1447` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14810) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14813) |
| 1435 | B60 | `985` · `1111b` · `1046` · `1381` · `1406` | `596` · `623` · `1098` | C3 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14817) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14821) |
| 1436 | B60 | `1399` · `1402` | `662` · `1369` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14825) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14829) |
| 1437 | B60 | `455b` · `1024` · `1041 ch A to A-4` | `1052a` · `1398` · `1406` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14833) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14837) |
| 1438a | B20 | `677 ch B to A` · `1117` | `1451b ch A to A-7 & A-8 to A` · `1457 tr A & A-9` | C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14844) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14847) |
| 1438b | B20 | `63` · `798` · `985` · `1267c` | `153` · `1333a` · `1333b` | C4 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14849) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14854) |
| 1438c | B20 | `339` · `1310` · `1313a` | `1154a *-**` · `1319a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14856) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14861) |
| 1439a | B20 | `1402` · `1436` · `1437 ch A to A-2` | `1325` · `1290 ch A to A-2 & A-2 to A-8` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14865) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14868) |
| 1439b | B20 | `1147` · `1260a` | `606 ch A to A-8` · `619 ch A to A-8` · `661 ch A to A-8` | C1、C5 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14872) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14875) |
| 1439c | B20 | `1423` · `1427b` | `53` · `552a, b` · `606` · `681a` · `1424a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14877) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14880) |
| 1440 | B20 | `1283 ch A to A-8` · `1293b ch B to A` | `1384` · `1384 ch B to A-8; 1394 ch A to A-8` · `1384 ch B to A-8; 1400 ch A to A-8` | C6 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14884) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14891) |
| 1441a | B20 | `1354a` · `1392` | `746 ch B to A` · `888` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14895) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14898) |
| 1441b | B20 | `552b` · `1311` | `1357` · `1358` | C1、C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14900) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14905) |
| 1442 | B20 | `1249` · `1283` · `1301` · `1337` · `1447` | `1291a` · `1461a` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14909) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14912) |
| 1443a | B20 | `731` · `1366` | `866` · `875a tr A & A-2` · `1428` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14916) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14919) |
| 1443b | B20 | `438` · `1236` · `1133` · `1147 tr A & A-8` · `1260a` | — | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14921) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14924) |
| 1443c | B20 | `438` · `1236` · `1133` · `1147 tr A & A-8` · `1260a` | — | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14926) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14929) |
| 1444 | B20 | `586` · `1062` · `1091` · `1093` | `802a, b ch B to B-8` · `1045` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14933) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14935) |
| 1445 | B20 | `1244a, b` | `1245` · `1258` | C10、C14 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14939) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14944) |
| 1446a | B20 | `850b; 1243` · `1297` | `1254` · `1284` | C1、C13 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14948) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14952) |
| 1446b | B20 | `645` · `647` · `677` · `1154a` | `179a, b` · `1433c` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14956) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14960) |
| 1446c | B20 | `383` · `1279a` · `1325` | `471` · `1206` · `1258 ch A-6 to A` · `1309b ch A-3 to A` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14962) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14964) |
| 1447 | B61 | `791` · `1019` · `1031` · `1130` · `1434` | `456 ch A to A-8` · `1228` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14974) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14977) |
| 1448 | B61 | `1038 ch A-8 to A-5` · `1042a ch A to A-5` · `1280 ch A-3 to A-5` · `1405 ch A-4 to A-5` | `828 ch B-5 to A-5` · `836 ch A-2 to A-5` | C3 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14981) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14983) |
| 1449 | B61 | `1334c` · `833` · `1291b -*` | `642` · `732` · `750` · `787` · `879` · `951` · `1291b *-**` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14987) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14991) |
| 1450 | B61 | `1220a, b` · `1263` | `675` · `945` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14995) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:14998) |
| 1451a | B61 | `1408` · `1430a` · `1437` | `1392` · `1394` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15002) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15006) |
| 1451b | B61 | `1305 ch A-5 to A-8` · `1399` | `1052a` · `1408` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15008) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15010) |
| 1451c | B61 | `742` · `743a` · `870a` | `869` · `876a` · `870b ch A-6 to A` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15012) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15014) |
| 1451d | B61 | `690 ch A to F-A` · `1414a, b ch A to F-A` | `1286` · `1404b ch A-4 to F-A` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15016) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15020) |
| 1452 | B61 | `1387` · `1395` · `1399` | `1398` · `1403` · `1409` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15024) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15027) |
| 1453 | B61 | `1369` · `1389a` | `1045` · `1283` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15031) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15035) |
| 1454 | B61 | `61` · `87` · `1207` | `837` · `1100` · `1451c` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15039) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15043) |
| 1455a | B61 | `917` · `1379` | `1432 ch A to U and NW to A` · `1433a` | C11 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15049) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15052) |
| 1455b | B61 | `715a` · `1391` | `918b` · `922a` | C14 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15054) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15058) |
| 1456 | B61 | `516 ch A to A-5` · `624` · `783 ch A-7 to A-5` | `802b` · `803a` · `1222a ch A-3 to A-5` | C9 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15062) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15064) |
| 1457 | B61 | `1389a ch A to A-9` · `1394 ch A to A-9` · `1397 ch A to A-9` · `1438a ch A to A-9` | `662 ch A-2 to A-9` · `1337 ch A-8 to A-9` | C1、C2 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15068) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15072) |
| 1458 | B61 | `129` · `331` | `23a, b` · `873` · `1054 ch A to B` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15076) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15080) |
| 1459 | B61 | `1296` · `1304` · `1308` | `1204` · `1244b` · `1279b` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15084) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15088) |
| 1460 | B57 | `932` · `1074` | `598` · `1305 ch A-5 to A-4` | C7 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15095) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15099) |
| 1461a | B21 | `68` · `456` · `701` · `703` · `951` | `51a, b` · `952` | C8 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15107) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15110) |
| 1461b | B21 | `783` · `1111a` | `1064` · `1333b` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15112) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15115) |
| 1461c | B21 | `797 ch D-A to B` · `1183 ch SR to B` · `1146; 29` | `53` · `1187` · `1188` | C1 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15117) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15121) |
| 1461d | B21 | `1461a, b` | `1278b` · `1461c` | — | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15123) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15126) |
| 1462 | B11 | `85a; 340` · `540; 589` | `94a` · `506a` · `546b` | C10 | [PRE](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15134) · [POST](/Users/hy/Desktop/plotto/Plotto/plotto.txt:15137) |
