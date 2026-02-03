# 免费 AI 模型/算力服务调研（类似 OpenRouter）

> 目标：整理“类似 OpenRouter”的在线模型推理平台/聚合平台中，**可以获得免费 AI 算力/免费额度**的选项，便于产品第一体验做“免费资源发现”。
>
> 说明：免费通常意味着 **配额/限速/可用模型受限**，且政策可能随时调整；建议产品侧做“实时校验 + 免责声明”。

---

## 1) OpenRouter（基准对照）
- 定位：多模型路由/聚合，提供“免费模型/免费路由”的入口（具体免费模型随时变化）。
- 官网：https://openrouter.ai/

---

## 2) Google Gemini API（Google AI Studio）
- 免费形态：提供 **Free 档**（在部分模型上 *input/output tokens free of charge*），但会有 **模型可用性限制 + 速率/配额限制**。
- 重要说明：Free 档下“内容可能用于改进产品”；Pay-as-you-go 档则标注为不用于改进（见条款/说明）。
- 入口/定价说明：https://ai.google.dev/gemini-api/docs/pricing

### 如何获取“免费”API Key
1. 打开 Google AI Studio 的 **API Keys** 页面：
   - https://aistudio.google.com/app/apikey （文档入口也提供 Create/View Key 链接）
2. 使用 Google 账号登录并接受 ToS。
3. 若是新用户，AI Studio 可能会自动创建默认 Google Cloud Project + API Key；否则可在 **Dashboard → Projects** 里创建/导入项目，再到 **API Keys** 页面创建 key。
4. key 绑定到某个 Google Cloud Project（限额是按 *project* 维度计算，不是按 key）。

参考文档：https://ai.google.dev/gemini-api/docs/api-key

### 防止意外费用（强烈建议）
- **不要启用 Cloud Billing（保持 Free tier）**：只有在 AI Studio 中对项目点 **Set up Billing/Upgrade** 并在 Google Cloud 绑定 Billing Account 后，才会进入付费档（更高限额）。
- **避免触发付费功能**：例如“Grounding with Google Search”等在付费档会产生费用（定价页有单独计费说明）。
- **设置配额/限额与告警**：
  - 在 AI Studio 查看项目的 rate limits/usage： https://aistudio.google.com/usage?tab=rate-limit
  - 在 Google Cloud Console 可查看 Generative Language API 的 quotas（用于控制/监控）：https://console.cloud.google.com/apis/api/generativelanguage.googleapis.com/quotas
- **产品侧做硬性保护**：默认禁用高成本模型/长上下文；对单次请求设置 max output tokens；并在服务端做日级/小时级“熔断”（达到阈值直接拒绝）。

计费与升级说明：https://ai.google.dev/gemini-api/docs/billing

---

## 3) Cloudflare Workers AI
- 免费形态：每天 **10,000 Neurons 免费额度**（每日 00:00 UTC 重置）；超出后按量计费。
- 适用：适合做“轻量免费推理 + 与无服务器边缘能力结合”的体验（但要解释 Neurons 计费/折算）。
- 定价与免费额度说明：https://developers.cloudflare.com/workers-ai/platform/pricing/

---

## 4) GroqCloud（OpenAI-compatible Inference）
- 免费形态：官方明确“Get started for free”，并通过 **RPD/TPD/RPM/TPM** 等限额控制免费使用。
- 特点：接口 **OpenAI-compatible**（迁移成本低），延迟极低；免费更像“试用配额/速率限制”。
- 文档入口：https://console.groq.com/docs/overview
- 限额说明（可用于产品提示用户“今日剩余配额”）：https://console.groq.com/docs/rate-limits

---

## 5) Cerebras Cloud Inference
- 免费形态：提供 **Free 档**（上手获取 API Key），更高限额需要 Developer/Enterprise。
- 特点：主打超高速推理；适合作为“免费资源入口”的备选。
- 定价/分层说明：https://cerebras.ai/pricing

---

## 6) Hugging Face Inference Providers（聚合路由）
- 免费形态：每月赠送少量 **credits**（文档示例：Free 用户约 $0.10/月，额度可能调整）。
- 计费模式：可选择“由 HF 路由并计费/抵扣 credits”或“自带 provider key”。
- 适用：非常适合做“多家推理服务聚合发现”的产品形态（类似 OpenRouter 的聚合属性）。
- 定价说明：https://huggingface.co/docs/api-inference/pricing

---

## 7) 本地/终端 AI Coding（支持 Ollama）
> 这部分不是“免费云算力”，但对“免费资源第一体验”很重要：**本地 Ollama = 你的 Mac 就是算力**，无需绑卡，成本可控。

### Aider（终端结对编程，支持 Ollama）
- 适用：对代码库做真实改动（会生成 diff/可 git 提交）。
- 文档（Ollama）：https://aider.chat/docs/llms/ollama.html
- 最小用法：
  - `ollama pull <model>`
  - `OLLAMA_CONTEXT_LENGTH=8192 ollama serve`
  - `export OLLAMA_API_BASE=http://127.0.0.1:11434`
  - `aider --model ollama_chat/<model>`

### AIChat（通用 LLM CLI，支持多 provider 含 Ollama）
- 适用：更像“万能 LLM 终端工具”（聊天/REPL/命令助手/RAG/工具调用），也可选 Ollama 作为 provider。
- 项目：https://github.com/sigoden/aichat

### LLM + llm-ollama（极简 CLI，可脚本化）
- 适用：把本地模型当成一条可组合的命令（stdin → stdout），非常适合脚本、管道与小工具。
- LLM：https://github.com/simonw/llm
- Ollama 插件：https://github.com/simonw/llm-ollama
- 最小用法：
  - `pip install llm && llm install llm-ollama`
  - `ollama pull llama3.2:latest`
  - `llm -m llama3.2:latest 'Hello'`

### Open Interpreter（终端“让模型跑本地代码”）
- 适用：更偏通用 agent，可执行本机 Python/JS/Shell（通常会让你确认再执行）。
- 项目：https://github.com/OpenInterpreter/open-interpreter
- 说明：它通过 LiteLLM 连接 OpenAI-compatible server（可指向 Ollama/LM Studio 等）。

### Continue（IDE 插件，但也常被当“本地模型 coding 助手”）
- 适用：如果你愿意在 IDE 里用，本地 Ollama 体验很好（支持 Chat/Edit/Apply/Embeddings/Autocomplete）。
- Ollama provider 配置文档：https://docs.continue.dev/customize/model-providers/top-level/ollama

---

## 产品化建议（用于第一体验）
1. **资源卡片结构**：服务名 / 免费额度口径（每日/每月/一次性 credits）/ 限速指标（RPD/TPM 等）/ 支持模型类型（text/vision/audio/embed）/ 是否 OpenAI-compatible / 申请门槛（是否需要绑卡）/ 条款风险点。
2. **校验机制**：把“免费额度”标为“最近更新时间”，并在后台定期抓取/人工校对；同时引导用户点击官方链接确认。
3. **统一接入**：优先支持 OpenAI-compatible 的（如 Groq），其次为各家原生 SDK（Gemini、Cloudflare）。
4. **本地优先兜底**：当云端免费额度不足/不稳定时，提供“一键切换到本地 Ollama”作为可用性兜底。

---

*最后更新：2026-02-03*
