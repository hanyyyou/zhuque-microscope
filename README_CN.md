<div align="center">

<img src="./assets/hero-comparison.svg" alt="Zhuque Microscope V6.0 架构总览" width="100%">

# 🦅 朱雀显微镜 (`zhuque-microscope` V6.0)

**新旧双代腾讯朱雀 AI 检测器白盒数学逆向（`K=2` 双窗神经卷积方程 · `softmax` 精确解 · 12 组正交消融矩阵）与 100% 纯净正字法 Agent Skill**

[![CI](https://github.com/hanyyyou/zhuque-microscope/actions/workflows/ci.yml/badge.svg)](https://github.com/hanyyyou/zhuque-microscope/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/开源协议-MIT-10b981?style=flat-square)](./LICENSE)
[![Version](https://img.shields.io/badge/版本-v6.0.0-6366f1?style=flat-square)](https://github.com/hanyyyou/zhuque-microscope)
[![Python](https://img.shields.io/badge/Python-3.9%2B_%7C_零外部依赖-3b82f6?style=flat-square)](#命令行显微镜与真机-k2-反卷积定位)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-Claude_Code_%7C_Cursor_%7C_Codex-f59e0b?style=flat-square)](#一分钟安装-agent-skill)

[**English Documentation**](./README.md) · [**简体中文主文档**](./README_CN.md) · [**双代白盒数学白皮书 (CN)**](./paper/whitepaper_cn.md) · [**English Whitepaper**](./paper/whitepaper_en.md)

</div>

---

## 项目缘起：用硬核实验终结一切“降朱雀玄学”

2026 年 11 月 25 日，腾讯朱雀公开网页端（`matrix.tencent.com/ai-detect`）悄然升级模型，全网随即爆发两大怪象：**大量十年前的纯手打老书与番茄在榜真人热书被误判标黄标红**；同时**在商业 API 工具测出 `98%+` 绿标的稿件，一粘到网页版瞬间跌穿至 `32.97%`**，用市面洗稿器加感叹词反而触发 `0.8500` 暴雷反弹。

本项目通过 **89+40 次腾讯云官方 API 白盒受控探针实验**（直接调取 `is_merge=false` 原生未合并原子窗 + 12 组单变量正交消融 + 55 轮闭环迭代）与 **43 份网页端报告（205+ 个带分切片、11 部真人热书对照）**，一次性做透三件事：

1. **小数点后四位白盒破译后端数学流水线**：完整推导出 `L_min = 257c / 259c` 切分边界、**`K=2` 相邻双窗重叠神经块卷积公式**（18/18 组闭合误差 `≤ ±0.0003`）、同档等权合并公式（13/13 组误差 `≤ ±0.00006`）与奇序号网格 `softmax_confidence` 源码级闭式方程（33/33 组误差 `≤ ±0.00018`）；
2. **实锤 API 与网页端代差 + 真人误杀同源铁证（`AUC = 0.835`）**：证实腾讯云 EdgeOne API 目前仍运行升级前的 **Gen-1 旧版模型**，而网页端已升级 **Gen-2 四层联防模型**（真人被误杀切片的天气/光影/五官微距词密度是全绿真人书的 **`17.6` 倍**）；
3. **升级 V6.0【100% 纯净正字法标准】（彻底废除错别字与怪异标点偏方！）**：完全不需要“把`地/得`故意错写成`的`、把`……`改成英文`......`、强制 0 冒号”这类容易被腾讯打补丁的脆弱技巧——在 **`14,624` 字古言长篇**（[`seizi_v6_clean_orthography.md`](./benchmarks/specimens/seizi_v6_clean_orthography.md)：含 `49` 处`地`、`76` 处`得`、`45` 处`：`、`13` 处`……`，实测 **`52/52` 窗全绿、1 段一刀未切、`softmax = 0.0552`**）与 **现代都市悬疑跨题材对照**（[`urban_suspense_raw_ai.md`](./benchmarks/specimens/urban_suspense_raw_ai.md) `0.9997` 全红 → [`urban_suspense_v6_clean.md`](./benchmarks/specimens/urban_suspense_v6_clean.md) **`5/5` 窗 `100.00%` 全绿**）上双双通过官方真机闭环验收！

---

## 四大白盒数学方程一览

1. **原子窗切分下界**：在句末标点 `[。！？][”’"]*\n*` 累积，严格满足 `len(buf) ≥ 257`（即 $` \mathrm{len}(\mathrm{buf}) \gt 2^8 = 256 `$ ，网页段网格向上取整下确界为 `259c`）。

2. **`K=2` 双窗重叠神经块卷积**：`N` 个原子窗两两拼接为 `N - 1` 个 `≤ 512 token` 评估块 $` B_k = W_k \oplus W_{k+1} `$ 产出原始概率 $` b_k `$ ，单窗输出严格满足：

$$
p_1 = b_1, \qquad p_i = \frac{b_{i-1} + b_i}{2} \quad (2 \le i \le N - 1), \qquad p_N = b_{N-1}
$$

3. **同档合并与精确双临界常数**：相邻窗合并当且仅当 $` \mathrm{label}(W_i) = \mathrm{label}(W_{i+1}) `$ （二分实测精确边界：黄线 `θ_yellow = 0.50`，**Gen-1 API 红线 `θ_red = 0.99`** `[0.9896, 0.9910]` vs **Gen-2 网页端红线 `θ_red = 0.90`**），合并得分为窗口**等权算术平均**：

$$
\mathrm{conf}\!\left(\bigcup_{i=a}^{b} W_i\right) = \frac{1}{b - a + 1}\sum_{i=a}^{b} p_i
$$

4. **源码级精确闭式 `softmax_confidence`（33/33 组多窗实测误差 `≤ ±0.00018`）**：仅对非重叠奇序号主网格块向量 $` \mathbf{e} = (b_1, b_3, \dots, b_{2K-1}) `$ （其中 $` K = \lfloor N/2 \rfloor `$ ）做无温度指数归一化，累加 `≥ 0.50` 块的 Softmax 权重：

$$
\text{softmax\_confidence}(\mathbf{e}) = \begin{cases} b_1, & K = 1 \\ \dfrac{1}{K}\displaystyle\sum_{m=1}^{K} b_{2m-1}, & K \ge 2 \ \land \ \forall m,\ b_{2m-1} \lt 0.50 \\ \min\!\left(0.9999,\ \dfrac{\displaystyle\sum_{m=1}^{K} \mathbb{I}(b_{2m-1} \ge 0.50)\,e^{b_{2m-1}}}{\displaystyle\sum_{m=1}^{K} e^{b_{2m-1}}}\right), & K \ge 2 \ \land \ \exists\, m,\ b_{2m-1} \ge 0.50 \end{cases}
$$

---

## 12 组单变量正交消融实测表（`2,758c` 10 窗严格受控基线）

| 实验组与唯一改动变量 | 原子窗均值 $` \bar{p} `$ | 变化量 $` \Delta\bar{p} `$ | 峰值块 $` \max(b_k) `$ | `softmax` | 绿标率 | 核心物理结论 |
|---|---:|---:|---:|---:|---:|---|
| **`T0` 控制基线** | `0.0582` | `0.0000` | `0.1419` | `0.0442` | **`100.00%`** | 全绿参照系 |
| **`T1` `......` → 标准中文 `……`** | `0.0601` | `+0.0019` | `0.1419` | `0.0399` | **`100.00%`** | **英文省略号偏方完全多余** |
| **`T2` `，“` → 标准冒号 `：“`** | `0.0602` | `+0.0020` | `0.1522` | `0.0445` | **`100.00%`** | **零冒号偏方完全多余** |
| **`T3` 高碎逗(`c/p=7.1`)直接恢复 `地/得`** | `0.4267` | `+0.3685` | `0.8043` | `0.2978` | `58.56%` | 机械碎逗与规范`地/得`剧烈冲突 |
| **`T4` 高碎逗恢复 `……`+`：`+`地/得`** | `0.4684` | `+0.4102` | `0.7868` | `0.5118` | `48.83%` | 不改分句节奏直接去偏方必翻车 |
| **`T5` 口语底色改自然分句 (`c/p=2.46`)** | `0.0216` | `-0.0367` | `0.0603` | `0.0153` | **`100.00%`** | 消除人为碎逗反而更像真人 |
| **`T6` 规范 `……`+`：`+`地/得` + 自然句号 (`1.96`)** | **`0.1668`** | `+0.1085` | `0.6733` | `0.1025` | **`100.00%`** | **`2×2` 负耦合暴降 `-0.3016` 全绿破局！** |
| **`T7` 注入一梯队套话 (`26`处)** | `0.0736` | `+0.0153` | `0.1574` | `0.0675` | `100.00%` | Gen-1 温和，Gen-2 网页端高危 |
| **`T8` 二代微动作 + 句中腰斩** | `0.0773` | `+0.0191` | `0.2727` | `0.0839` | `100.00%` | Gen-2 网页端 `+6.8σ` 标黄主因 |
| **`T9` 一阶天气光影五官微距 (`37`处)** | `0.1113` | `+0.0531` | `0.5165` | `0.0657` | `100.00%` | Gen-2 真人热书误杀头号元凶 |
| **`T10` `INC` 补漏设问 + `HUM` 洗稿弹幕** | `0.0645` | `+0.0063` | `0.2560` | `0.0400` | `100.00%` | Gen-1 完全免疫，Gen-2 飙 `0.85`！ |
| **`T11` 同义词轮换 (`rep60: 4.5%→1.88%`)** | `0.1471` | `+0.0889` | `0.5725` | `0.0867` | `100.00%` | 除句法耦合外头号增 AI 因子 |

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

零第三方依赖（仅需 Python 3.9+ 标准库），专门解决**官方检测器只给大段黄红分、不告诉 AI 具体哪一行哪两个相邻窗出问题**的痛点：

```bash
# 1. 0.1 秒在 249 条脱敏切片数据上复现切分下界、0 同档转移与真人误杀 17.6x 差距
python3 benchmarks/verify_theorems.py

# 2. --strict 纯净正字法六道硬闸门（Agent 改稿闭环必跑：Exit Code 0 放行 / 1 报精确行号 Lxx）
python3 engine/zhuque_fusion_audit.py --strict benchmarks/specimens/seizi_v6_clean_orthography.md

# 3. --dual 新旧双代照妖对比（同屏诊断 Gen-1 腾讯云 API 假绿 vs Gen-2 网页新版崩盘隐患）
python3 engine/zhuque_fusion_audit.py --dual benchmarks/specimens/v4b_legacy_crash_excerpt.md

# 4. --live-api 官方 API 白盒 K=2 反卷积定位（需自备腾讯云 EdgeOne 免费 Key，直接反解底层 b_k 真凶块！）
export ZHUQUE_API_KEY="sk-你的腾讯云EdgeOne密钥"
python3 engine/zhuque_fusion_audit.py --live-api your_novel.md

# 5. --diff 相位锁死修补校验（监控 Δchars ≈ 0，防止局部改字引发下游 K=2 窗口相位漂移）
python3 engine/zhuque_fusion_audit.py --diff old.md patched.md
```

---

## 开源协议与致谢

本项目由 **韩士琦 (Shiqi Han)** 基于 **[MIT License](./LICENSE)** 完全开源发布（无任何商业捆绑）。如果这套双代白盒数学推导、消融数据或纯净正字法 Skill 帮到了你的创作或研究，**欢迎点亮右上角 ⭐ Star 防走失**，后续将持续跟进朱雀模型迭代！
