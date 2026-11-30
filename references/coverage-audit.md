# Cost-model 覆盖审计与更新规则

文本快照访问日为 **2026-11-30（Asia/Taipei）**，失效提示阈值为 90 天。上次机器目录有 21 个供应商和 54 条文本 SKU。旧文档的 22 个供应商包含当时仅在其他参考文件中的火山方舟。

## 覆盖

| 计费面 | 数据及工具 | 本轮覆盖 |
|---|---|---|
| 按量文本 token | [目录](model_prices.json) · [估价](../scripts/model_cost.py) | **22 个供应商、129 条 SKU**。其中 104 条在 2026-11-30 至少有一种服务档的完整输入与输出价格，25 条为待核验或退役记录。火山方舟有公开文本价入库。 |
| GPU、实例及预留吞吐 | [目录](infrastructure_prices.json) · [估价](../scripts/infrastructure_cost.py) | 核验后的条目标有独立访问日。其余条目沿用原有快照日期。 |
| 方舟多模态、Agent 与 RAG | [归档](volcengine.md) · [视频估价](../scripts/video_cost.py) | 本轮核验了文本目录中的方舟款型。视频与其他多模态数值继续按各自归档日期阅读。 |
| 区域可用性 | [目录](regional_availability.json) · [验证](../scripts/regional_availability.py) | 22 个供应商。账户来源国家与云服务部署区域分别记录。快照日期为 2026-07-27。 |
| 已生效及已宣布的调价 | [调价附注](pricing_history.json) · [查询](../scripts/pricing_history.py) | 记录有官方生效日、准确调整前后价格、标题、URL 与访问日的事件。 |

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
