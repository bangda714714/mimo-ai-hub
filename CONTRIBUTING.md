# Contributing to MiMo AI Hub

We love contributions! Here's how you can help.

## Development Setup

```bash
# Clone the repo
git clone https://github.com/yourusername/mimo-ai-hub.git
cd mimo-ai-hub

# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install dev dependencies
pip install -r requirements.txt

# Install pre-commit hooks
pre-commit install
```

## Code Style

- **Formatter**: Black (line length: 100)
- **Linter**: Ruff
- **Type Checker**: mypy (strict mode)
- **Naming**: snake_case for functions/variables, PascalCase for classes

## Pull Request Process

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Write tests for your changes
4. Run tests: `pytest tests/ -v`
5. Run linter: `ruff check src/ tests/`
6. Run type checker: `mypy src/`
7. Commit and push
8. Open a Pull Request

## Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src/ --cov-report=term-missing

# Run specific test file
pytest tests/test_config.py -v
```

## Adding New Features

1. Discuss the feature in Issues first
2. Implement with tests
3. Add documentation
4. Add example code
5. Update CHANGELOG.md

## Code of Conduct

Be respectful, constructive, and inclusive. We're building something amazing together.
