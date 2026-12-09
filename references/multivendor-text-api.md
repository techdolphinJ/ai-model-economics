# 多厂商文本 API · 官方来源索引

文本基线快照访问日为 **2026-11-30（Asia/Taipei）**，有效期检查为 90 天。[文本价格目录](model_prices.json)记录完整 SKU 键、币种、路由、档位、生效日期、费率及来源。运行 `python3 scripts/model_cost.py --list` 查看当前目录。

**2026-12-09 补录：**GLM-5.4、MiniMax-M4、qwen4-35b-a3b、step-5 的中国站人民币价，以及 Gemini 4 Argon 弃用说明；资料来自 J 提供的官方来源记录，本轮未独立重开。以下表格仍是基线源索引。

## 直连 API

| 供应商 / 路由 | 本轮核验重点 | 官方来源 |
|---|---|---|
| OpenAI / Direct API | GPT-6 与 GPT-5.6。长短上下文、Fast、Ultrafast、正在退出的 Flex、两种缓存写入 TTL | [API pricing](https://developers.openai.com/api/docs/pricing) |
| Anthropic / Direct API | Claude 5.5 与 Fable 5.2、Haiku 的提示长度档位、Sonnet 5 标准价 | [Pricing](https://platform.claude.com/docs/en/about-claude/pricing) · [Model IDs](https://platform.claude.com/docs/en/models/overview) |
| Google / Gemini Developer API | Gemini 4 Argon / Carbon 调价、Neon / Hydrogen、Gemini 3 Flash 系列的介绍价 | [Developer API pricing](https://aistudio.google.com/docs/pricing) |
| DeepSeek / Direct API | `deepseek-flash` 与 `deepseek-v4-pro`。独立峰谷档位与兼容调用名 | [API pricing](https://api-docs.deepseek.com/quick_start/pricing/) |
| xAI / Direct API | Grok 4.7 / 4.6 / 4.5 / 4.3。按提示长度分档、Batch 与美国区域处理 | [API pricing](https://docs.x.ai/developers/pricing) · [Release notes](https://docs.x.ai/developers/release-notes) |
| Cohere / Direct API | `command-a-03-2025`、`command-r-08-2024` | [Command A](https://docs.cohere.com/docs/command-a) · [Command R](https://docs.cohere.com/docs/command-r) |
| Mistral / Direct API | Large 4 与 Small 4 的 ID、历史别名生命周期 | [Pricing](https://docs.mistral.ai/inference/pricing) · [Model catalog](https://docs.mistral.ai/models) |
| Zhipu AI / BigModel China | GLM-5.3 系列、5.2 与 5.1 分档 | [计费文档](https://docs.bigmodel.cn/cn/guide/start/pricing) |
| MiniMax / Direct API | MiniMax-M3.1-Flash、M3 分档及优先价 | [定价概览](https://platform.minimax.cn/docs/pricing/overview) |
| Moonshot AI / Kimi API | K3.1 Pro、K3 的按量与 Batch、K2 系列生命周期 | [平台价格](https://platform.kimi.com/) · [计费与 Batch](https://platform.kimi.com/docs/pricing/chat) · [模型列表](https://platform.kimi.com/docs/models) |
| StepFun / Direct API | Step 5 Preview、3.7 Flash、3.5 Flash。旧账户的缓存费条件 | [API 定价](https://platform.stepfun.com/docs/zh/guides/pricing/details) |
| SenseTime / SenseNova API | V6.5-Pro 的当前静态费率待核验 | [模型调用计费](https://console.sensecore.cn/micro/help/docs/model-as-a-service/nova/pricing/) |

## 托管模型和网关

| 供应商 / 路由 | 本轮核验重点 | 官方来源 |
|---|---|---|
| AWS / Bedrock | DeepSeek V3.2 的美东/美西 Standard。OpenAI 促销与 Extended Access 范围 | [Bedrock pricing](https://aws.amazon.com/bedrock/pricing/) |
| Microsoft / Azure AI Foundry Global | Global Standard GPT-6、GPT-5。GPT-4.1 生命周期 | [GPT-6 pricing](https://azure.microsoft.com/en-us/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/) · [Retirement schedule](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| Google Cloud / Vertex AI Global 与 Non-global | Gemini 4 的介绍期返还与后续目录价。部署地域及吞吐档位 | [Model Garden pricing](https://cloud.google.com/model-garden/pricing) |
| Alibaba Cloud / Model Studio Global | 中国站人民币的 Global 部署价。Qwen4 Max、3.8 Max / Flash、3.5 Flash | [百炼模型价格](https://help.aliyun.com/zh/model-studio/model-pricing) |
| Baidu / Qianfan | ERNIE 5.1 分档、5.5 Flash Preview 与 hosted DeepSeek 分时费率 | [模型服务计费](https://cloud.baidu.com/doc/qianfan/s/wmh4sv6ya) |
| Tencent Cloud / TokenHub | Hy3 / Hy4，Hy4 折扣窗口及 hosted DeepSeek 规则 | [TokenHub 模型价格](https://cloud.tencent.com/document/product/1823/130055) |
| Volcengine / Ark | 豆包 2.1 系列的文本在线与 Batch 报价 | [方舟模型定价](https://docs.volcengine.com/docs/ark/model-pricing?lang=zh) · [模型列表](https://docs.volcengine.com/docs/ark/model-list?lang=zh) |
| Groq / Cloud | GPT-OSS。两条 Llama 改为联系销售 | [Supported Models](https://console.groq.com/docs/models) |
| Together / Serverless | 新目录中的 DeepSeek。旧 Llama 和 GPT-OSS 未列现价 | [Available models](https://docs.together.ai/docs/serverless/models) |
| Perplexity / Orchestrator、Sonar | Orchestrator token 价及旧 Sonar 迁移状态 | [Orchestrator Models & Pricing](https://docs.perplexity.ai/docs/orchestrator/models) · [Sonar migration](https://docs.perplexity.ai/docs/agent-api/migrate-from-sonar/overview) |

## 日期与计费档

- Google 公布 Gemini 4 Argon 与 Carbon 自 2026-12-01 起的费率。按对应接入路由和服务档位选择目录项，使用 `--as-of` 查看指定账单日期。[Developer API](https://aistudio.google.com/docs/pricing) · [Vertex AI](https://cloud.google.com/model-garden/pricing)
- OpenAI 的 GPT-5.6 Sol 直连促销截至 2026-11-30。后续公开直连费率待核验。[OpenAI API pricing](https://developers.openai.com/api/docs/pricing)
- 判断分档时按单次请求的输入或提示长度选 SKU，再把同一档位的用量加总。跨时段任务按段分别算。支持的模式由对应目录项列出。[覆盖审计](coverage-audit.md)
