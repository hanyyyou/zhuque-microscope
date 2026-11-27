<div align="center">

<img src="./assets/hero-comparison.svg" alt="Zhuque Microscope V6.0 双代架构总览" width="100%">

# 🦅 朱雀显微镜 (`zhuque-microscope` V6.0)

**腾讯朱雀 AI 检测器【老版云 API (Gen-1) × 11.25 新版网页端 (Gen-2)】双代独立数学逆向、12 组正交消融矩阵与 100% 纯净正字法 Agent Skill**

[![CI](https://github.com/hanyyyou/zhuque-microscope/actions/workflows/ci.yml/badge.svg)](https://github.com/hanyyyou/zhuque-microscope/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-10b981?style=flat-square)](./LICENSE)
[![Version](https://img.shields.io/badge/版本-v6.0.0-6366f1?style=flat-square)](https://github.com/hanyyyou/zhuque-microscope)
[![Python](https://img.shields.io/badge/Python-3.11%2B_%7C_零外部依赖-3b82f6?style=flat-square)](#命令行显微镜与真机-k2-反卷积定位)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-Claude_Code_%7C_Cursor_%7C_Codex-f59e0b?style=flat-square)](#一分钟安装-agent-skill)

[**English Documentation**](./README.md) · [**简体中文主文档**](./README_CN.md) · [**双代白盒数学白皮书 (CN)**](./paper/whitepaper_cn.md) · [**English Whitepaper**](./paper/whitepaper_en.md)

</div>

---

## 核心背景：现在的“朱雀”其实是两套完全不同的算法！

**2026 年 11 月 25 日晚**是腾讯朱雀的分水岭。我们通过跨端同源盲测发现，目前市面上同时运行着**新旧两代截然不同的朱雀模型**：

| 对比维度 | 🟦 老版朱雀 · Gen-1（当前腾讯云商业 API 现行版） | 🟥 新版朱雀 · Gen-2（11.25 上新网页版 `matrix.tencent.com`） |
| :--- | :--- | :--- |
| **当前部署入口** | 腾讯云 EdgeOne 接口 `@makers/zhuque-text` 及市面第三方查重站 | 腾讯朱雀公开网页端（作者自测与平台责编审稿实际使用的版本） |
| **最小切分网格** | 按句末标点 `[。！？]` 累积，硬下界 **`L_min = 257` 字符**（`> 256`） | 强制对齐自然段 `\n\n`（计 `+2` 字符），段尾取整下界 **`L_min = 259` 字符** |
| **绿 / 黄 / 红阈值** | 绿 `< 0.50` ｜ 黄 `[0.50, 0.99)` ｜ **红 `≥ 0.99`（极宽松）** | 绿 `< 0.50` ｜ 黄 `[0.50, 0.90)` ｜ **红 `≥ 0.90`（大幅收紧）** |
| **切片合并算法** | 同 `label` 相邻即合并，取窗口**等权算术平均分** | 受约束 PELT 动态变点合并（`0` 同档转移，跨档需分裂能量 `ΔE > λ`） |
| **判别器关注焦点** | **仅看第 1 层**：句法概率脊线（碎逗与书面`地/得`冲突）+ 原词复现率 | **四层联防**：第 1 层 + **影视感官镜头词** + **对话微动作** + **反洗稿识别头** |
| **对旧洗稿偏方的反应** | **完全免疫**（塞感叹词、刷反问、句中腰斩照样给 `98%~100%` 绿） | **精准反杀**（旧版 `100%` 绿稿直接跌至 **`32.97%`**，加感叹弹幕反飙 **`0.8500`**！） |

> **一句话看懂行业乱象**：第三方洗稿工具调的是**老版 API（Gen-1）**给你测出“98% 假绿”，发给编辑上**新版网页端（Gen-2）**一查直接满屏标黄标红；而十年前的纯手打老书之所以躺枪，是因为踩中了 **Gen-2 新增的“天气/光影/五官微距镜头词”惩罚层（误杀段密度是全绿真人书的 `17.6` 倍）**！

---

## 🚀 开箱即用：新旧双版本解决方案直达入口（会代码 / 不会代码都能直接用！）

无论你是**纯手打作者**、**用网页版 DeepSeek/Claude/ChatGPT 的创作者**，还是**用 Claude Code / Cursor 的开发者**，本仓库均已针对老版与新版备好现成可用的解决方案：

| 你的身份与目标场景 | 直接可用的解决方案入口 | 实测验证效果 |
| :--- | :--- | :--- |
| **🟥 要过 11.25 新版朱雀网页端（最严标准，同时兼容老版）**<br>*适合只用网页聊天框、不敲代码的创作者* | 👉 **[点此复制《新版网页端 100% 全绿终极提示词》](./prompts/01_新版朱雀网页端_100%全绿终极提示词.md)** | 新版网页真机一刀未切 **`100.00%` 全绿 (`0.1016`)** |
| **🟦 要过老版朱雀云 API / 常规平台审稿（100% 出版级规范`的地得`）**<br>*适合对严格书面正字法与标点规范有要求的场景* | 👉 **[点此复制《老版 API 纯净正字法过检提示词》](./prompts/02_老版朱雀API_纯净正字法过检提示词.md)** | 官方 API 1.46万字 `52/52` 窗 **`100.00%` 全绿 (`0.0552`)** |
| **🛡️ 纯手打真人作者被冤枉标黄（不用 AI 改文，自己微调）**<br>*3 分钟精准拔除误伤词，不删对话不毁文风* | 👉 **[点此查看《纯手打作者 3 分钟防误杀自救清单》](./prompts/03_纯手打真人作者_3分钟防误杀自救清单.md)** | 拔除 `17.6x` 镜头词与 `300c` 邻窗连坐隐患即刻回绿 |
| **💻 程序员 / AI Agent 重度用户（自动化六道硬闸门闭环）**<br>*支持 Claude Code / Cursor / Codex 自动改稿验分直到 `PASS`* | 👉 装入 [`skills/webnovel-anti-zhuque`](./skills/webnovel-anti-zhuque/SKILL.md) + 本地 [`zhuque_fusion_audit.py`](./engine/zhuque_fusion_audit.py) | 毫秒级精确报行号 `Lxx` + `--live-api` 反卷积抓真凶块 |

---

下面分别给出我们实测破译的 **【老版 Gen-1 完整数学方程组】** 与 **【新版 Gen-2 完整数学方程组】**。

---

## 🟦 第一套数学模型：老版朱雀（Gen-1 · 腾讯云商业 API 现行版）

基于 **129 次官方 API 白盒受控探针实验**（利用 `is_merge=false` 直接提取未合并原子窗），老版朱雀的四步计算流水线已被还原至**源码级四位小数闭合（误差 `≤ ±0.0003`）**：

### 1. 句末切分与 `K=2` 相邻双窗重叠卷积方程（18/18 组闭合误差 `≤ ±0.0003`）

按句末标点累积至 $` \mathrm{len}(\mathrm{buf}) \ge 257 `$ 切出 `N` 个原子窗 $` W_1, \dots, W_N `$ ，后端将其两两拼接为 `N - 1` 个 `≤ 512 token` 的重叠评估块 $` B_k = W_k \oplus W_{k+1} `$ 送入 Transformer 得出原始概率 $` b_k `$ ，再对半平摊投影回每个原子窗：

$$
p_1^{\mathrm{Gen1}} = b_1, \qquad p_i^{\mathrm{Gen1}} = \frac{b_{i-1} + b_i}{2} \quad (2 \le i \le N - 1), \qquad p_N^{\mathrm{Gen1}} = b_{N-1}
$$

### 2. 老版单块判别特征方程 $` b_k^{\mathrm{Gen1}} `$

$$
b_k^{\mathrm{Gen1}}(B_k) = \sigma\!\Big(\beta_0 + \beta_{\mathrm{syn}}\,\Phi_{\mathrm{syntax}}(c/p,\ D_{\text{地/得}}) + \beta_{\mathrm{idiom}}\,D_{\mathrm{idiom}} - \beta_{\mathrm{rep}}\,\mathrm{rep}_{60} - \beta_{\mathrm{calc}}\,D_{\mathrm{calc}}\Big)
$$

- **核心物理特性**：老版几乎只考核句法脊线耦合项 $` \Phi_{\mathrm{syntax}} `$ （高碎逗配书面`地/得`暴涨 `+0.3685`）、四字成语套话 $` D_{\mathrm{idiom}} `$ 与 60 字原词复现率 $` \mathrm{rep}_{60} `$ （同义词轮换拉高 `+0.0889`），**缺失反洗稿头与微动作/镜头重罚项**。

### 3. 同档等权合并与 `softmax_confidence` 源码级闭式解（33/33 组误差 `≤ ±0.00018`）

- **合并段得分（`is_merge=true`）**：当且仅当相邻窗 `label` 相同（`< 0.50` 绿 / `[0.50, 0.99)` 黄 / `≥ 0.99` 红）时合并，得分为**窗口等权算术平均** $` \mathrm{conf}(S_{a..b}) = \frac{1}{b - a + 1}\sum_{i=a}^{b} p_i^{\mathrm{Gen1}} `$ 。
- **文档顶层 `softmax_confidence`**：仅抽取非重叠奇序号配对块向量 $` \mathbf{e} = (b_1, b_3, \dots, b_{2K-1}) `$ （其中 $` K = \lfloor N/2 \rfloor `$ ），一旦存在任一奇块 `≥ 0.50` 即计算无温度 Softmax 权重和：

$$
\text{softmax\_confidence}(\mathbf{e}) = \begin{cases} b_1, & K = 1 \\ \dfrac{1}{K}\displaystyle\sum_{m=1}^{K} b_{2m-1}, & K \ge 2 \ \land \ \forall m,\ b_{2m-1} \lt 0.50 \\ \min\!\left(0.9999,\ \dfrac{\displaystyle\sum_{m=1}^{K} \mathbb{I}(b_{2m-1} \ge 0.50)\,e^{b_{2m-1}}}{\displaystyle\sum_{m=1}^{K} e^{b_{2m-1}}}\right), & K \ge 2 \ \land \ \exists\, m,\ b_{2m-1} \ge 0.50 \end{cases}
$$

---

## 🟥 第二套数学模型：11.25 新版朱雀（Gen-2 · 公开网页端现行版）

基于 **43 份官方检测报告（205+ 个真实带分切片、11 部番茄榜单真人热书与 17 版同源受控实验）**，11.25 新版网页端在保留底层局部脊线的基础上，重构了**四层叠加判别空间**与**受约束 PELT 变点合并器**：

### 1. 新版四层叠加原子窗判别方程 $` p^{\mathrm{Gen2}}(W) `$

$$
p^{\mathrm{Gen2}}(W) = \sigma\!\Big(\underbrace{z^{\mathrm{Gen1}}(W)}_{\text{第1层：句法脊线与复现率}} + \underbrace{\gamma_{\mathrm{cam}}\,D_{\mathrm{cam}} + \gamma_{\mathrm{act}}\,(D_{\mathrm{act}} + I_{\mathrm{mid\_q}})}_{\text{第2层：影视镜头词与句中腰斩微动作}} + \underbrace{\gamma_{\mathrm{inc}}\,I_{\mathrm{INC}} + \gamma_{\mathrm{hum}}\,D_{\mathrm{HUM}}}_{\text{第3层：DAMAGE反洗稿与补漏反问头}} + \underbrace{\gamma_{\mathrm{prop}}\,H_{\mathrm{props/100}}}_{\text{第4层：259c微窗独立道具拥挤熵}}\Big)
$$

- **第 2 层（跨书真人误杀铁证 `AUC = 0.835`）**：重罚天气/光影/冷热/五官微距词 $` D_{\mathrm{cam}} `$ （真人被误杀切片 `3.53/千字` vs 全绿真人书 `0.20/千字`，**相差 `17.6` 倍**！）以及对话舞台微动作 $` D_{\mathrm{act}} `$ 与西式句中腰斩断引 $` I_{\mathrm{mid\_q}} `$ （`+6.8σ` 异常）。
- **第 3 层（`DAMAGE` 类反洗稿风格头）**：精准猎杀低端洗稿器塞入的夸张口语感叹弹幕 $` D_{\mathrm{HUM}} `$ （如 `坏了…啊！`）与替大纲打补丁的长逗链反问 $` I_{\mathrm{INC}} `$ （`，，？` 相关系数 `r = +0.470`）。
- **第 4 层（微窗实体拥挤熵）**：单 `259c` 窗每百字不重复具象道具数 $` H_{\mathrm{props/100}} `$ 与实测 AIGC 分呈头号强正相关（**`Pearson r = +0.766`**）。

### 2. 受约束 PELT 动态变点切分与边缘稀释方程

1. **自然段网格硬驻留约束**：仅在 `\n\n`（计 `+2` 字符）处切分，非末尾切片严格满足 $` c(S_k) = \mathrm{len}(\mathrm{raw\_slice}_k) + 2 \ge 259 `$ 。
2. **零同档转移与分裂能量判据**：`173` 次相邻切片转移中 `绿→绿 = 0`、`黄→黄 = 0`（红线收紧至 `0.90`）。跨档分裂需满足方差缩减能量超过惩罚常数 $` \lambda `$ ：

$$
\Delta\mathcal{E}(W_1, W_2) = \frac{c_1 c_2}{c_1 + c_2}\left(\bar{p}_{W_1}^{\mathrm{Gen2}} - \bar{p}_{W_2}^{\mathrm{Gen2}}\right)^2 \gt \lambda
$$

3. **加权线性守恒与 `300c` 边缘稀释伪装**：当小窗 $` B `$ 未达分裂能量并入万字大绿块 $` A `$ 时，总分严格满足 $` S(A \cup B) = \frac{c_A S(A) + c_B S(B)}{c_A + c_B} `$ （实测 `269c @ 0.5532` 浅黄窗并入 `12,602c @ 0.0604` 深绿块仅使总分微升 `+0.0103`，修补时切勿盲锁切口边缘 `300` 字！）。只要全文每个 `≥ 259c` 原子窗压入 `< 0.45`，整篇必然坍缩为 **1 个完整绿段（一刀未切）**。

---

## 12 组单变量正交消融实测表：新旧双代响应对比

| 实验组与唯一改动变量（`2,758c` 10 窗基线） | Gen-1 API 窗均 $` \bar{p} `$ | Gen-1 偏导 $` \Delta\bar{p} `$ | Gen-1 绿标率 | Gen-2 网页端表现与双代差异解读 |
|---|---:|---:|---:|---|
| **`T0` 控制基线** | `0.0582` | `0.0000` | **`100.00%`** | 新版网页端整篇 1 段 **`100.00%` 绿 (`0.1016`)** |
| **`T1` `......` → 标准中文 `……`** | `0.0601` | `+0.0019` | **`100.00%`** | 双代均无影响，**英文省略号偏方彻底废除** |
| **`T2` `，“` → 标准冒号 `：“`** | `0.0602` | `+0.0020` | **`100.00%`** | 双代均无影响，**强制零冒号偏方彻底废除** |
| **`T3` 高碎逗(`c/p=7.1`)直接恢复 `地/得`** | `0.4267` | `+0.3685` | `58.56%` | 双代均暴雷：机械碎逗与规范`地/得`剧烈冲突 |
| **`T4` 高碎逗恢复 `……`+`：`+`地/得`** | `0.4684` | `+0.4102` | `48.83%` | 双代均暴雷：不改分句节奏直接去偏方必翻车 |
| **`T5` 口语底色改自然分句 (`c/p=2.46`)** | `0.0216` | `-0.0367` | **`100.00%`** | 消除人为机械碎逗，更贴近真人热书节奏 |
| **`T6` 规范 `……`+`：`+`地/得` + 自然句号 (`1.96`)** | **`0.1668`** | `+0.1085` | **`100.00%`** | **`2×2` 负耦合暴降 `-0.3016`，零错字重回全绿！** |
| **`T7` 注入一梯队套话 (`26`处)** | `0.0736` | `+0.0153` | `100.00%` | Gen-1 温和，**Gen-2 网页端直接标红 (`>0.90`)** |
| **`T8` 二代微动作 + 句中腰斩** | `0.0773` | `+0.0191` | `100.00%` | **典型假绿陷阱**：API 放行，**Gen-2 飙 `+6.8σ` 标黄** |
| **`T9` 一阶天气光影五官微距 (`37`处)** | `0.1113` | `+0.0531` | `100.00%` | **典型假绿陷阱**：API 放行，**Gen-2 跌至 `32.97%` 绿** |
| **`T10` `INC` 补漏设问 + `HUM` 洗稿弹幕** | `0.0645` | `+0.0063` | `100.00%` | **最大代差**：API 完全失明，**Gen-2 反飙 `0.8500`！** |
| **`T11` 同义词轮换 (`rep60: 4.5%→1.88%`)** | `0.1471` | `+0.0889` | `100.00%` | 双代共同高危项（单块已达 `0.5725`） |

---

## 🏆 双代通杀终极方案：V6.0【100% 纯净正字法】真机满贯验证

取 **Gen-1 与 Gen-2 约束条件的严格交集**，本仓库的 V6.0 Skill 彻底摒弃了所有错别字与怪异标点，仅凭纯语言学重构同时打穿双代模型：
- **古言权谋 1.46 万字长篇**（[`seizi_v6_clean_orthography.md`](./benchmarks/specimens/seizi_v6_clean_orthography.md)）：完整保留 `49` 处`地`、`76` 处`得`、`45` 处`：`、`13` 处`……`（`0` 处 `......`，且 Gen-2 六大禁忌项全为 `0`），真机 `52/52` 原子窗 `100.00%` 全绿、整篇 1 段一刀未切（`softmax = 0.0552`）！
- **现代都市悬疑跨题材对照**：[`urban_suspense_raw_ai.md`](./benchmarks/specimens/urban_suspense_raw_ai.md)（`0.9997` 全红） → [`urban_suspense_v6_clean.md`](./benchmarks/specimens/urban_suspense_v6_clean.md)（`5/5` 窗 `100.00%` 全绿）！

---

## 一分钟安装 Agent Skill

直接发给你的 **Claude Code、Cursor、Codex、Antigravity 或 OpenClaw**：
```text
帮我安装这个 skill：https://github.com/hanyyyou/zhuque-microscope/tree/main/skills/webnovel-anti-zhuque
```

或通过 `npx skills` 一键安装：
```bash
npx skills add hanyyyou/zhuque-microscope
```

---

## 命令行显微镜与真机 `K=2` 反卷积定位

零第三方依赖（仅需 Python 标准库），内置新旧双代独立评估器：

```bash
# 1. 0.1 秒在 249 条脱敏切片数据上复现切分下界、0 同档转移与真人误杀 17.6x 差距
python3 benchmarks/verify_theorems.py

# 2. --strict 双代交集六道硬闸门（同时满足 Gen-1 API 与 Gen-2 网页新版，Exit Code 0 放行）
python3 engine/zhuque_fusion_audit.py --strict benchmarks/specimens/seizi_v6_clean_orthography.md

# 3. --dual 新旧双代照妖对比（同屏分别输出 Gen-1 云 API 分数 vs Gen-2 网页新版分数！）
python3 engine/zhuque_fusion_audit.py --dual benchmarks/specimens/v4b_legacy_crash_excerpt.md

# 4. --live-api 官方 API 白盒 K=2 反卷积定位（填入你自己的 EdgeOne 免费 Key，直接反解底层 b_k 真凶块）
export ZHUQUE_API_KEY="sk-你的腾讯云EdgeOne密钥"
python3 engine/zhuque_fusion_audit.py --live-api your_novel.md

# 5. --diff 相位锁死修补校验（监控 Δchars ≈ 0，防止局部改字引发下游 K=2 窗口相位漂移）
python3 engine/zhuque_fusion_audit.py --diff old.md patched.md
```

---

## 开源协议与致谢

本项目由 **韩士琦 (Shiqi Han)** 基于 **[MIT License](./LICENSE)** 完全开源发布（无任何商业捆绑）。如果这套新旧双代独立数学逆向、消融数据或纯净正字法 Skill 帮到了你的创作或研究，**欢迎点亮右上角 ⭐ Star 防走失**，后续将持续追踪朱雀下一代模型演进！
