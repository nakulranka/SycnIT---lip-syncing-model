#!/usr/bin/env python3
"""
Test script for Sync IT on Apple Silicon
This script verifies that all components are working correctly
"""

import sys
import torch
import platform

def test_pytorch_mps():
    """Test PyTorch MPS support"""
    print("🔥 Testing PyTorch and MPS...")
    print(f"PyTorch version: {torch.__version__}")
    print(f"Platform: {platform.platform()}")
    print(f"Architecture: {platform.machine()}")
    
    if torch.backends.mps.is_available():
        print("✅ MPS (Apple Silicon GPU) is available")
        print("✅ MPS is built in this PyTorch installation")
        
        # Test basic tensor operations
        try:
            device = torch.device("mps")
            x = torch.randn(100, 100, device=device)
            y = torch.randn(100, 100, device=device)
            z = x @ y
            print(f"✅ MPS tensor operations successful (shape: {z.shape})")
            return True
        except Exception as e:
            print(f"❌ MPS tensor operations failed: {e}")
            return False
    else:
        print("⚠️  MPS not available")
        if platform.machine() == "arm64":
            print("   This is an Apple Silicon Mac, but MPS is not available.")
            print("   Please ensure you have macOS 12.3+ and PyTorch 1.12+")
        else:
            print("   This appears to be an Intel Mac - MPS is not supported")
        return False

def test_dependencies():
    """Test that all required dependencies can be imported"""
    print("\n📦 Testing dependencies...")
    
    required_packages = [
        "torch",
        "torchvision", 
        "diffusers",
        "transformers",
        "einops",
        "omegaconf",
        "cv2",
        "mediapipe",
        "librosa",
        "gradio",
        "numpy",
        "accelerate"
    ]
    
    failed_imports = []
    
    for package in required_packages:
        try:
            if package == "cv2":
                import cv2
            else:
                __import__(package)
            print(f"✅ {package}")
        except ImportError as e:
            print(f"❌ {package}: {e}")
            failed_imports.append(package)
    
    if failed_imports:
        print(f"\n⚠️  Failed to import: {', '.join(failed_imports)}")
        print("Please run: pip install -r requirements_macos.txt")
        return False
    else:
        print("✅ All dependencies imported successfully")
        return True

def test_ffmpeg():
    """Test FFmpeg availability"""
    print("\n🎬 Testing FFmpeg...")
    import subprocess
    
    try:
        result = subprocess.run(["ffmpeg", "-version"], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            version_line = result.stdout.split('\n')[0]
            print(f"✅ {version_line}")
            return True
        else:
            print("❌ FFmpeg command failed")
            return False
    except FileNotFoundError:
        print("❌ FFmpeg not found in PATH")
        print("   Install with: brew install ffmpeg")
        return False
    except subprocess.TimeoutExpired:
        print("❌ FFmpeg command timed out")
        return False
    except Exception as e:
        print(f"❌ FFmpeg test failed: {e}")
        return False

def test_directories():
    """Test that required directories exist"""
    print("\n📁 Testing directory structure...")
    
    from pathlib import Path
    
    required_dirs = [
        "configs",
        "scripts", 
        "syncit",
        "checkpoints",
        "temp"
    ]
    
    missing_dirs = []
    
    for dir_name in required_dirs:
        dir_path = Path(dir_name)
        if dir_path.exists():
            print(f"✅ {dir_name}/")
        else:
            print(f"❌ {dir_name}/ (missing)")
            missing_dirs.append(dir_name)
    
    if missing_dirs:
        print(f"\n⚠️  Missing directories: {', '.join(missing_dirs)}")
        return False
    else:
        print("✅ All required directories exist")
        return True

def main():
    """Run all tests"""
    print("🍎 Sync IT Apple Silicon Compatibility Test")
    print("=" * 50)
    
    tests = [
        ("PyTorch MPS", test_pytorch_mps),
        ("Dependencies", test_dependencies), 
        ("FFmpeg", test_ffmpeg),
        ("Directories", test_directories)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ {test_name} test crashed: {e}")
            results.append((test_name, False))
    
    print("\n" + "=" * 50)
    print("📊 Test Results Summary:")
    
    all_passed = True
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} {test_name}")
        if not result:
            all_passed = False
    
    if all_passed:
        print("\n🎉 All tests passed! Sync IT should work on your system.")
        print("You can now run: python gradio_app.py")
    else:
        print("\n⚠️  Some tests failed. Please resolve the issues above.")
        print("You may need to run the setup script: ./setup_macos.sh")
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())