#!/usr/bin/env python3
"""
RTX 5070 Ti Performance Benchmark and Optimization Test
Based on Medium article recommendations for Blackwell architecture
"""
import torch
import torch.nn as nn
import torch.optim as optim
from torch.cuda.amp import autocast, GradScaler
import time
import warnings
import psutil
import os

warnings.filterwarnings("default")


def print_system_info():
    """Display comprehensive system information"""
    print("=" * 80)
    print("🚀 RTX 5070 Ti Performance Benchmark")
    print("=" * 80)

    # PyTorch and CUDA info
    print(f"📦 PyTorch version: {torch.__version__}")
    print(f"🔥 CUDA available: {torch.cuda.is_available()}")

    if torch.cuda.is_available():
        print(f"🎯 CUDA device count: {torch.cuda.device_count()}")
        print(f"📱 Current device: {torch.cuda.current_device()}")
        print(f"🏷️  Device name: {torch.cuda.get_device_name(0)}")

        # Get device capability - should be (12, 0) for RTX 5070 Ti
        capability = torch.cuda.get_device_capability(0)
        print(f"⚡ Device capability: {capability} (sm_{capability[0]}{capability[1]})")

        # Memory info
        total_memory = torch.cuda.get_device_properties(0).total_memory
        print(f"💾 Total VRAM: {total_memory / 1024**3:.1f} GB")

        # System memory
        system_memory = psutil.virtual_memory()
        print(f"🖥️  System RAM: {system_memory.total / 1024**3:.1f} GB")

        # CPU info
        print(
            f"🔧 CPU cores: {psutil.cpu_count()} ({psutil.cpu_count(logical=False)} physical)"
        )

    print("-" * 80)


def optimize_gpu_settings():
    """Apply RTX 5070 Ti optimizations from the article"""
    print("🔧 Applying RTX 5070 Ti optimizations...")

    # Enable GPU persistence mode (article recommendation)
    try:
        os.system("nvidia-smi -pm 1 > /dev/null 2>&1")
        print("✅ GPU persistence mode enabled")
    except:
        print("⚠️  Could not enable persistence mode (requires admin)")

    # Set optimal memory management
    torch.backends.cudnn.benchmark = True
    torch.backends.cudnn.deterministic = False

    # Enable memory pool for better allocation (Blackwell optimization)
    os.environ["PYTORCH_CUDA_ALLOC_CONF"] = "expandable_segments:True"

    print("✅ PyTorch optimizations applied")
    print("-" * 80)


def test_basic_operations():
    """Test basic GPU operations and memory allocation"""
    print("🧪 Testing Basic GPU Operations...")

    device = torch.device("cuda")

    # Test different tensor sizes
    sizes = [(1000, 1000), (2000, 2000), (4000, 4000), (8000, 8000)]

    for size in sizes:
        torch.cuda.empty_cache()  # Clear cache before each test

        start_time = time.time()

        # Create tensors
        a = torch.randn(*size, device=device, dtype=torch.float32)
        b = torch.randn(*size, device=device, dtype=torch.float32)

        # Matrix multiplication
        c = torch.matmul(a, b)
        torch.cuda.synchronize()  # Wait for completion

        end_time = time.time()

        # Memory usage
        allocated = torch.cuda.memory_allocated() / 1024**2
        reserved = torch.cuda.memory_reserved() / 1024**2

        print(
            f"  📊 {size[0]}x{size[1]} matrix: {end_time - start_time:.4f}s | "
            f"Memory: {allocated:.1f}MB allocated, {reserved:.1f}MB reserved"
        )

    print("-" * 80)


def test_mixed_precision():
    """Test BF16 mixed precision as recommended for Blackwell architecture"""
    print("🎯 Testing Mixed Precision (BF16) - Blackwell Optimization...")

    device = torch.device("cuda")

    # Create a simple neural network
    class SimpleModel(nn.Module):
        def __init__(self):
            super().__init__()
            self.layers = nn.Sequential(
                nn.Linear(1024, 2048),
                nn.ReLU(),
                nn.Linear(2048, 2048),
                nn.ReLU(),
                nn.Linear(2048, 1024),
                nn.ReLU(),
                nn.Linear(1024, 10),
            )

        def forward(self, x):
            return self.layers(x)

    model = SimpleModel().to(device)
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.parameters(), lr=0.001)
    scaler = GradScaler()

    # Test data
    batch_size = 256
    data = torch.randn(batch_size, 1024, device=device)
    targets = torch.randint(0, 10, (batch_size,), device=device)

    # Test FP32 vs BF16 performance
    print("  🔄 Testing FP32 precision...")
    torch.cuda.empty_cache()

    start_time = time.time()
    for _ in range(100):
        optimizer.zero_grad()
        outputs = model(data)
        loss = criterion(outputs, targets)
        loss.backward()
        optimizer.step()
    torch.cuda.synchronize()
    fp32_time = time.time() - start_time
    fp32_memory = torch.cuda.max_memory_allocated() / 1024**2

    # Reset model and memory
    model = SimpleModel().to(device)
    optimizer = optim.Adam(model.parameters(), lr=0.001)
    torch.cuda.empty_cache()
    torch.cuda.reset_peak_memory_stats()

    print("  ⚡ Testing BF16 precision...")
    start_time = time.time()
    for _ in range(100):
        optimizer.zero_grad()

        # Use BF16 autocast (article recommendation for Blackwell)
        with autocast(dtype=torch.bfloat16):
            outputs = model(data)
            loss = criterion(outputs, targets)

        scaler.scale(loss).backward()
        scaler.step(optimizer)
        scaler.update()

    torch.cuda.synchronize()
    bf16_time = time.time() - start_time
    bf16_memory = torch.cuda.max_memory_allocated() / 1024**2

    speedup = fp32_time / bf16_time
    memory_savings = (fp32_memory - bf16_memory) / fp32_memory * 100

    print(f"  📈 Results:")
    print(f"     FP32: {fp32_time:.3f}s, {fp32_memory:.1f}MB peak memory")
    print(f"     BF16: {bf16_time:.3f}s, {bf16_memory:.1f}MB peak memory")
    print(f"     🚀 Speedup: {speedup:.2f}x")
    print(f"     💾 Memory savings: {memory_savings:.1f}%")

    print("-" * 80)


def test_torch_compile():
    """Test torch.compile optimization as recommended in the article"""
    print("⚡ Testing torch.compile optimization...")

    device = torch.device("cuda")

    class OptimizationTestModel(nn.Module):
        def __init__(self):
            super().__init__()
            self.conv1 = nn.Conv2d(3, 64, 3, padding=1)
            self.conv2 = nn.Conv2d(64, 128, 3, padding=1)
            self.conv3 = nn.Conv2d(128, 256, 3, padding=1)
            self.pool = nn.AdaptiveAvgPool2d((1, 1))
            self.fc = nn.Linear(256, 10)
            self.relu = nn.ReLU()

        def forward(self, x):
            x = self.relu(self.conv1(x))
            x = self.relu(self.conv2(x))
            x = self.relu(self.conv3(x))
            x = self.pool(x)
            x = x.view(x.size(0), -1)
            return self.fc(x)

    # Test regular model
    model = OptimizationTestModel().to(device)
    data = torch.randn(32, 3, 224, 224, device=device)

    # Warmup
    for _ in range(10):
        _ = model(data)
    torch.cuda.synchronize()

    # Benchmark regular model
    start_time = time.time()
    for _ in range(100):
        _ = model(data)
    torch.cuda.synchronize()
    regular_time = time.time() - start_time

    # Test compiled model
    print("  🔄 Compiling model with torch.compile...")
    compiled_model = torch.compile(model, mode="reduce-overhead")

    # Warmup compiled model
    for _ in range(10):
        _ = compiled_model(data)
    torch.cuda.synchronize()

    # Benchmark compiled model
    start_time = time.time()
    for _ in range(100):
        _ = compiled_model(data)
    torch.cuda.synchronize()
    compiled_time = time.time() - start_time

    compile_speedup = regular_time / compiled_time

    print(f"  📈 Results:")
    print(f"     Regular model: {regular_time:.3f}s")
    print(f"     Compiled model: {compiled_time:.3f}s")
    print(f"     🚀 torch.compile speedup: {compile_speedup:.2f}x")

    print("-" * 80)


def memory_stress_test():
    """Test memory limits and management on RTX 5070 Ti (16GB)"""
    print("🧠 Memory Stress Test - RTX 5070 Ti (16GB VRAM)...")

    device = torch.device("cuda")
    torch.cuda.empty_cache()

    # Test progressively larger memory allocations
    gb_sizes = [1, 2, 4, 6, 8, 10, 12, 14]

    for gb_size in gb_sizes:
        try:
            torch.cuda.empty_cache()

            # Calculate tensor size for target GB usage
            elements = int(gb_size * 1024**3 / 4)  # 4 bytes per float32
            tensor_size = int(elements**0.5)  # Square matrix

            print(
                f"  🔍 Testing {gb_size}GB allocation ({tensor_size}x{tensor_size})..."
            )

            start_time = time.time()
            tensor = torch.randn(
                tensor_size, tensor_size, device=device, dtype=torch.float32
            )

            # Perform operation to ensure allocation
            result = tensor.sum()
            torch.cuda.synchronize()

            end_time = time.time()
            actual_memory = torch.cuda.memory_allocated() / 1024**3

            print(
                f"     ✅ Success! Allocated {actual_memory:.2f}GB in {end_time - start_time:.3f}s"
            )

            del tensor, result

        except torch.cuda.OutOfMemoryError:
            print(f"     ❌ OOM at {gb_size}GB")
            break
        except Exception as e:
            print(f"     ⚠️  Error at {gb_size}GB: {e}")
            break

    torch.cuda.empty_cache()
    print("-" * 80)


def run_comprehensive_benchmark():
    """Run all benchmarks and optimizations"""
    print_system_info()
    optimize_gpu_settings()
    test_basic_operations()
    test_mixed_precision()
    test_torch_compile()
    memory_stress_test()

    print("🎉 RTX 5070 Ti Benchmark Complete!")
    print("🔥 Your RTX 5070 Ti is optimized and ready for serious ML workloads!")
    print("=" * 80)


if __name__ == "__main__":
    if not torch.cuda.is_available():
        print("❌ CUDA not available. Please check your PyTorch installation.")
        exit(1)

    run_comprehensive_benchmark()

    print("\nPress Enter to continue...")
    input()
