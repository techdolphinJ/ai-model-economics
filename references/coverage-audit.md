# Cost-model 覆盖审计与更新规则

文本价格、区域可用性、基础设施及方舟多模态的基线快照访问日为 **2026-11-30（Asia/Taipei）**，失效提示阈值为 90 天。

## 覆盖

| 计费面 | 数据及工具 | 本轮覆盖 |
|---|---|---|
| 按量文本 token | [目录](model_prices.json) · [估价](../scripts/model_cost.py) | **22 个供应商、133 条 SKU**。2026-11-30 基线的 129 条保留，其中 104 条至少有一种完整输入与输出价格，25 条待核验或已退役。本轮新增 4 条有完整输入与输出价格的记录。火山方舟有公开文本价入库。 |
| GPU、实例及预留吞吐 | [目录](infrastructure_prices.json) · [估价](../scripts/infrastructure_cost.py) | 2026-11-30。逐项核验 AWS Capacity Blocks、Azure Linux PAYG、Google Cloud GPU、阿里云吞吐预留和百度算力单元。华为推理单元公开价格待核验。 |
| 方舟多模态、Agent 与 RAG | [快照](volcengine.md) · [视频估价](../scripts/video_cost.py) | 2026-11-30。覆盖 Seedance 2.5 和 2.0 的在线费率、规格、限流及官方示例，以及定价页公开的图片、3D、Agent 和知识库费率。已关停的视频型号保留空价。 |
| 区域可用性 | [目录](regional_availability.json) · [验证](../scripts/regional_availability.py) | 2026-11-30。覆盖 22 个供应商，分别记录账户来源国、服务部署区和平台分区。缺少可核验官方证据的条目列为待核验。 |
| 已生效及已宣布的调价 | [调价附注](pricing_history.json) · [查询](../scripts/pricing_history.py) | 记录有官方生效日、准确调整前后价格、标题、URL 与访问日的事件。 |

**Added 2026-12-09：**按 J 提供的官方来源记录，新增 GLM-5.4、MiniMax-M4、qwen4-35b-a3b、step-5 的现有人民币路由；保留 Argon 历史费率并标注弃用。未独立重开源页，未重核其他条目的费用。

## 有意保留的空值和适用范围

| 对象 | 核验结果 |
|---|---|
| OpenAI GPT-5.6 Sol 直连 | 促销结束后公开费率待核验，2026-12-01 起保留空值。[API 定价](https://developers.openai.com/api/docs/pricing) |
| Vertex AI Non-global Gemini 4 Argon | 12 月 1 日 Standard 表把两个输出条目都标为 Global。Non-global Standard 输出保留空值，Batch 和 Priority 按各自表核验。[Model Garden 定价](https://cloud.google.com/model-garden/pricing) |
| 旧云路由、网关和搜索模型 | 链接的公开表未提供现价，或要求与销售联系。已确认的生命周期写入 SKU，各路由的核验结果记录在相应目录项。[官方来源索引](multivendor-text-api.md) |
| 缓存读写及 Batch | 只录入明确归属该 SKU、服务档与 TTL 的价格。授权范围、缓存存储、工具调用、税费和订阅额度需按对应账单确认。 |
| Meta Llama、AI21、华为 | 网关 Llama 可按网关计费。原厂静态按量文本价与华为推理单元价尚缺可核验的公开信息。 |
| 基础设施 | Capacity Blocks 是固定长度预留。GPU 加装费用可能还需加 VM、磁盘、网络或 OS。各购买模式分别核算。[基础设施目录](infrastructure_prices.json) |

## 更新规则

1. 保留同一 SKU 的币种、官方路由、部署地、服务档、单请求分档、计量单位与来源。不同币种、直连/托管/网关、区域或购买模式分别报价。
2. 未核验的字段用 `null`，缺少合格官方证据的条目用 `pending_official_source`。缺价格的用量会使计算器停止报价。
3. 长度分档按每次请求的条件选独立 SKU。峰谷用量按官方时段分别核算。DeepSeek 直连、千帆、TokenHub 的账单时钟各见目录记录。
4. 文本目录以源页访问日期为快照。已公布的后续价格由 `scheduled_prices` 按账单日期选择。调价历史用于溯源，计算器只读取文本价格目录。
5. `preview`、`deprecated`、`temporary-price`、`retired` 和 `legacy-route` 均需明确说明生命周期。长期方案选用已核验的常规在架 SKU。
6. 地域结论来自适用的官方文档或服务条款。账户可接入的国家清单与云服务部署区域各自核验。
7. 辅助目录、方舟快照与视频工具使用同一快照日期。CI 运行五个 Python 工具并核对快照日期。
