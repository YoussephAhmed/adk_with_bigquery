#!/bin/bash
# Quick setup script for Google ADK and BigQuery integration

echo "=========================================="
echo "Google ADK + BigQuery Setup Script"
echo "=========================================="
echo ""

# Check Python version
echo "[1/5] Checking Python version..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "Python version: $python_version"

# Create virtual environment
echo ""
echo "[2/5] Creating virtual environment..."
python3 -m venv .venv

# Activate virtual environment
echo ""
echo "[3/5] Activating virtual environment..."
source .venv/bin/activate

# Install dependencies
echo ""
echo "[4/5] Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Check credentials
echo ""
echo "[5/5] Checking GCP credentials..."
if [ -z "$GOOGLE_APPLICATION_CREDENTIALS" ]; then
    echo "⚠️  WARNING: GOOGLE_APPLICATION_CREDENTIALS environment variable is not set"
    echo "   Please set it to point to your service account JSON key file:"
    echo "   export GOOGLE_APPLICATION_CREDENTIALS=\"/path/to/key.json\""
else
    if [ -f "$GOOGLE_APPLICATION_CREDENTIALS" ]; then
        echo "✓ Credentials file found: $GOOGLE_APPLICATION_CREDENTIALS"
    else
        echo "⚠️  WARNING: Credentials file not found: $GOOGLE_APPLICATION_CREDENTIALS"
    fi
fi

echo ""
echo "=========================================="
echo "Setup complete!"
echo "=========================================="
echo ""
echo "Next steps:"
echo "1. Activate the virtual environment: source .venv/bin/activate"
echo "2. Copy .env.example to .env and fill in your values"
echo "3. Set GOOGLE_APPLICATION_CREDENTIALS if not already set"
echo "4. Run: python3 adk_bigquery_example.py"
echo ""

