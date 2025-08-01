#!/usr/bin/env python3
"""
Test PyTorch CUDA compatibility with RTX 5070 Ti
"""
import torch
import warnings

# Capture warnings instead of letting them crash the terminal
warnings.filterwarnings("default")

print("=" * 50)
print("PyTorch CUDA Test for RTX 5070 Ti")
print("=" * 50)

try:
    print(f"PyTorch version: {torch.__version__}")
    print(f"CUDA available: {torch.cuda.is_available()}")

    if torch.cuda.is_available():
        print(f"CUDA device count: {torch.cuda.device_count()}")
        print(f"Current device: {torch.cuda.current_device()}")
        print(f"Device name: {torch.cuda.get_device_name(0)}")

        # Get device capability
        capability = torch.cuda.get_device_capability(0)
        print(f"Device capability: {capability} (sm_{capability[0]}{capability[1]})")

        # Test if we can actually use the GPU despite the warning
        print("\nTesting GPU operations...")

        # Simple tensor operations
        print("Creating tensors on GPU...")
        a = torch.randn(100, 100).cuda()
        b = torch.randn(100, 100).cuda()

        print("Performing matrix multiplication...")
        c = torch.matmul(a, b)

        print("Computing mean...")
        result = c.mean().item()

        print(f"✅ SUCCESS! GPU computation completed. Result: {result:.6f}")
        print("✅ Your RTX 5070 Ti is working with PyTorch!")

        # Memory info
        print(f"\nGPU Memory:")
        print(f"Allocated: {torch.cuda.memory_allocated(0) / 1024**2:.1f} MB")
        print(f"Cached: {torch.cuda.memory_reserved(0) / 1024**2:.1f} MB")

    else:
        print("❌ CUDA is not available")

except Exception as e:
    print(f"❌ Error occurred: {e}")
    print(f"Error type: {type(e).__name__}")

print("\n" + "=" * 50)
print("Test completed. Press Enter to continue...")
input()
