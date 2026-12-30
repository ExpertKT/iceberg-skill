<div align="center">

<img src="assets/social-preview-zh.png?v=3" alt="冰山 Skill 封面图" width="100%" />

<br/>

**中文 · [English](README.en.md)**

[![Validate Skill](https://github.com/ExpertKT/iceberg-skill/actions/workflows/validate.yml/badge.svg)](https://github.com/ExpertKT/iceberg-skill/actions/workflows/validate.yml)
[![Release](https://img.shields.io/github/v/release/ExpertKT/iceberg-skill?color=2b5b78&label=Release)](https://github.com/ExpertKT/iceberg-skill/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-181a1d.svg)](LICENSE)
[![Format: SKILL.md](https://img.shields.io/badge/Format-SKILL.md-5a5e63.svg)](SKILL.md)

[为什么做冰山](#为什么做冰山) · [四步闭环](#四步闭环) · [领域透镜](#领域透镜) · [安装使用](#安装使用) · [参与贡献](CONTRIBUTING.md) · [更新日志](CHANGELOG.md)

<br/>

<sub>*「冰山运动之所以雄伟壮观，是因为它只有八分之一在水面上。」* — 欧内斯特·海明威，《午后之死》（1932）</sub>

</div>

---

## 为什么做冰山？

AI 编程助手很擅长修你指出来的那一个 bug，但几乎不会主动告诉你：**眼前的问题往往只是冰山一角，下面压着一串结构性缺陷。**

**冰山 Skill** 把每一次「感觉哪里不对」变成动手改代码前的严谨工程审计：

- **只认实锤**：没有文件/行号、实测数据或复现证据的判断，一律标记为 `待验证假设`，并按最低成本优先证伪。
- **事前暴死反问（Pre-mortem）**：在找盲区前先问 *「假设 3 个月后这套架构把项目卡死了，最先崩在哪？」*，挖出静态检查漏掉的深层死角。
- **零面子砍范围**：自查方案有没有反向坑与过度工程，硬切为 **P0 / P1 / P2** 三档。
- **按需加载不吃上下文**：通用主干 `SKILL.md` 保持精简，4 套垂直领域死角清单放在 `references/` 按需挂载。

---

## 四步闭环

```mermaid
flowchart LR
    A["1. 挖冰山<br/>表象 → 底层根因"] --> B["2. 找盲区<br/>暴死反问与跨层扫描"]
    B --> C["3. 审视与砍范围<br/>抓反向坑与 P0 / P1 / P2"]
    C --> D["4. 锁门禁与验收<br/>自动断言与实机双验"]
    D -. "防静默回退" .-> A
```

| 阶段 | 核心目标 | 硬约束 |
|---|---|---|
| **1. 挖冰山** | 从表面症状追到结构性根因 | 无实锤证据一律标 `待验证假设` |
| **2. 找盲区** | 扫出跨层、动态与规模化陷阱 | 开头先做 3 个月 **Pre-mortem** 反问 |
| **3. 审视与砍范围** | 砍掉反向坑与过度设计 | 硬切三档：**P0**（立刻做）/ **P1**（下一波）/ **P2**（暂缓） |
| **4. 锁门禁与验收** | 防止改完又无声回退 | P0 不变量沉淀为自动断言 + 动态实机验证 |

---

## 领域透镜

主干 `SKILL.md` 与具体技术栈解耦；需要深挖某个领域时，按需加载对应清单：

| 领域 | 透镜文件 | 重点排查 |
|---|---|---|
| **游戏 / 3D / Shader** | [`references/gamedev.md`](references/gamedev.md) | 法线色彩空间/朝向（`Linear`/`sRGB`、`+Y`/`-Y`）、胖瘦像素（Mixels）、`flip_h` 法线翻转、动态闪烁、AI 高模清洗、战斗可读性 |
| **Web / 后端 / API** | [`references/web-backend.md`](references/web-backend.md) | 时区与精度漂移、竞态条件、非幂等重试、N+1 查询、缓存失效、静默吞异常 |
| **AI / LLM / Agent** | [`references/ai-agents.md`](references/ai-agents.md) | 规则腐化与否定陷阱、MCP/工具桥掉线、并行文件冲突、无证据断言、死循环与额度失控 |
| **数据 / ETL / 数仓** | [`references/data-pipeline.md`](references/data-pipeline.md) | Join 膨胀、粒度错配、迟到数据、回填重复、全表扫描、缺新鲜度校验 |

---

## 安装使用

直接克隆到 Agent 的 skills 目录（已包含 [`.claude-plugin/plugin.json`](.claude-plugin/plugin.json) 元数据）：

```bash
# 通用 Agent Skills 目录
git clone https://github.com/ExpertKT/iceberg-skill.git ~/.agents/skills/iceberg

# 或 Claude Code 目录
git clone https://github.com/ExpertKT/iceberg-skill.git ~/.claude/skills/iceberg
```

### 触发方式

在任意项目对话中直接说：
- `冰山` / `挖冰山` / `找盲区` / `审视冰山` / `审视盲区`
- 或在改代码前要求 Agent 做深度根因排查、盲区扫描与事前暴死分析。

---

## 扩展新领域

想补充 Mobile、安全、DevOps 等领域透镜，只需两步：

1. 新建 `references/<domain>.md`（建议 **≤ 25 行**，4 组短条目）。
2. 在 [`SKILL.md`](SKILL.md) 的 **Domain Lenses** 下加一行索引。

---

<div align="center">

MIT License © 2026 [ExpertKT](https://github.com/ExpertKT)

</div>
