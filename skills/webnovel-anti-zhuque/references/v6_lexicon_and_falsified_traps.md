# V6.0 Dual-Generation Controlled Lexicon, Before/After Patterns & Falsified Myths

> **SPDX-License-Identifier: MIT** (`https://github.com/hanyyyou/zhuque-microscope`)

---

## I. Four-Tier Linguistic Trigger Lexicon (Gen-1 Cloud API + Gen-2 Web V5.0)

### 1. `T1` · High-Probability LLM Clichés, 4-Char Idioms & Parallelisms (Target `= 0`)
- **Melodrama & Frame Clichés**: `死死`、`瞬间`、`下一秒`、`下一息`、`猛地`、`径直`、`话音未落/刚落`、`居高临下`、`好整以暇`、`瞳孔骤缩`、`鸦雀无声`、`落针可闻`、`空气仿佛`、`时间仿佛`、`泛起一[丝抹层]`、`勾起一抹`、`透着一股`、`不是……而是`、`如坠冰窖`、`戛然而止`、`一丝不易察觉`、`血色退干净`、`眼里最后一点温度`。
- **Clean-Orthography Ridge Idioms (Exposed when `地/得` is restored)**: `脸色铁青`、`感激涕零`、`九霄云外`、`大马金刀`、`提心吊胆`、`衣衫不整`、`装大尾巴狼`、`欢欢喜喜地`、`客客气气地`、`自顾自地`、`像泼了盆冷水似的`。
- **Symmetric Antithesis Templates**: `他拿我当X，你把我当Y`、`每一口X，每一口Y`、`X要你死，Y要你活`。

### 2. `T2` · Conversational Stage Micro-Gestures & Quote Templates (Gen-2 Top Trigger, Target `= 0`)
- **Hand / Lip / Gaze Micro-Gestures**: `拿指尖敲/点/摩挲`、`弯了弯嘴角`、`嘴角勾/弯/扬`、`轻笑了一声`、`低笑了一声`、`微微颔首`、`垂眸/抬眸`、`睫毛都没抬`、`抿了抿唇`、`扶着桌子往后退了半步`、`心里咯噔`、`下意识摸`、`看疯子似的`、`像在聊家常`、`慢条斯理`、`字字诛心`。
- **Consecutive `[XX地+Verb]：“Quote”` Chains**: Limit `XX地[说问笑应喊道]：“` to `<= 1` per `260c` window.

### 3. `T3` · Weather / Lighting / Temperature / Anatomy Camera Filter (`<= 0.6/1k` chars)
- `寒风/冷风/夜风`、`雨丝/细雨`、`风雪/雪花`、`月光/月色/夜色`、`光晕/烛火/灯影/微光/阴影`、`潮气/寒意/冷意/凉意/冰凉/滚烫`、`苍白/惨白/薄红/泛红`、`指腹/眼尾/眉梢/睫毛/喉结/锁骨/耳廓/脉搏`。
- *Empirical Fact*: `0.20~0.46/1k` in full-green human bestsellers vs `3.53~4.88/1k` (`10.6x–17.6x`) in misjudged human slices!

### 4. `T4` · Gen-2 Anti-Humanizer (`DAMAGE`) & Discourse Triggers (Target `= 0`)
- **Wash-Slop Exclamations (`HUM`)**: `坏了，……啊！`、`奇怪，……真是吓死个人了！`、`说起来真是邪门`、`(压根|根本)不是……，(居然|反倒)是……！`
- **Outline-Patching Rhetorical Questions (`INC`)**: `不对啊，……怎么一进大理寺就全招了？`
- **Syntax/Punctuation Glitches**: `吗。/呢。`、everyday ironic single quotes `‘好大兄’/‘喜茶’`、8-char noun collisions (`小丫鬟刚出门，外头小丫鬟就……`).

### 5. `W-Shield` · Grounded Pragmatic Reckoning Markers (`0.8 ~ 2.2 / 100` chars)
- `原本`、`本来`、`只当`、`寻思`、`总寻思`、`盘算`、`亏我`、`说白了`、`说起来`、`算起来`、`算算工夫`、`估摸着`、`合着`、`敢情`、`犯不着`、`省得`、`按理说`、`毕竟`、`其实`、`果然`、`偏偏`、`压根`、`估计`、`谁能想到`。

---

## II. Clean-Orthography Before / After Surgical Examples

1. **Eliminating Idioms + Symmetric Parallelism (`0.8730` Yellow $\longrightarrow$ `0.0995` Deep Green with Standard `地/得/：`)**:
   - ❌ **Before**: `裴云舟把声音压得极低：“你的后路全断了，每一口气，每一口饭，都是侯府赏的。拓跋烈拿你当刀使，我偏要把你好好养在跟前。”`
   - ✅ **After**: `裴云舟说话的声音不高：“眼下回北燕的路早就断干净了，往后在侯府吃穿用度都归大房管。拓跋烈那边只管催着沈玉娇去送命，我这儿倒犯不着跟二弟争这一时。”`

2. **Converting `INC` Plot-Hole Question into Pragmatic Reckoning (`0.5420` Yellow $\longrightarrow$ `0.1016` Green)**:
   - ❌ **Before**: `不对啊，那个送菜的货郎在京城混了十年，平时半句北燕话都不说，怎么一进大理寺底细就全招光了？`
   - ✅ **After**: `原本我还寻思着，那个送菜的货郎在京城待了那么些年，平时跟街坊说话挺稳妥的。我只当货郎那条线万无一失呢，谁能想到裴云舟的大理寺早就把货郎的底细摸得一清二楚了！`

---

## III. Empirically Falsified Myths (89 API Runs + 43 Web Reports)

| Myth | Empirical Verdict | Proof |
|---|---|---|
| *"Must use ASCII `......` and `0` colons `：`"* | **Falsified** | Restoring `……` (`T1: +0.0019`) and `：“` (`T2: +0.0020`) has near-zero impact |
| *"Must replace `地/得` with `的` typos to pass"* | **Superseded** | Caused by `2×2` coupling with `c/p=5.7` choppy commas & idioms; clean `地/得` + natural `c/p=1.96` (`T6`) achieves `100%` Green (`0.1668`) |
| *"Dialogue quotes must be minimized"* | **Falsified** | `44%` direct quotes (`0.1016`) vs `19%` indirect (`0.1051`), `Δ = 0.0035 < 0.01` noise floor |
| *"Mid-quote action splits humanize dialogue"* | **Falsified** | `+6.8σ` outlier on Gen-2 Web; triggers Tier-2 micro-gesture clusters |
| *"Insert narrator `?` every 300 chars"* | **Falsified** | Positively correlated with Gen-2 AI score (`ρ = +0.37`); `0` narrator `?` in `0.1016` patch |
