# Market DNA 使用说明 / User Guide

## 中文：三种使用入口

### 普通 GPT 等对话式 AI

1. 先阅读仓库根目录许可状态及 `rights/ASSET_REGISTER.csv`；未确认许可的材料不要公开上传到第三方服务。
2. 上传 `knowledge/README.md`、`knowledge/evidence-schema.json`、所需的知识专题文件，以及对应 `skills/<name>/SKILL.md`。
3. 说明研究范围、时间截止点、获准数据源、目标/期限、已有定义版本和任务类型。
4. 要求 AI 按 Skill 的输出规范返回，并明确标注 `UNKNOWN`、`WAITING_DATA`、`UNTESTED`、证据边界与来源权利状态。
5. 不上传私人对话、账户/交易记录、凭据或未经许可的行情文件。

可复制提示词：

> 按 Market DNA 的 `<skill-name>` Skill 执行。仅使用我提供且有权使用的数据。先记录 as-of 时间、各字段可用时间和来源许可；不要用未来数据、补造缺失记录或将相关性称为因果。保留 Point/Claim 版本、负知识和 UNKNOWN。按 Skill 输出结构交付，并逐条说明证据等级和失败边界。若输入不足，请列出阻塞项，不要猜测。

### Hermes 等 Agent

把所需 Skill 文件夹安装到 Agent 实际支持的 Skills 路径，并遵循该 Agent 自身的发现规则。不要假设所有 Agent 的 frontmatter、目录命名或自动加载机制完全相同。可先只安装一个 Skill，并用 `evals/` 的合成案例确认其是否被识别。

### 开发者

读取 CSV、JSON 和 Markdown。保留 `point_id`、`definition_version`、`asof`、availability cutoff、证据状态及数据权利字段。将来源 ID 解析到受许可的私有数据目录；不得把数据导入开放仓库。按自身系统做 schema validation 和 immutable lineage。

## English: three ways to use it

### Chat-based AI

Upload the knowledge index, evidence schema, only the topic files you are authorized to share, and the relevant `SKILL.md`. State the as-of cutoff, permitted sources, target/horizon, existing versions, and task type. Require explicit `UNKNOWN`, `WAITING_DATA`, `UNTESTED`, evidence limits, and rights status. Do not upload private conversations, account/trade records, credentials, or unlicensed market data.

Prompt template:

> Follow the Market DNA `<skill-name>` Skill. Use only data I am authorized to use. Record the as-of time, each field's availability time, and source/license status first. Do not use future data, invent missing records, or call association causation. Preserve Point/Claim versions, negative knowledge, and UNKNOWN. Return the Skill's required structure with evidence level and failure boundaries. If inputs are insufficient, list blockers instead of guessing.

### Hermes or another Agent

Install the selected Skill folder using that Agent's documented Skills path and discovery convention. Agent platforms may use different metadata and auto-loading rules. Verify recognition with the synthetic example before using private or licensed data.

### Developers

Parse the CSV, JSON, and Markdown files while preserving IDs, versions, timestamps, evidence states, and data-rights fields. Resolve source IDs only inside licensed private storage. Validate schemas and maintain immutable lineage in your own system.

## Evidence labels

`UNTESTED` is not a negative result. `EXPLORATORY` is not out-of-sample evidence. `OOS_PASSED_BOUNDED` applies only to its stated population and period. `UNKNOWN`, `WAITING_DATA`, and `ABSTAIN` are valid outputs. None implies an expected profit.
