#!/usr/bin/env bash
#
# Install MiMo AI Hub
#
# Usage:
#   curl -fsSL https://raw.githubusercontent.com/yourusername/mimo-ai-hub/main/scripts/install.sh | bash
#

set -euo pipefail

echo "🚀 Installing MiMo AI Hub..."

# Check Python version
PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
PYTHON_MAJOR=$(echo "$PYTHON_VERSION" | cut -d. -f1)
PYTHON_MINOR=$(echo "$PYTHON_VERSION" | cut -d. -f2)

if [ "$PYTHON_MAJOR" -lt 3 ] || { [ "$PYTHON_MAJOR" -eq 3 ] && [ "$PYTHON_MINOR" -lt 10 ]; }; then
    echo "❌ Python 3.10+ is required. Found: $PYTHON_VERSION"
    exit 1
fi

echo "✓ Python $PYTHON_VERSION detected"

# Create virtual environment
VENV_DIR="venv"
if [ ! -d "$VENV_DIR" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv "$VENV_DIR"
fi

# Activate and install
source "$VENV_DIR/bin/activate"
echo "📥 Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

echo ""
echo "✅ MiMo AI Hub installed successfully!"
echo ""
echo "   Next steps:"
echo "   1. Set your API key:"
echo "      export MIMO_API_KEY='your-api-key'"
echo ""
echo "   2. Run an example:"
echo "      cd mimo-ai-hub"
echo "      source venv/bin/activate"
echo "      python examples/basic_chat.py"
echo ""
echo "   3. Or install as editable package:"
echo "      pip install -e ."
echo ""
