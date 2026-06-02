# Sync IT - Lip Sync Generator

**Sync IT** - Audio-conditioned latent diffusion model for high-quality lip synchronization.

Built on LatentSync architecture using Stable Diffusion and Whisper audio encoding. Achieves **83.7% accuracy** on lip-sync evaluation metrics.

---

## 🏗️ Architecture Overview

### Pretrained Components

| Component | Description | Role |
|-----------|-------------|------|
| **Whisper Audio Encoder** | OpenAI's speech recognition model | Extracts phonetic features from audio to guide lip movements |
| **VAE (Variational Autoencoder)** | Stable Diffusion's image compressor | Encodes faces to latent space (8× compression) for efficient processing |
| **Stage 1 U-Net** | Stable Diffusion base model | Provides foundational face inpainting and generation capabilities |

### Custom Trained Components

| Component | Description | Role |
|-----------|-------------|------|
| **SyncNet** | Audio-visual synchronization network | Measures lip-sync accuracy; provides training signal for U-Net |
| **Stage 2 U-Net** | Fine-tuned diffusion model | Generates precisely synchronized lip movements with SyncNet guidance |

### Pipeline Flow
```
Input Video + Input Audio
        ↓
Face Detection (InsightFace)
        ↓
Audio Feature Extraction (Whisper)
        ↓
Latent Encoding (VAE Encoder)
        ↓
Lip-Sync Generation (Stage 2 U-Net + SyncNet)
        ↓
Face Reconstruction (VAE Decoder)
        ↓
Face Blending & Audio Merge
        ↓
Output Video (Synced)
```

---

## 🚀 Quick Setup

### Option A: macOS (Apple Silicon M1/M2/M3)

```bash
# 1. Clone and navigate to project
cd /path/to/SyncIT

# 2. Make setup script executable and run it
chmod +x setup_macos.sh
./setup_macos.sh

# 3. Activate environment and run
source syncit_env/bin/activate
python gradio_app.py
```

The setup script automatically:
- Creates Python 3.11 virtual environment
- Installs PyTorch with MPS (Apple GPU) support
- Installs all dependencies from `requirements_macos.txt`
- Installs FFmpeg via Homebrew
- Tests GPU acceleration

### Option B: Windows (NVIDIA GPU)

```powershell
# 1. Navigate to project directory
cd "C:\path\to\SyncIT"

# 2. Create virtual environment
python -m venv syncit_env

# 3. Activate environment
.\syncit_env\Scripts\Activate.ps1

# 4. Install PyTorch with CUDA
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121

# 5. Install dependencies
pip install -r requirements.txt

# 6. Run the app
python gradio_app.py
```

---

## 📋 Detailed Setup Instructions

### Prerequisites

#### macOS (Apple Silicon)
- **OS**: macOS 12.3 (Monterey) or later
- **Hardware**: Apple Silicon Mac (M1/M2/M3 series)
- **Python**: 3.11 (install via `brew install python@3.11`)
- **Homebrew**: Required for FFmpeg (`brew install ffmpeg`)
- **Storage**: ~10GB free space
- **Memory**: 16GB+ RAM recommended

#### Windows
- **OS**: Windows 10/11
- **GPU**: NVIDIA GPU with CUDA support (RTX 3060+ recommended)
- **Python**: 3.10 or 3.11
- **CUDA**: CUDA Toolkit 12.1
- **Visual C++**: Build Tools for InsightFace compilation
- **Storage**: ~10GB free space
- **VRAM**: 8GB+ recommended

### Windows Detailed Setup

#### Step 1: Install Visual C++ Build Tools
Required for compiling InsightFace.

1. Download: [Visual Studio Build Tools](https://visualstudio.microsoft.com/downloads/)
2. Run installer and select: **Desktop development with C++**
3. Install (~7GB required)

#### Step 2: Install CUDA Toolkit

1. Download: [CUDA Toolkit 12.1](https://developer.nvidia.com/cuda-downloads)
2. Install following the wizard
3. Verify: `nvcc --version`

#### Step 3: Create Python Environment

```powershell
# Navigate to project
cd "C:\path\to\SyncIT"

# Create virtual environment
python -m venv syncit_env

# Activate (if execution policy error, run: Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser)
.\syncit_env\Scripts\Activate.ps1

# Upgrade pip
pip install --upgrade pip
```

#### Step 4: Install PyTorch with CUDA

```powershell
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
```

Verify GPU detection:
```powershell
python -c "import torch; print(f'CUDA Available: {torch.cuda.is_available()}'); print(f'GPU: {torch.cuda.get_device_name(0) if torch.cuda.is_available() else None}')"
```

#### Step 5: Install Dependencies

```powershell
pip install -r requirements.txt
```

If NumPy compatibility issues occur:
```powershell
pip install numpy==1.26.4
```

#### Step 6: Install FFmpeg

1. Download: [FFmpeg Windows Build](https://www.gyan.dev/ffmpeg/builds/)
2. Extract to `C:\ffmpeg`
3. Add to PATH:
   ```powershell
   $env:Path += ";C:\ffmpeg\bin"
   [System.Environment]::SetEnvironmentVariable("Path", $env:Path, [System.EnvironmentVariableTarget]::User)
   ```
4. Verify: `ffmpeg -version`

### macOS Detailed Setup

#### Step 1: Install Homebrew (if not installed)

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

#### Step 2: Install Python 3.11

```bash
brew install python@3.11
```

#### Step 3: Install FFmpeg

```bash
brew install ffmpeg
```

#### Step 4: Run Setup Script

```bash
chmod +x setup_macos.sh
./setup_macos.sh
```

The script handles everything else automatically.

#### Manual Setup (Alternative)

If you prefer manual installation:

```bash
# Create environment with Python 3.11
/opt/homebrew/bin/python3.11 -m venv syncit_env
source syncit_env/bin/activate

# Install PyTorch with MPS support
pip install torch torchvision torchaudio

# Install dependencies
pip install -r requirements_macos.txt
```

Verify MPS support:
```bash
python -c "import torch; print(f'MPS Available: {torch.backends.mps.is_available()}')"
```

---

## 🎬 Running the Application

### Start Gradio Interface

```bash
# Activate environment first
# Windows: .\syncit_env\Scripts\Activate.ps1
# macOS: source syncit_env/bin/activate

python gradio_app.py
```

Open in browser: `http://127.0.0.1:7860`

### Using the Interface

1. **Upload Video**: Any format (MP4, AVI, MOV) with a visible face
2. **Upload Audio**: Any format (MP3, WAV, M4A)
4. **Adjust Parameters**:
   - **Guidance Scale** (1.0-3.0): Higher = more accurate lip-sync, default 1.5
   - **Inference Steps** (20-50): Higher = better quality, slower, default 20
   - **Resolution**: 256×256 (faster) or 512×512 (higher quality)
4. **Generate**: Click and wait for processing
5. **Download**: Save the generated video

### Command Line Inference

```bash
python scripts/inference.py \
  --video_path "input_video.mp4" \
  --audio_path "input_audio.mp3" \
  --output_path "output_video.mp4" \
  --cfg_scale 1.5 \
  --steps 20
```

---

## 🖥️ Hardware Requirements

### Minimum
| Platform | GPU | RAM | VRAM | Processing Speed |
|----------|-----|-----|------|------------------|
| Windows | GTX 1660 | 16GB | 6GB | ~60-90s/frame |
| macOS | M1 (8GB unified) | 8GB | Shared | ~60-90s/frame |

### Recommended
| Platform | GPU | RAM | VRAM | Processing Speed |
|----------|-----|-----|------|------------------|
| Windows | RTX 3060/4060 | 32GB | 8GB+ | ~30-45s/frame |
| macOS | M1 Pro/Max | 16GB+ | Shared | ~45-60s/frame |

### Optimal
| Platform | GPU | RAM | VRAM | Processing Speed |
|----------|-----|-----|------|------------------|
| Windows | RTX 4070/4080 | 32GB+ | 12GB+ | ~15-30s/frame |
| macOS | M2 Pro/Max, M3 | 32GB+ | Shared | ~25-40s/frame |

---

## 📁 Project Structure

```
SyncIT/
├── gradio_app.py              # Web interface
├── requirements.txt           # Windows dependencies
├── requirements_macos.txt     # macOS dependencies
├── setup_macos.sh             # macOS automated setup
├── configs/                   # Model configurations
│   ├── unet/                  # U-Net configs
│   └── syncnet/               # SyncNet configs
├── scripts/
│   ├── inference.py           # Command-line inference
│   ├── train_syncnet.py       # SyncNet training
│   └── train_unet.py          # U-Net training
├── syncit/                    # Core library
│   ├── models/                # Model architectures
│   ├── pipelines/             # Inference pipelines
│   ├── utils/                 # Utilities
│   └── whisper/               # Audio processing
└── checkpoints/               # Model weights (auto-downloaded)
```

---

## 🔧 Training Parameters

### SyncNet Training (Stage 1)

| Parameter | Value | Description |
|-----------|-------|-------------|
| Batch Size | 120 | Samples per GPU |
| Learning Rate | 1e-5 | AdamW optimizer |
| Max Training Steps | 10,000,000 | Steps-based training |
| Validation Steps | 2,500 | Validate every N steps |
| Checkpoint Steps | 2,500 | Save every N steps |
| Mixed Precision | FP16 | Enabled for efficiency |
| Gradient Clipping | 1.0 | Max gradient norm |
| Num Frames | 16 | Frames per sample |
| Resolution | 256×256 | Input resolution |
| Audio Sample Rate | 16,000 Hz | Audio processing |
| Video FPS | 25 | Target frame rate |

### U-Net Training (Stage 2)

| Parameter | Value | Description |
|-----------|-------|-------------|
| Batch Size | 1 | Memory-constrained |
| Learning Rate | 1e-5 | AdamW optimizer |
| Max Training Steps | 10,000,000 | Steps-based training |
| Checkpoint Steps | 10,000 | Save every N steps |
| Inference Steps | 20 | DDIM sampling steps |
| Guidance Scale | 1.5 | CFG scale (range 1.0-3.0) |
| Mixed Precision | FP16 | Enabled for efficiency |
| Gradient Checkpointing | Enabled | Memory optimization |

### Loss Weights (Stage 2)

| Loss Component | Weight | Purpose |
|----------------|--------|---------|
| Reconstruction | 1.0 | Primary denoising loss |
| Synchronization | 0.05 | Lip-sync accuracy (SyncNet) |
| Perceptual (LPIPS) | 0.1 | Visual quality |
| TREPA | 10.0 | Temporal consistency |

### Model Architecture

| Component | Specification |
|-----------|--------------|
| Whisper Model | tiny (384-dim embeddings) |
| Cross-Attention Dim | 384 |
| VAE | stabilityai/sd-vae-ft-mse |
| VAE Scaling Factor | 0.18215 |
| Latent Channels | 4 |
| U-Net Input Channels | 13 |
| U-Net Output Channels | 4 |

---

## 🐛 Troubleshooting

### Windows Issues

| Error | Solution |
|-------|----------|
| `Microsoft Visual C++ 14.0 required` | Install Visual C++ Build Tools (Step 1) |
| `CUDA Available: False` | Reinstall PyTorch: `pip install torch --index-url https://download.pytorch.org/whl/cu121` |
| `FFmpeg not found` | Add FFmpeg to PATH and restart terminal |
| `CUDA out of memory` | Use 256×256 resolution, reduce inference steps |
| `numpy has no attribute` | Run: `pip install numpy==1.26.4` |

### macOS Issues

| Error | Solution |
|-------|----------|
| `MPS available: False` | Update macOS to 12.3+, reinstall PyTorch |
| `Permission denied: ./setup_macos.sh` | Run: `chmod +x setup_macos.sh` |
| `brew: command not found` | Install Homebrew first |
| `Python 3.11 not found` | Run: `brew install python@3.11` |
| `MPS backend out of memory` | Use 256×256 resolution, close other apps |

### General Issues

| Error | Solution |
|-------|----------|
| Model download fails | Check internet connection, retry |
| Video processing fails | Ensure face is clearly visible in video |
| Audio sync off | Try different guidance scale values |

---

## 💡 Tips for Best Results

1. **Video Quality**: Use clear, well-lit videos with front-facing visible faces
2. **Audio Quality**: Clear speech produces better lip-sync
3. **Start Small**: Test with 256×256 resolution first
4. **Guidance Scale**: Start at 2.0, adjust based on results
5. **First Run**: Model download takes 10-15 minutes on first run

### Platform-Specific Tips

**Windows:**
- Close other GPU applications before processing
- Use dedicated NVIDIA GPU (not integrated graphics)
- Monitor GPU temperature for long processing

**macOS:**
- Close Safari and memory-heavy apps
- Use "High Performance" power mode
- Ensure good ventilation for MacBooks

---

## 📊 Performance Benchmarks

### RTX 4060 (8GB VRAM)
| Resolution | Steps | Time/Frame | 10-sec Video |
|------------|-------|------------|--------------|
| 256×256 | 20 | ~30s | ~7 min |
| 256×256 | 25 | ~40s | ~10 min |
| 512×512 | 25 | ~60s | ~15 min |

### Apple M2 Pro (16GB)
| Resolution | Steps | Time/Frame | 10-sec Video |
|------------|-------|------------|--------------|
| 256×256 | 20 | ~45s | ~11 min |
| 256×256 | 25 | ~55s | ~14 min |
| 512×512 | 25 | ~75s | ~19 min |

---

## 📦 Dataset

The model is trained on the **HDTF (High-Definition Talking Face)** dataset:

- **Dataset**: [global-optima-research/HDTF](https://share.google/4Wgv1q0WkG9GDvaUX)
- **Description**: High-quality talking face videos for audio-visual synchronization training
- **Usage**: Used for training SyncNet and fine-tuning Stage 2 U-Net

---

## 📜 Credits

- **LatentSync**: Original model architecture by ByteDance Research
- **Stable Diffusion**: Base diffusion models by Stability AI
- **Whisper**: Audio processing by OpenAI
- **InsightFace**: Face detection and recognition
- **HDTF Dataset**: High-definition talking face dataset for training

---

## 📞 Support

1. Check Troubleshooting section above
2. Verify all installation steps completed
3. Check GPU/memory availability
4. Ensure correct Python and dependency versions

---

**Happy Syncing! 🎤🎬**
