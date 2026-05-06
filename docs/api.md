# MiMo AI Hub API Reference

## Client Initialization

### MiMoClient (Synchronous)

```python
from src import MiMoClient

# Using environment variable MIMO_API_KEY
client = MiMoClient()

# Or pass API key directly
client = MiMoClient(api_key="sk-your-key-here")

# With custom config
from src.core.config import MiMoConfig
config = MiMoConfig(default_model="mimo-v2.5-reasoning", timeout_seconds=60)
client = MiMoClient(config=config)

# Use as context manager
with MiMoClient() as client:
    response = client.chat.complete(...)
```

### AsyncMiMoClient (Asynchronous)

```python
from src import AsyncMiMoClient
import asyncio

async def main():
    async with AsyncMiMoClient() as client:
        response = await client.chat.complete(...)

asyncio.run(main())
```

## Chat Module

### Chat Completion

```python
response = client.chat.complete(
    messages=[
        {"role": "system", "content": "You are helpful."},
        {"role": "user", "content": "Hello!"}
    ],
    model="mimo-v2.5-reasoning",
    max_tokens=2048,
    temperature=0.7,
)

print(response.text)          # Response content
print(response.total_tokens)  # Token usage
print(response.model)         # Model used
```

### Streaming

```python
for chunk in client.chat.stream(
    messages=[{"role": "user", "content": "Tell me a story"}],
    model="mimo-v2.5-reasoning",
):
    print(chunk, end="")
```

### High-Level ChatAssistant

```python
from src.modules.chat import ChatAssistant, Conversation

assistant = ChatAssistant(client)
conversation = Conversation(system_prompt="You are a coding expert.")

# Multi-turn conversation
conversation.add_user_message("Write a Python decorator")
response = assistant.chat(conversation)
print(response.text)

# Add follow-up
conversation.add_user_message("Add error handling")
response = assistant.chat(conversation)

# Streaming multi-turn
for chunk in assistant.chat_stream(conversation):
    print(chunk, end="")

# Quick single-turn
answer = assistant.ask("What is MiMo?")
```

## Multimodal Module

### Image Analysis

```python
from src.modules.multimodal import ImageAnalyzer

analyzer = ImageAnalyzer(client)

# Describe image
description = analyzer.describe("https://example.com/photo.jpg")

# Ask specific question
answer = analyzer.ask_about_image("https://example.com/photo.jpg", "What color is the car?")

# OCR: extract text from image
text = analyzer.extract_text("https://example.com/document.png")
```

### Image Generation

```python
from src.modules.multimodal import ImageGenerator

generator = ImageGenerator(client)

urls = generator.generate(
    prompt="A serene mountain landscape at sunset",
    size="1024x1024",
    output_path="./output"  # Optional: save locally
)
```

## Voice Module

### Text-to-Speech

```python
from src.modules.voice import SpeechSynthesizer

tts = SpeechSynthesizer(client)

audio = tts.synthesize(
    text="Hello, welcome to MiMo!",
    voice="default",  # Options: default, female_1, male_1, etc.
    speed=1.0,
    output_path="output/hello.wav"
)
```

### Speech-to-Text

```python
from src.modules.voice import SpeechRecognizer

stt = SpeechRecognizer(client)

text = stt.transcribe("output/hello.wav")
```

## Error Handling

```python
from src.core.exceptions import (
    MiMoAuthError,
    MiMoRateLimitError,
    MiMoTimeoutError,
    MiMoAPIError,
)

try:
    response = client.chat.complete(...)
except MiMoAuthError:
    print("Check your API key")
except MiMoRateLimitError as e:
    print(f"Rate limited, retry after {e.retry_after}s")
except MiMoTimeoutError:
    print("Request timed out")
except MiMoAPIError as e:
    print(f"API error {e.status_code}: {e}")
```

## Configuration

Configuration can be set via:

1. **Environment variables** (prefix: `MIMO_`)
2. **`.env` file** in the project root
3. **Programmatically** via `MiMoConfig`

| Variable | Default | Description |
|----------|---------|-------------|
| `MIMO_API_KEY` | `""` | API authentication key |
| `MIMO_BASE_URL` | `https://platform.xiaomimimo.com/api/v1` | API base URL |
| `MIMO_DEFAULT_MODEL` | `mimo-v2.5-reasoning` | Default model |
| `MIMO_DEFAULT_MAX_TOKENS` | `4096` | Max tokens per response |
| `MIMO_DEFAULT_TEMPERATURE` | `0.7` | Generation temperature |
| `MIMO_TIMEOUT_SECONDS` | `120` | Request timeout |
| `MIMO_MAX_RETRIES` | `3` | Retry attempts |
| `MIMO_LOG_LEVEL` | `INFO` | Logging level |
