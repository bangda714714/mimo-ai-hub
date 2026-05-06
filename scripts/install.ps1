# Install MiMo AI Hub on Windows
# Usage: .\scripts\install.ps1

Write-Host "🚀 Installing MiMo AI Hub..." -ForegroundColor Cyan

# Check Python version
$pythonVersion = python --version 2>&1
if (-not $pythonVersion) {
    Write-Host "❌ Python is not installed. Please install Python 3.10+ from python.org" -ForegroundColor Red
    exit 1
}

Write-Host "✓ $pythonVersion detected" -ForegroundColor Green

# Create virtual environment
$venvDir = "venv"
if (-not (Test-Path $venvDir)) {
    Write-Host "📦 Creating virtual environment..." -ForegroundColor Yellow
    python -m venv $venvDir
}

# Activate and install
Write-Host "📥 Installing dependencies..." -ForegroundColor Yellow
& "$venvDir\Scripts\pip.exe" install --upgrade pip
& "$venvDir\Scripts\pip.exe" install -r requirements.txt

Write-Host ""
Write-Host "✅ MiMo AI Hub installed successfully!" -ForegroundColor Green
Write-Host ""
Write-Host "   Next steps:" -ForegroundColor Cyan
Write-Host "   1. Set your API key:" -ForegroundColor White
Write-Host "      `$env:MIMO_API_KEY = 'your-api-key'" -ForegroundColor Gray
Write-Host ""
Write-Host "   2. Run an example:" -ForegroundColor White
Write-Host "      .\venv\Scripts\activate" -ForegroundColor Gray
Write-Host "      python examples/basic_chat.py" -ForegroundColor Gray
Write-Host ""
