# Market DNA｜开源 AI 市场研究与因子关系分析工具

**让 AI 用数据检验市场关系，而不是只会复述观点。**

Market DNA 是面向量化研究者、投资研究用户和 AI Agent 开发者的开源市场研究工具包，聚焦 **AI market research、市场因子分析、因子关系地图与可复现研究**。它结合原创市场地图知识库、AI Agent Skills，以及可用自有授权数据运行的关系探索工具，帮助研究者定义信号、检查同时与先后关系、隔离未来信息，并保存失败证据。

**快速定位：**知识库与 Skills 可交给兼容的 AI Agent 使用；V0.1 CLI 分析已计算的二元因子与结果；V0.2 开发候选另含 OHLCV 因子计算和浏览器工作台，仍处于冻结试用状态。它不是交易软件、预测模型或盈利承诺。

历史研究记录不等于已证实的预测能力或投资回报。请使用自己有权处理的数据。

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

## V0.2 Research Beta 试用候选（开发分支，尚非正式发行）

V0.2 开发候选已冻结，等待独立外部测试条件；它不是正式 Release，也不替代 V0.1。V0.1.0-beta.1 及其三个下载包保持不变。

**试用入口：**打开公开的 [`v0.2-dev` 源码分支](https://github.com/yizuo40-sudo/Market-DNA/tree/v0.2-dev)，或[下载该分支完整 ZIP](https://github.com/yizuo40-sudo/Market-DNA/archive/refs/heads/v0.2-dev.zip)。解压完整目录后，Windows 双击 `Start-Market-DNA.cmd`；Linux 在目录中运行 `./Start-Market-DNA.sh`。首次体验可在工作台点击“一键试用合成示例”，无需行情文件。该示例只演示软件流程，不是市场研究证据。

当前候选包括本地 OHLCV CSV 校验、30 个完整公式 Point 和 1 个部分实现 Point 的计算、同时/领先/滞后关系与选定三阶段关系链、训练与样本外时间切分、浏览器本地工作台、JSON/Markdown 报告导出及可选的追加式本地研究记录。基础使用无需 GPU、AI 模型、API 密钥或第三方 Python 包；Windows 启动器可在用户同意后下载并校验独立 Python 运行时，Linux 使用发行版 Python 3.9+。

### 真实界面预览 / 合成数据演示

下面是当前工作台运行的一键合成示例截图，展示关系网络、热力图、价格图及中英文入口。数据为程序生成的演示夹具，只证明软件流程可运行，不是市场研究结果。

![Market DNA V0.2 local workbench running the bundled synthetic-data demo](evidence/browser-stage4-demo.png)

**已知限制：**248 项中只有 30 项完整实现、Z016 部分实现，其余 217 项不支持。统计输出为探索性描述，不能证明因果、预测或盈利能力；日期分块近似和 BH q 值也不能消除非平稳、模型选择和残余相关带来的偏差。滞后按输入行而非官方交易日计算，复权口径由用户声明且不会被程序核验；工具不修正公司行动、幸存者偏差、退市或缺失交易日。尚无 A 股验证、扣除成本的策略收益验证或 AI 能力增量结论。独立干净 Windows 首次安装验收及外部环境 AI 对照实验仍待条件具备后进行。完整范围与状态见[开发状态和限制](docs/V0.2-STATUS.md)。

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


