# 火山引擎方舟 · 模型定价速查

```yaml
vendor: 火山引擎方舟
snapshot_date: 2026-11-30
source_pricing: https://ark.volcengine.com/region:cn-beijing/docs/model-pricing
source_models: https://docs.volcengine.com/docs/ark/model-list?lang=zh
source_lifecycle: https://ark.volcengine.com/region:cn-beijing/docs/model-deprecation-notice.md
page_updated: 2026-11-28
currency: CNY
stale_after_days: 90
```

访问日为 **2026-11-30（Asia/Taipei）**。控制台定价页显示更新于 2026-11-28，公开文档定价页显示更新于 2026-11-26，模型列表显示更新于 2026-11-27。超过快照有效期后，正式报价前须重新核验。 [控制台定价](https://ark.volcengine.com/region:cn-beijing/docs/model-pricing) · [公开定价文档](https://docs.volcengine.com/docs/ark/model-pricing?lang=zh) · [模型列表](https://docs.volcengine.com/docs/ark/model-list?lang=zh)

## 1. 大语言模型

豆包 2.1 和方舟其他已核验的文本模型价格及调用 ID 见[文本价格目录](model_prices.json)。常规在线、低优、吞吐保障和批量推理按对应 SKU 和计费档分别核算。缓存写入、存储、工具和订阅套餐是独立计费项。 [方舟定价](https://ark.volcengine.com/region:cn-beijing/docs/model-pricing)

## 2. 视频生成

### 在线推理单价

单位为 CNY / 百万 token。按输出分辨率及输入是否包含视频选档。 [方舟视频定价](https://docs.volcengine.com/docs/ark/model-pricing?lang=zh)

| 型号 | 输出分辨率 | 无输入视频 | 有输入视频 |
|---|---|---:|---:|
| Seedance 2.5 | 480p / 720p | 70.00 | 42.00 |
| Seedance 2.5 | 1080p | 77.00 | 46.00 |
| Seedance 2.5 | 4K | 31.00 | 19.00 |
| Seedance 2.5 flash | 480p / 720p | 46.00 | 28.00 |
| Seedance 2.0 | 480p / 720p | 46.00 | 28.00 |
| Seedance 2.0 | 1080p | 51.00 | 31.00 |
| Seedance 2.0 | 4K | 26.00 | 16.00 |
| Seedance 2.0 fast | 480p / 720p | 37.00 | 22.00 |
| Seedance 2.0 mini | 480p / 720p | 23.00 | 14.00 |

### 成本公式

```text
token 用量 = (输入视频时长 + 输出视频时长) × 输出宽 × 输出高 × 输出帧率 / 1024
视频费用（CNY）= token 单价（CNY / 百万 token）× token 用量 / 1,000,000
```

Seedance 2.5 和 2.0 系列以 24 fps 输出。含输入视频时，官方最低计费 token 用量可能高于公式估算，实际用量以 API 返回的 `usage.completion_tokens` 为准。Seedance 2.5 Draft 和成片是分别计费的两步任务。仅成功生成的视频收费。版权 IP 附加费按具体授权计费，公开表未列通用费率（`pending_official_source`）。 [模型列表](https://docs.volcengine.com/docs/ark/model-list?lang=zh) · [方舟视频定价](https://docs.volcengine.com/docs/ark/model-pricing?lang=zh) · [开通、使用与退订](https://docs.volcengine.com/docs/ark/seedance-model-activation-usage-and-refund?lang=zh)

### 官方示例

以下为 16:9、5 秒、无输入视频的官方示例（CNY / 条）。估价工具采用 854 × 480 估算 480p。该口径下 Seedance 2.5 系列与官方示例吻合，Seedance 2.0 系列的官方 480p 示例高约 4–5%。 [方舟视频定价](https://docs.volcengine.com/docs/ark/model-pricing?lang=zh)

| 型号 | 480p | 720p | 1080p | 4K |
|---|---:|---:|---:|---:|
| Seedance 2.5 | 3.36 | 7.56 | 18.71 | 30.13 |
| Seedance 2.5 flash | 2.21 | 4.97 | 不支持 | 不支持 |
| Seedance 2.0 | 2.31 | 4.97 | 12.39 | 25.27 |
| Seedance 2.0 fast | 1.86 | 4.00 | 不支持 | 不支持 |
| Seedance 2.0 mini | 1.16 | 2.48 | 不支持 | 不支持 |

### 规格与在线限流

企业和个人账户分别列出 RPM 与并发上限。实际可用额度受账户、调用方式和平台负载影响。 [模型列表](https://docs.volcengine.com/docs/ark/model-list?lang=zh)

| 计价工具参数 | API 模型 ID | 输出时长 | 企业 RPM / 并发 | 个人 RPM / 并发 |
|---|---|---|---|---|
| `seedance-2.5` | `doubao-seedance-2-5-260628` | 4–30 秒 | 600 / 10 | 180 / 3 |
| `seedance-2.5-flash` | `doubao-seedance-2-5-flash-261115` | 4–30 秒 | 600 / 10 | 180 / 3 |
| `seedance-2.0` | `doubao-seedance-2-0-260128` | 4–15 秒 | 600 / 10 | 180 / 3 |
| `seedance-2.0-fast` | `doubao-seedance-2-0-fast-260128` | 4–15 秒 | 600 / 10 | 180 / 3 |
| `seedance-2.0-mini` | `doubao-seedance-2-0-mini-260615` | 4–15 秒 | 600 / 10 | 180 / 3 |
| Seedance 2.5 / 2.0 的 4K 档 | 同上对应型号 | 同上对应型号 | 15 / 1 | 15 / 1 |

### 已关停型号

旧型号的现行价格为 `null`（`pending_official_source`）。下线公告建议迁移到 `doubao-seedance-2-0-mini-260615`。 [官方下线公告](https://ark.volcengine.com/region:cn-beijing/docs/model-deprecation-notice.md)

| 型号 | API 模型 ID | 关停时间（UTC+8） |
|---|---|---|
| Seedance 1.5 pro | `doubao-seedance-1-5-pro-251215` | 2026-09-21 14:00 |
| Seedance 1.0 pro | `doubao-seedance-1-0-pro-250528` | 2026-11-24 14:00 |
| Seedance 1.0 pro fast | `doubao-seedance-1-0-pro-fast-251015` | 2026-11-24 14:00 |

## 3. 图片、3D 与向量化

设 P 为单张输出图像像素数。单价均为 CNY。 [图片、3D 及向量模型定价](https://docs.volcengine.com/docs/ark/model-pricing?lang=zh)

| 模型 | 计费面 | 单价 |
|---|---|---|
| Seedream 5.5 | 输入图 / 张 | 0.05 |
| Seedream 5.5 | 输出图 / 张 | P ≤ 2.61M 为 0.13，2.61M < P ≤ 4.63M 为 0.23，4.63M < P ≤ 8.30M 为 0.52 |
| Seedream 5.0 pro | 每次调用的输入图 | 首张免费，第 2 张起 0.02 / 张 |
| Seedream 5.0 pro | 普通输出图 / 张 | P ≤ 2.61M 为 0.30，P > 2.61M 为 0.60 |
| Seedream 5.0 pro | 图层拆分输出 / 张 | 0.30 |
| Seedream 5.0 flash | 输出图 / 张 | 0.12，输入图免费 |
| Seedream 4.0 | 输出图 / 张 | 0.20，输入图免费 |
| Doubao Seed3D 2.0 | 带纹理和 PBR 的模型 / 次 | 2.40 |
| Hyper3D Gen2 | 白模、纹理或 PBR 模型 / 次 | 1.80 |
| Hitem3D 2.0 | 标准白模 / 标准纹理 / 高精白模 / 高精纹理，每次 | 5.80 / 10.15 / 8.70 / 13.05 |
| Doubao Embedding Vision | 文本 / 图片，每百万 token | 0.70 / 1.80 |

## 4. Managed Agents、工具和知识库

各服务按独立计量单位收费。Managed Agents 调用模型的费用按绑定模型与调用规格计，Seedance Managed Agent 将图片和视频费用计入模型调用费。 [Agent、插件与知识库定价](https://docs.volcengine.com/docs/ark/model-pricing?lang=zh)

| 服务 | 计价 |
|---|---|
| Managed Agents Session 运行时 | 0.50 CNY / 小时，按运行秒数计 |
| Managed Agents `web_search` | 0.02 CNY / 次 |
| Managed Agents `web_fetch` | 限时免费 |
| Seedance Managed Agent `general_search`、`visual_search` | 各 0.02 CNY / 次 |
| Seedance Managed Agent `compose_video` | 限时免费 |
| 联网资源、头条资源、天气资源 | 分别为 4、6、4 CNY / 千次 |
| 豆包助手日常沟通、深度沟通、联网搜索 | 分别为 0.10、0.20、0.20 CNY / 次 |
| 旗舰版知识库算力 | 0.45 CNY / CU·小时 |
| 旗舰版知识库离线存储 | 0.0015 CNY / GB·小时 |
| 标准版知识库算力 | 0.0416 CNY / 知识库·小时 |
| 通用知识库文本向量、重排 | 各 0.50 CNY / 百万 token |

## 5. 精调和订阅

精调训练、精调后推理和模型单元是独立计费项。方舟 A/B/C/D 型训练算力后付费分别为 25 / 15 / 10 / 20 CNY 每小时。按 token 精调及精调后推理按官方表中的基础模型与配置核对。 [精调及模型单元定价](https://docs.volcengine.com/docs/ark/model-pricing?lang=zh)

个人版 Coding Plan 的 Lite / Pro 月费为 40 / 200 CNY，季费为 120 / 600 CNY。个人版 Agent Plan 的 Small / Medium / Large / Max 月费为 40 / 200 / 500 / 1000 CNY。套餐覆盖范围和额度按对应的订阅条款核对。 [个人版套餐定价](https://docs.volcengine.com/docs/ark/model-pricing?lang=zh)

## 6. 仍待核验

通用账户级配额、账号专属 3D 免费额度、版权 IP 单价和未列出的配置为 `pending_official_source`。文本、图像、3D 与向量化的模型级限制按官方模型列表查询。对长期方案，先检查具体模型 ID 的下线计划与长期支持条款。 [模型列表](https://docs.volcengine.com/docs/ark/model-list?lang=zh) · [下线公告](https://ark.volcengine.com/region:cn-beijing/docs/model-deprecation-notice.md)
