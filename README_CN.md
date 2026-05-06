<div align="center">

# 🚀 MiMo AI Hub

**解锁百万亿 Token 的力量 — 小米 MiMo API 集成开发套件**

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square&logo=python)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg?style=flat-square)](LICENSE)
[![Code Style](https://img.shields.io/badge/Code%20Style-Black-000000?style=flat-square)](https://github.com/psf/black)
[![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-brightgreen?style=flat-square)](CONTRIBUTING.md)
[![Xiaomi MiMo](https://img.shields.io/badge/Powered%20by-Xiaomi%20MiMo-orange?style=flat-square)](https://mimo.xiaomi.com)

</div>

---

## 📋 项目概览

[English](README.md) | **中文**

**MiMo AI Hub** 是一个面向 **小米 MiMo API** 的全功能、生产级 Python SDK。它为小米自研大模型 V2.5 系列提供了简洁、类型安全、异步优先的编程接口。

- **🧠 推理与对话** — 多轮对话，支持流式输出
- **👁️ 多模态视觉** — 图像分析、OCR、图片生成
- **🎙️ 语音能力** — 文字转语音、语音识别
- **📚 RAG 框架** — 检索增强生成，智能文档问答
- **🛠️ 可扩展架构** — 易于集成和扩展

---

## ✨ 核心特性

| 特性 | 状态 | 描述 |
|------|------|------|
| ✅ 对话补全 | `✔️ 已完成` | 同步 + 异步 + 流式 |
| ✅ 对话管理 | `✔️ 已完成` | 多轮对话，历史自动裁剪 |
| ✅ 图像分析 | `✔️ 已完成` | 视觉理解、OCR、视觉问答 |
| ✅ 图像生成 | `✔️ 已完成` | 文生图能力 |
| ✅ 文字转语音 | `✔️ 已完成` | 多种语音风格 |
| ✅ 语音识别 | `✔️ 已完成` | 音频转文字 |
| ✅ 语音流水线 | `✔️ 已完成` | 语音 → AI → 语音 完整链路 |
| ✅ RAG 框架 | `✔️ 已完成` | 文档检索 + MiMo 推理 |
| ✅ 交互式 CLI | `✔️ 已完成` | 富文本终端界面 |
| ✅ Docker 部署 | `✔️ 已完成` | 容器化一键部署 |
| ✅ CI/CD 流水线 | `✔️ 已完成` | GitHub Actions 自动化 |
| ✅ 类型安全 | `✔️ 已完成` | 完整 mypy 严格模式 |
| ✅ 全面测试 | `✔️ 已完成` | pytest + 覆盖率报告 |
| ✅ 自定义异常 | `✔️ 已完成` | 精细化错误处理 |
| ✅ 自动重试 | `✔️ 已完成` | 指数退避重试机制 |

---

## 🎯 激励计划适配

本项目专为 **[小米 MiMo Orbit 百万亿 Token 创造者激励计划](https://100t.xiaomimimo.com/)** 设计打造：

- ✅ **深度 MiMo API 集成**：完整覆盖推理、视觉、语音三大模型
- ✅ **生产级质量**：整洁架构、全面测试、类型安全
- ✅ **多模型应用**：充分展示 MiMo V2.5 全部能力
- ✅ **真实应用场景**：对话、RAG、多模态、语音 — 实用至上
- ✅ **开源可验证**：MIT 协议，代码完全公开可审查
- ✅ **完善文档**：中英双语、API 文档、架构说明

---

## 🏗️ 架构设计

```
┌──────────────────────────────────────────────────┐
│                  你的应用程序                        │
│        (CLI · 网页 · 笔记本 · 流水线 · 等)          │
└──────────────────────┬───────────────────────────┘
                       │
┌──────────────────────▼───────────────────────────┐
│              MiMo AI Hub SDK                       │
│                                                    │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐  │
│  │  对话模块  │  │  多模态    │  │  语音模块  │  │
│  └─────┬──────┘  └─────┬──────┘  └─────┬──────┘  │
│        │               │               │           │
│  ┌─────▼───────────────▼───────────────▼─────┐    │
│  │             核心客户端层                     │    │
│  │    (MiMoClient / AsyncMiMoClient)          │    │
│  └─────────────────┬─────────────────────────┘    │
│                    │                               │
│  ┌─────────────────▼─────────────────────────┐    │
│  │          HTTP 传输层 (httpx)               │    │
│  │     重试 · 流式 · 多部件上传               │    │
│  └─────────────────┬─────────────────────────┘    │
└────────────────────┼──────────────────────────────┘
                     │
┌────────────────────▼──────────────────────────────┐
│             小米 MiMo API 平台                      │
│     https://platform.xiaomimimo.com/api/v1          │
│                                                    │
│  💬 推理模型   👁️ 视觉模型   🎵 语音模型            │
└───────────────────────────────────────────────────┘
```

---

## 🚀 快速开始

### 环境要求

- Python 3.10+
- 在 [platform.xiaomimimo.com](https://platform.xiaomimimo.com) 获取 API Key

### 安装

```bash
# 克隆仓库
git clone https://github.com/your-username/mimo-ai-hub.git
cd mimo-ai-hub

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt
pip install -e .
```

### 设置 API Key

```bash
export MIMO_API_KEY="sk-your-api-key-here"  # Linux/macOS
# 或
$env:MIMO_API_KEY = "sk-your-api-key-here"  # Windows PowerShell
```

也可以创建 `.env` 文件：
```ini
MIMO_API_KEY=sk-your-api-key-here
MIMO_DEFAULT_MODEL=mimo-v2.5-reasoning
```

### 基础用法

```python
from src import MiMoClient

client = MiMoClient()
response = client.chat.complete([
    {"role": "user", "content": "什么是小米 MiMo？"}
])
print(response.text)
```

---

## 📚 使用示例

### 💬 多轮对话 + 流式输出

```python
from src import MiMoClient
from src.modules.chat import ChatAssistant, Conversation

client = MiMoClient()
assistant = ChatAssistant(client)
conversation = Conversation(system_prompt="你是一个编程专家。")

conversation.add_user_message("用 Python 写一个二分查找函数。")
response = assistant.chat(conversation)
print(response.text)

# 流式追问
conversation.add_user_message("加上类型注解。")
for chunk in assistant.chat_stream(conversation):
    print(chunk, end="")
```

### 👁️ 图像分析

```python
from src.modules.multimodal import ImageAnalyzer

analyzer = ImageAnalyzer(client)
description = analyzer.describe("https://example.com/photo.jpg")
text = analyzer.extract_text("https://example.com/document.png")
```

### 🎙️ 语音流水线

```python
from src.modules.voice import VoiceAssistant

va = VoiceAssistant(client)
response_text, audio = va.voice_conversation(
    audio_input_path="input.wav",
    output_audio_path="response.wav",
)
```

### 📚 RAG 文档问答

```python
rag = SimpleRAG(client)
rag.add_document("doc1", "小米 MiMo V2.5 支持推理能力...")
rag.add_document("doc2", "API 访问地址为 platform.xiaomimimo.com...")
answer = rag.query("如何访问 MiMo API？")
```

---

## 🧪 运行测试

```bash
# 运行所有测试
pytest

# 带覆盖率报告
pytest --cov=src/ --cov-report=term-missing -v

# 运行指定测试文件
pytest tests/test_config.py -v
```

---

## 🐳 Docker 部署

```bash
# 构建并运行
docker-compose up

# 运行指定示例
docker-compose run mimo-ai-hub python examples/basic_chat.py

# Jupyter notebook
docker-compose up mimo-notebook
```

---

## 🗺️ 项目结构

```
mimo-ai-hub/
├── src/                     # 源代码
│   ├── core/                # 客户端、配置、异常
│   ├── modules/             # 对话、多模态、语音模块
│   └── utils/               # 工具函数
├── examples/                # 使用示例（5个演示）
├── tests/                   # 测试套件
├── docs/                    # 文档
│   └── images/              # 截图与架构图
├── scripts/                 # 安装脚本
├── .github/workflows/       # CI/CD 流水线
├── Dockerfile               # 容器配置
├── docker-compose.yml       # 多服务编排
├── README.md                # 英文文档
├── README_CN.md             # 本文档
└── LICENSE                  # MIT 协议
```

---

## 🔧 配置参考

| 环境变量 | 默认值 | 说明 |
|:---|:---|:---|
| `MIMO_API_KEY` | `""` | API 认证密钥 |
| `MIMO_BASE_URL` | `https://platform.xiaomimimo.com/api/v1` | API 地址 |
| `MIMO_DEFAULT_MODEL` | `mimo-v2.5-reasoning` | 默认模型 |
| `MIMO_DEFAULT_MAX_TOKENS` | `4096` | 最大 Token 数 |
| `MIMO_DEFAULT_TEMPERATURE` | `0.7` | 生成温度 |
| `MIMO_TIMEOUT_SECONDS` | `120` | 超时时间 |
| `MIMO_MAX_RETRIES` | `3` | 重试次数 |
| `MIMO_LOG_LEVEL` | `INFO` | 日志级别 |

---

## 🤝 贡献指南

欢迎贡献代码！请参阅 [CONTRIBUTING.md](CONTRIBUTING.md) 了解详情。

1. Fork 本仓库
2. 创建特性分支
3. 编写测试
4. 提交 Pull Request

---

## 📄 开源协议

本项目采用 MIT 协议 — 详见 [LICENSE](LICENSE) 文件。

---

## 🙏 致谢

- **小米 MiMo 团队** 打造了卓越的 V2.5 模型系列
- **MiMo Orbit 激励计划** 对开发者社区的大力支持
- 所有参与贡献的开发者与用户

---

<div align="center">

**为小米 MiMo 生态用心打造 ❤️**

[MiMo 官网](https://mimo.xiaomi.com) · [API 平台](https://platform.xiaomimimo.com) · [开发文档](https://platform.xiaomimimo.com/#/docs/welcome) · [MiMo Studio](https://aistudio.xiaomimimo.com)

</div>
