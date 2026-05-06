# MiMo AI Hub Architecture

## System Overview

```
┌──────────────────────────────────────────────────────────┐
│                     User Applications                     │
│   (CLI, Web App, Notebook, CI/CD Pipeline, etc.)         │
└─────────────────────┬────────────────────────────────────┘
                      │
┌─────────────────────▼────────────────────────────────────┐
│                    MiMo AI Hub SDK                        │
│                                                          │
│  ┌──────────┐  ┌───────────┐  ┌──────────┐               │
│  │  Chat    │  │Multimodal │  │  Voice   │               │
│  │ Module   │  │  Module   │  │  Module  │               │
│  └────┬─────┘  └─────┬─────┘  └────┬─────┘               │
│       │              │             │                      │
│  ┌────▼──────────────▼─────────────▼────┐                 │
│  │          Core Client Layer           │                 │
│  │  (MiMoClient / AsyncMiMoClient)      │                 │
│  └────────────────┬─────────────────────┘                 │
│                   │                                       │
│  ┌────────────────▼─────────────────────┐                 │
│  │       HTTP Transport (httpx)         │                 │
│  │  - Sync/Async support               │                 │
│  │  - Retry with exponential backoff   │                 │
│  │  - Streaming response handling      │                 │
│  └────────────────┬─────────────────────┘                 │
└───────────────────┼───────────────────────────────────────┘
                    │
┌───────────────────▼───────────────────────────────────────┐
│              Xiaomi MiMo API Platform                      │
│         https://platform.xiaomimimo.com/api/v1              │
│                                                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │ Chat/Reason  │  │  Vision/Img │  │ Audio/Speech │     │
│  │  (V2.5)      │  │  (V2.5)     │  │  (V2.5)      │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
└──────────────────────────────────────────────────────────┘
```

## Architecture Principles

### 1. Layered Design
- **SDK Layer**: Clean, typed Python interface for developers
- **Core Layer**: HTTP transport, error handling, retry logic
- **Module Layer**: Domain-specific modules (Chat, Vision, Voice)
- **Application Layer**: Examples, CLI tools, integrations

### 2. Module Architecture

Each module follows a consistent pattern:
- **Low-level**: Direct API mapping (ChatModule, MultimodalModule, VoiceModule)
- **High-level**: Abstracted interfaces (ChatAssistant, ImageAnalyzer, VoiceAssistant)
- **Configurable**: Model selection, parameters, behavior

### 3. Key Design Decisions

| Decision | Choice | Rationale |
|----------|--------|-----------|
| HTTP Client | httpx | Async/sync support, streaming, connection pooling |
| Config | pydantic-settings | Type-safe, env/file/CLI configuration |
| Error Handling | Custom exceptions | Granular error types for robust handling |
| Type System | Strict mypy | Production-grade reliability |
| Testing | pytest + asyncio | Comprehensive test coverage |
| Logging | loguru | Structured, developer-friendly logging |

### 4. Error Handling Flow

```
Request → Timeout? → Retry (exponential backoff) → MiMoTimeoutError
        → 401? → MiMoAuthError
        → 429? → MiMoRateLimitError
        → 4xx/5xx? → MiMoAPIError
        → Success → Return response
```

### 5. Streaming Architecture

```
User → messages → MiMoClient.chat.stream()
                 → httpx.stream() → SSE events
                 → Yield content chunks
                 → Auto-assemble response
                 → Return complete text
```

## Data Flow for Voice Pipeline

```
Audio File → SpeechRecognizer → Text → ChatAssistant
                                         → Response Text → SpeechSynthesizer → Audio File
```

## Project Structure

```
mimo-ai-hub/
├── src/
│   ├── __init__.py          # Package entry point
│   ├── core/
│   │   ├── client.py        # MiMoClient & AsyncMiMoClient
│   │   ├── config.py        # MiMoConfig (pydantic-settings)
│   │   └── exceptions.py    # Custom exceptions
│   ├── modules/
│   │   ├── chat/            # Chat & conversation management
│   │   ├── multimodal/      # Image analysis & generation
│   │   └── voice/           # TTS & STT
│   └── utils/
│       └── helpers.py       # Utility functions
├── examples/                # Usage examples
├── tests/                   # Test suite
├── docs/                    # Documentation
├── scripts/                 # Installation scripts
└── .github/workflows/       # CI/CD pipeline
```
