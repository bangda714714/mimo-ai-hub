# MiMo AI Hub Usage Guide

## Quick Start

### 1. Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/mimo-ai-hub.git
cd mimo-ai-hub

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install package in editable mode
pip install -e .
```

### 2. Set API Key

```bash
# Linux/macOS
export MIMO_API_KEY="sk-your-api-key-here"

# Windows PowerShell
$env:MIMO_API_KEY = "sk-your-api-key-here"

# Windows CMD
set MIMO_API_KEY=sk-your-api-key-here
```

Or create a `.env` file:
```
MIMO_API_KEY=sk-your-api-key-here
```

### 3. Run Examples

```bash
# Basic chat
python examples/basic_chat.py

# Multimodal demo
python examples/multimodal_demo.py

# Interactive CLI
python examples/cli_demo.py
```

## Use Cases

### 1. AI-Powered Chat Application
Build a conversational AI assistant with full context management, streaming responses, and multi-turn dialogue.

### 2. Document Analysis & RAG
Combine MiMo's reasoning with retrieval-augmented generation for intelligent document Q&A systems.

### 3. Image Intelligence
Analyze images, extract text (OCR), generate visuals, and build vision-powered applications.

### 4. Voice Applications
Build voice assistants, audio transcription services, and text-to-speech applications.

### 5. CI/CD Integration
Use the SDK in automated pipelines for code review, documentation generation, and testing.

## Docker Deployment

```bash
# Build and run
docker-compose up

# Run specific service
docker-compose run mimo-ai-hub python examples/basic_chat.py

# With Jupyter notebook
docker-compose up mimo-notebook
```

## Integration with Cursor / Claude Code

MiMo AI Hub can be integrated with popular AI coding tools:

### Cursor Integration
Configure Cursor to use MiMo API endpoint as a custom provider.

### Claude Code Integration
The MiMo API is compatible with the OpenAI API format, making it easy to integrate with tools that support custom API endpoints.

## Best Practices

### 1. Token Management
- Monitor token usage via `response.total_tokens`
- Use streaming for long responses
- Set appropriate `max_tokens` limits

### 2. Error Handling
- Always wrap API calls in try/except blocks
- Implement retry logic with exponential backoff (built-in)
- Handle rate limits gracefully

### 3. Performance
- Use `AsyncMiMoClient` for concurrent requests
- Reuse client instances (connection pooling)
- Cache responses when appropriate

### 4. Security
- Never commit API keys to version control
- Use environment variables or `.env` files
- Rotate keys regularly on the MiMo platform

## Troubleshooting

| Problem | Solution |
|---------|----------|
| `MiMoAuthError` | Check API key is set correctly |
| `MiMoRateLimitError` | Implement backoff, reduce request frequency |
| `MiMoTimeoutError` | Increase timeout or reduce request complexity |
| Connection Error | Check network, verify base URL |
