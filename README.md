# Market DNA

**让 AI 学会研究市场，而不是背诵结论。**

Market DNA 把原创的市场多维地图研究方法整理为开放知识文件与可执行 Skill：从定义一个可观测 Point，到检验它与其他信号的关系，再到冻结假说、隔离未来信息、记录失败与逐日学习。

它不是股票软件、交易模型或盈利承诺。历史研究记录不是已证实的预测能力或投资回报。

## 项目内容

- [知识库总览](knowledge/README.md)：地图理论、条件概率、信息增量、信号关系、知识状态和研究防火墙。
- [248 项 Point Registry](knowledge/point-registry-248.csv)：覆盖 45 个因子分类，从现有研究资产复制并校验，定义状态与证据字段原样保留。
- [关系地图数据状态](knowledge/relationship-map-status.json)：说明已核实的记录规模、关系分类和未解决的再分发权。原始 4,242 行实证关系记录不随此候选包发布。
- 六个独立 Skill，位于 [`skills/`](skills/)：市场地图、因子定义、关系与独立性、机会链、样本外验证、逐日学习。
- [可运行的关系探索 CLI](tools/market_dna.py)：开发者可用自己的合法 CSV，计算两个已定义二元因子和二元结果的条件发生率；按时点筛除晚到特征和跨切分标签。需要 Python 3.9+，不需要第三方 Python 包、模型或 API 密钥。
- [CLI 快速开始](docs/QUICKSTART.md) · [开发路线图](docs/ROADMAP.md) · [合成测试与平台状态](evidence/starter-tool-validation.md)。
- [双语使用说明](guides/USAGE.md)及[研究数据格式](knowledge/evidence-schema.json)。
- [权属与许可证登记](rights/ASSET_REGISTER.csv)。

## 六个 Skill

| Skill | 用途 |
|---|---|
| `market-mapping` | 从 Reality 与 Fact 建立带时间戳的 Point、Line、Plane、3D 与时序地图 |
| `factor-discovery` | 发现并冻结候选因子的语义、公式、输入和可用时间 |
| `relationship-analysis` | 检验同时、先后与路径关系，并区分条件关联、冗余和增量信息 |
| `opportunity-failure` | 从机会发现追踪到可执行入场、退出及失效条件 |
| `oos-validation` | 冻结假说和评分规则，执行严格的样本外验证 |
| `daily-learning` | 每日先评分昨日、再解释今日；积累正知识、负知识与可迁移知识 |

每个 Skill 都包含中英文任务说明、输入要求、操作步骤、输出模板、边界和合成示例。它们指导研究流程，不替代数据源许可、统计检验或投资判断。

## 让自己的数据跑起来

完整包包含一个标准库 Python CLI。它分析用户已计算好的两个二元因子和一个二元结果，不会上传或下载行情数据，也不会自动从 OHLCV 生成因子。

```text
python tools/market_dna.py selftest
python tools/market_dna.py demo demo.csv
python tools/market_dna.py analyze demo.csv --split 2025-01-07T00:00:00Z --evaluation 2025-01-13T00:00:00Z --output report.json
```

CLI 需要 Python 3.9+，不需要模型、API 密钥或第三方 Python 包。当前 Linux 合成测试通过记录已提供，Windows 尚未实测；这是描述性关系探索起点，不支持连续因子、批量全地图、时序传导链、显著性检验、因果推断或交易回测。小样本分组不输出发生率。字段格式与限制见[快速开始](docs/QUICKSTART.md)及[验证记录](evidence/starter-tool-validation.md)。

## V0.2 开发分支：从 OHLCV 到关系图

V0.2 正在独立分支 [`v0.2-dev`](https://github.com/yizuo40-sudo/Market-DNA/tree/v0.2-dev) 建设，V0.1 Beta 和发行标签保持不变。当前开发分支增加了本地 OHLCV 校验、按原始公式白名单计算 Point、训练/样本外时间切分、同时与领先关系、三段事件链、浏览器本地界面和追加式研究日志。无需 API、GPU 或第三方 Python 依赖。

### 真实界面预览 / 合成数据演示

下面是当前工作台运行的一键合成示例截图，展示关系网络、热力图、价格图及中英文入口。数据为程序生成的演示夹具，只证明软件流程可运行，不是市场研究结果。

![Market DNA V0.2 local workbench running the bundled synthetic-data demo](evidence/browser-stage4-demo.png)

当前仅 30 个 Point 标为完整实现，Z016 标为部分实现，另有 217 项暂不支持。可直接查看[完整 248 项支持状态与定义清单](knowledge/factor-support-v0.2.json)，也可用 `python -m market_dna catalog --output factor-support.json` 重新生成。支持计算的范围和公式版本见[开发状态与运行指南](docs/V0.2-STATUS.md)。样本充足时会提供日期分块聚类近似和 BH q 值，但仍属探索性统计。我们在本地完成了一次受非商业许可约束的 BTC/ETH 现货关系研究；它不代表A股或其他市场验证，也未证明交易价值。AI 四组对照及成本后收益实验尚未完成，不作盈利结论。

Windows 首次启动：完整解压 ZIP，双击 `Start-Market-DNA.cmd`。如果找不到 Python 3.9+，启动器会询问用户是否下载 python.org 官方 Python 3.14.10 x64 embeddable runtime（约 12 MB），校验固定 SHA-256 后放入应用目录；不修改系统 PATH 或 Python 注册表。启动器检测本机服务后打开浏览器；研究记录写入 `user-data/`，不会进入源码。

Linux 首次启动：在仓库根目录运行 `./Start-Market-DNA.sh`。Linux 继续复用发行版提供的 Python 3.9+；缺少 Python 时，按发行版官方方式安装后重试。两个平台都不需要 GPU、付费 AI、API 密钥或第三方 Python 包。详见[中英文 V0.2 使用指南](docs/QUICKSTART-V0.2.md)。

首次体验时，打开工作台后点“一键试用合成示例”，无需行情文件即可跑完整流程；“下载 CSV 模板”可帮助准备自己的数据。常见 CSV 格式错误会给出双语修复提示。结果可导出为 JSON 或可读 Markdown。图表提示解释价格线、因子触发点及输入行滞后的含义。合成示例只验证软件路径，不代表真实市场证据。

手动启动（适用于已有 Python 的开发者）：

```text
python -m market_dna workbench --store ./market-dna-learning.jsonl
```

手动启动后，浏览器打开 `http://127.0.0.1:8765/`，导入授权的日线 CSV。工作台只监听本机回环地址，CSV 在本机处理。Windows 自动运行入口仅针对 x64；使用合成数据的浏览器全流程已经实测，但尚未在独立干净 Windows 系统镜像上完成安装验收。

## 下载

公开测试版本：[`v0.1.0-beta.1`](https://github.com/yizuo40-sudo/Market-DNA/releases/tag/v0.1.0-beta.1)。选择适合自己的内容：

| 下载包 | 内容 |
|---|---|
| [Market-DNA-Knowledge.zip](https://github.com/yizuo40-sudo/Market-DNA/releases/download/v0.1.0-beta.1/Market-DNA-Knowledge.zip) | 知识文档与 248 项 Point Registry |
| [Market-DNA-Skills.zip](https://github.com/yizuo40-sudo/Market-DNA/releases/download/v0.1.0-beta.1/Market-DNA-Skills.zip) | 双语 Skills、知识参考和关系探索 CLI |
| [Market-DNA-Complete.zip](https://github.com/yizuo40-sudo/Market-DNA/releases/download/v0.1.0-beta.1/Market-DNA-Complete.zip) | 完整源码、知识库、Skills、CLI、指南和验证资料 |

上述安装包只包含知识与软件文件，不包含行情数据或 4,242 条历史关系明细。下载后解压即可阅读；运行 CLI 需要 Python 3.9+。请先查看[快速开始](docs/QUICKSTART.md)及每个包内的许可证范围说明。

## 快速使用

### 普通 AI 对话产品

上传 `knowledge/` 中经许可可分享的知识文件，并在 `guides/USAGE.md` 复制研究提示词。若需执行某项任务，再上传对应的 `skills/<name>/SKILL.md`。对话式 AI 不需要运行 CLI。

### 支持 Agent Skills 的 Agent

将单个 `skills/<name>/` 目录安装到该 Agent 文档指定的 Skills 目录。若 Agent 环境获准执行本地命令，可使用完整包中的 CLI 计算描述性关系；Skills 本身不自动获得文件或命令权限，也没有内建 Agent 记忆服务。不同 Agent 的发现路径和元数据规则可能不同，按其官方说明配置。

### 开发者

读取 CSV、JSON、Markdown；保留 `asof`、定义版本、证据状态、来源和禁用未来数据等元数据。使用 CLI 前先看[快速开始](docs/QUICKSTART.md)：当前版本分析用户预先计算的二元因子，不会从原始行情自动生成因子。不要把未核验的来源状态提升为已验证。

## 研究资产与限制

现有 Point Registry 文件包含 248 条记录和 248 个唯一 Point。关系地图资产包含 4,242 条历史记录、102 组 Point 对、14 个 Target；其来源说明标记为 2023–2025 历史探索及 `PIT_PARTIAL`。在底层行情数据及衍生记录的再分发权得到核实前，本候选不包含关系明细、统计值、股票记录或原始聊天记忆。详见 [关系数据状态](knowledge/relationship-map-status.json)。

所有历史结果保留其原证据等级。`UNPROVEN`、`UNTESTED`、样本范围有限及 `PIT_PARTIAL` 不得被改写成经过验证的结论。不得用未来信息回填过去，也不得把预测信息等同于成本后可兑现收益。

## Beta 与许可证

目标版本：`v0.1.0-beta.1`。本项目采用分层许可：Skill 与软件代码使用 Apache-2.0；原创研究文档与 248 项 Point Registry 使用 CC BY 4.0。归属及范围见 [`LICENSE-SCOPE.md`](LICENSE-SCOPE.md) 与 [`ATTRIBUTION.md`](ATTRIBUTION.md)。Point Registry 中保留的 `source_ids` 映射表暂未随研究资产找到，字段原样保留并在文档中注明。

4,242 条实证关系记录及底层行情数据因再分发权尚未核实，继续排除在公开版本外。

本版本不包含行情数据供应商文件、4,242 条实证关系行、私人聊天、账户与交易记录、个人记忆、凭据、模型或代码运行环境。

## English

**Teach AI how to research markets—not to repeat conclusions.**

Market DNA turns an original multidimensional market-mapping research method into open knowledge files and task-oriented Skills. It guides an agent from time-stamped observations to relationship tests, frozen hypotheses, out-of-sample validation, failure records, and daily learning.

This is not trading software, a proven forecasting model, or a promise of profit. Historical research does not establish predictive skill or investment returns.

See the [knowledge index](knowledge/README.md), [bilingual usage guide](guides/USAGE.md), and six Skills under [`skills/`](skills/). The Point Registry contains 248 rows; its `source_ids` remain unresolved in the candidate. The source relationship map contains 4,242 historical rows, but its empirical details are withheld until the underlying data's redistribution rights are verified. Skills/software code use Apache-2.0; original research documents and the Point Registry use CC BY 4.0. The 4,242 empirical relationship rows and underlying market data remain excluded pending provider-rights review.


