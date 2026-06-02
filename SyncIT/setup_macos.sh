#!/bin/bash

# Sync IT macOS Setup Script for Apple Silicon (M1/M2/M3)

echo "🍎 Sync IT macOS Setup for Apple Silicon"
echo "========================================="

# Check if we're on macOS and Apple Silicon
if [[ "$OSTYPE" != "darwin"* ]]; then
    echo "❌ This script is designed for macOS only"
    exit 1
fi

ARCH=$(uname -m)
if [[ "$ARCH" != "arm64" ]]; then
    echo "⚠️  Warning: This script is optimized for Apple Silicon"
fi

# Use Python 3.11 for better compatibility
PYTHON_CMD="/opt/homebrew/bin/python3.11"

if [ ! -f "$PYTHON_CMD" ]; then
    echo "❌ Python 3.11 not found at $PYTHON_CMD"
    echo "   Install Python 3.11 with: brew install python@3.11"
    exit 1
fi

echo "🐍 Using Python: $PYTHON_CMD"
$PYTHON_CMD --version

# Clean start
echo "🧹 Cleaning previous installation..."
rm -rf syncit_env

echo "📦 Creating virtual environment with Python 3.11..."
$PYTHON_CMD -m venv syncit_env

echo "🔄 Activating virtual environment..."
source syncit_env/bin/activate

echo "⬆️  Upgrading pip..."
pip install --upgrade pip

echo "🔥 Installing PyTorch with Apple Silicon (MPS) support..."
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu

echo "📚 Installing core ML dependencies..."
pip install diffusers transformers accelerate huggingface-hub

echo "🛠️ Installing utilities..."
pip install einops omegaconf numpy==1.26.4 packaging pyyaml

echo "👁️ Installing computer vision packages..."
pip install opencv-python kornia lpips

echo "🎵 Installing audio processing packages..."
pip install librosa soundfile python_speech_features

echo "📽️ Installing video processing packages..."
pip install imageio imageio-ffmpeg ffmpeg-python scenedetect

echo "🌐 Installing web interface..."
pip install gradio

echo "🔧 Installing additional packages..."
pip install mediapipe insightface onnxruntime

echo "⚡ Installing optimization packages..."
pip install DeepCache

echo "📁 Creating necessary directories..."
mkdir -p checkpoints/whisper
mkdir -p checkpoints/auxiliary/models
mkdir -p temp

echo "🧪 Testing PyTorch MPS support..."
python3 -c "
import torch
print(f'PyTorch version: {torch.__version__}')
print(f'MPS available: {torch.backends.mps.is_available()}')
if torch.backends.mps.is_available():
    print('✅ Apple Silicon GPU acceleration is ready!')
    x = torch.randn(3, 3).to('mps')
    y = torch.randn(3, 3).to('mps')
    z = x @ y
    print(f'✅ MPS tensor operations working (result shape: {z.shape})')
else:
    print('⚠️  MPS not available, will use CPU')
"

echo ""
echo "🎉 Setup completed!"
echo ""
echo "To run the application:"
echo "1. Activate the environment: source syncit_env/bin/activate"
echo "2. Run the gradio app: python gradio_app.py"
echo ""
echo "📝 Note: First run will download models (~2-4GB)"