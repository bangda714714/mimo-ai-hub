<div align="center">

# 🚀 MiMo AI Hub

**Unlock the Power of 100 Trillion Tokens — Xiaomi MiMo API Integration SDK**

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square&logo=python)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg?style=flat-square)](LICENSE)
[![Code Style](https://img.shields.io/badge/Code%20Style-Black-000000?style=flat-square)](https://github.com/psf/black)
[![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-brightgreen?style=flat-square)](CONTRIBUTING.md)
[![Xiaomi MiMo](https://img.shields.io/badge/Powered%20by-Xiaomi%20MiMo-orange?style=flat-square)](https://mimo.xiaomi.com)

</div>

---

## 📋 Project Overview | 项目概览

**English** | [中文](README_CN.md)

**MiMo AI Hub** is a comprehensive, production-grade Python SDK for the **Xiaomi MiMo API** — Xiaomi's proprietary large language model (V2.5 series). It provides a clean, type-safe, async-first interface for:

- **🧠 Reasoning & Chat** — Multi-turn conversations with streaming support
- **👁️ Multimodal (Vision)** — Image analysis, OCR, and image generation
- **🎙️ Voice** — Text-to-speech synthesis and speech recognition
- **📚 RAG Framework** — Retrieval-Augmented Generation for document Q&A
- **🛠️ Extensible Architecture** — Easy to integrate and extend

---

## ✨ Key Features | 核心特性

| Feature | Status | Description |
|---------|--------|-------------|
| ✅ Chat Completion | `✔️ Done` | Sync + Async + Streaming |
| ✅ Conversation Management | `✔️ Done` | Multi-turn with history trimming |
| ✅ Image Analysis | `✔️ Done` | Vision, OCR, VQA |
| ✅ Image Generation | `✔️ Done` | Text-to-image |
| ✅ Text-to-Speech | `✔️ Done` | Multiple voices |
| ✅ Speech-to-Text | `✔️ Done` | Audio transcription |
| ✅ Voice Pipeline | `✔️ Done` | Speech → AI → Speech pipeline |
| ✅ RAG Framework | `✔️ Done` | Document retrieval + MiMo reasoning |
| ✅ Interactive CLI | `✔️ Done` | Rich terminal interface |
| ✅ Docker Support | `✔️ Done` | Containerized deployment |
| ✅ CI/CD Pipeline | `✔️ Done` | GitHub Actions automation |
| ✅ Type Safety | `✔️ Done` | Full mypy strict mode |
| ✅ Comprehensive Tests | `✔️ Done` | pytest + coverage |
| ✅ Custom Exceptions | `✔️ Done` | Granular error handling |
| ✅ Retry Logic | `✔️ Done` | Exponential backoff |

---

## 🎯 Incentive Program Fit

This project is designed specifically for the **[Xiaomi MiMo Orbit 百万亿 Token 创造者激励计划](https://100t.xiaomimimo.com/)**:

- ✅ **Deep MiMo API Integration**: Full coverage of reasoning, vision, voice models
- ✅ **Production-Grade Quality**: Clean architecture, comprehensive tests, type safety
- ✅ **Multi-Model Usage**: Demonstrates understanding of all MiMo V2.5 capabilities
- ✅ **Real-World Applications**: Chat, RAG, multimodal, voice — practical use cases
- ✅ **Open Source**: MIT licensed, community-ready
- ✅ **Extensive Documentation**: Bilingual (EN/CN), API docs, architecture guide

---

## 🏗️ Architecture

```
┌──────────────────────────────────────────────────┐
│              Your Applications                     │
│  (CLI · Web · Notebook · Pipeline · etc.)          │
└──────────────────────┬───────────────────────────┘
                       │
┌──────────────────────▼───────────────────────────┐
│              MiMo AI Hub SDK                       │
│                                                    │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐  │
│  │  Chat      │  │ Multimodal │  │  Voice     │  │
│  │  Module    │  │  Module    │  │  Module    │  │
│  └─────┬──────┘  └─────┬──────┘  └─────┬──────┘  │
│        │               │               │           │
│  ┌─────▼───────────────▼───────────────▼─────┐    │
│  │           Core Client Layer                │    │
│  │  (MiMoClient / AsyncMiMoClient)            │    │
│  └─────────────────┬─────────────────────────┘    │
│                    │                               │
│  ┌─────────────────▼─────────────────────────┐    │
│  │        HTTP Transport (httpx)              │    │
│  │  Retry · Streaming · Multipart             │    │
│  └─────────────────┬─────────────────────────┘    │
└────────────────────┼──────────────────────────────┘
                     │
┌────────────────────▼──────────────────────────────┐
│         Xiaomi MiMo API Platform                    │
│  https://platform.xiaomimimo.com/api/v1              │
│                                                    │
│  💬 Reasoning   👁️ Vision   🎵 Audio               │
└───────────────────────────────────────────────────┘
```

---

## 🚀 Quick Start | 快速开始

### Prerequisites

- Python 3.10+
- MiMo API key from [platform.xiaomimimo.com](https://platform.xiaomimimo.com)

### Installation

```bash
# Clone
git clone https://github.com/your-username/mimo-ai-hub.git
cd mimo-ai-hub

# Virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install
pip install -r requirements.txt
pip install -e .
```

### Set API Key

```bash
export MIMO_API_KEY="sk-your-api-key-here"  # Linux/macOS
# OR
$env:MIMO_API_KEY = "sk-your-api-key-here"  # Windows PowerShell
```

Or create a `.env` file:
```ini
MIMO_API_KEY=sk-your-api-key-here
MIMO_DEFAULT_MODEL=mimo-v2.5-reasoning
```

### Basic Usage

```python
from src import MiMoClient

client = MiMoClient()
response = client.chat.complete([
    {"role": "user", "content": "What is Xiaomi MiMo?"}
])
print(response.text)
```

---

## 📚 Examples | 使用示例

### 💬 Multi-Turn Chat with Streaming

```python
from src import MiMoClient
from src.modules.chat import ChatAssistant, Conversation

client = MiMoClient()
assistant = ChatAssistant(client)
conversation = Conversation(system_prompt="You are a coding expert.")

conversation.add_user_message("Write a Python function for binary search.")
response = assistant.chat(conversation)
print(response.text)

# Streaming follow-up
conversation.add_user_message("Add type hints.")
for chunk in assistant.chat_stream(conversation):
    print(chunk, end="")
```

### 👁️ Image Analysis

```python
from src.modules.multimodal import ImageAnalyzer

analyzer = ImageAnalyzer(client)
description = analyzer.describe("https://example.com/photo.jpg")
text = analyzer.extract_text("https://example.com/document.png")
```

### 🎙️ Voice Pipeline

```python
from src.modules.voice import VoiceAssistant

va = VoiceAssistant(client)
response_text, audio = va.voice_conversation(
    audio_input_path="input.wav",
    output_audio_path="response.wav",
)
```

### 📚 RAG Document Q&A

```python
from src.modules.chat import Conversation

# Build a simple RAG with MiMo
rag = SimpleRAG(client)
rag.add_document("doc1", "Xiaomi MiMo V2.5 supports reasoning...")
rag.add_document("doc2", "The API is at platform.xiaomimimo.com...")
answer = rag.query("How do I access MiMo API?")
```

---

## 🧪 Running Tests

```bash
# Run all tests
pytest

# With coverage
pytest --cov=src/ --cov-report=term-missing -v

# Specific test file
pytest tests/test_config.py -v
```

---

## 🐳 Docker Deployment

```bash
# Build and run
docker-compose up

# Run a specific example
docker-compose run mimo-ai-hub python examples/basic_chat.py

# Jupyter notebook
docker-compose up mimo-notebook
```

---

## 🗺️ Project Structure

```
mimo-ai-hub/
├── src/                     # Source code
│   ├── core/                # Client, config, exceptions
│   ├── modules/             # Chat, multimodal, voice
│   └── utils/               # Helpers
├── examples/                # Usage examples (5 demos)
├── tests/                   # Test suite
├── docs/                    # Documentation
│   └── images/              # Screenshots & diagrams
├── scripts/                 # Install scripts (sh/ps1)
├── .github/workflows/       # CI/CD pipeline
├── Dockerfile               # Container setup
├── docker-compose.yml       # Multi-service orchestration
├── README.md                # This file
├── README_CN.md             # Chinese documentation
└── LICENSE                  # MIT license
```

---

## 🔧 Configuration Reference

| Environment Variable | Default | Description |
|:---|:---|:---|
| `MIMO_API_KEY` | `""` | API authentication key |
| `MIMO_BASE_URL` | `https://platform.xiaomimimo.com/api/v1` | API endpoint |
| `MIMO_DEFAULT_MODEL` | `mimo-v2.5-reasoning` | Default model |
| `MIMO_DEFAULT_MAX_TOKENS` | `4096` | Max tokens |
| `MIMO_DEFAULT_TEMPERATURE` | `0.7` | Temperature |
| `MIMO_TIMEOUT_SECONDS` | `120` | Timeout |
| `MIMO_MAX_RETRIES` | `3` | Retry count |
| `MIMO_LOG_LEVEL` | `INFO` | Log level |

---

## 🤝 Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

1. Fork the repository
2. Create your feature branch
3. Write tests
4. Submit a Pull Request

---

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- **Xiaomi MiMo Team** for the amazing V2.5 model series
- **MiMo Orbit Incentive Program** for supporting the developer community
- All contributors and users of this project

---

<div align="center">

**Built with ❤️ for the Xiaomi MiMo Ecosystem**

[MiMo Official](https://mimo.xiaomi.com) · [API Platform](https://platform.xiaomimimo.com) · [Developer Docs](https://platform.xiaomimimo.com/#/docs/welcome) · [MiMo Studio](https://aistudio.xiaomimimo.com)

</div>
