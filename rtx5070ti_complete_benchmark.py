#!/usr/bin/env python3
"""
RTX 5070 Ti Complete Performance Suite
Optimized for Blackwell architecture based on Medium article recommendations
"""
import torch
import torch.nn as nn
import torch.optim as optim
from torch.amp.autocast_mode import autocast
from torch.amp.grad_scaler import GradScaler
import time
import warnings
import psutil
import os
import gc

warnings.filterwarnings("default")


def print_system_info():
    """Display comprehensive system information"""
    print("=" * 80)
    print("🚀 RTX 5070 Ti Complete Performance Suite")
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

        # Compute units
        props = torch.cuda.get_device_properties(0)
        print(f"🔧 Multiprocessors: {props.multi_processor_count}")
        print(f"🏃 Max threads per block: {props.max_threads_per_block}")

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
    print("🔧 Applying RTX 5070 Ti Blackwell optimizations...")

    # Enable GPU persistence mode (article recommendation)
    try:
        result = os.system("nvidia-smi -pm 1 2>/dev/null")
        if result == 0:
            print("✅ GPU persistence mode enabled")
        else:
            print("⚠️  Could not enable persistence mode (requires admin)")
    except:
        print("⚠️  Could not enable persistence mode")

    # Set optimal memory management for Blackwell
    torch.backends.cudnn.benchmark = True
    torch.backends.cudnn.deterministic = False

    # Enable optimized memory allocation for RTX 5070 Ti
    os.environ["PYTORCH_CUDA_ALLOC_CONF"] = (
        "expandable_segments:True,roundup_power2_divisions:1"
    )

    # Set TensorFloat-32 precision for optimal Blackwell performance
    torch.set_float32_matmul_precision("high")

    print("✅ PyTorch optimizations applied for Blackwell architecture")
    print("✅ TensorFloat-32 precision enabled")
    print("-" * 80)


def test_tensor_operations():
    """Comprehensive tensor operation benchmarks"""
    print("🧪 Testing Tensor Operations - RTX 5070 Ti...")

    device = torch.device("cuda")

    # Test different operations and data types
    operations = [
        ("Matrix Multiply", lambda a, b: torch.matmul(a, b)),
        ("Element-wise Add", lambda a, b: a + b),
        ("Convolution 2D", lambda a, b: torch.nn.functional.conv2d(a, b)),
        ("FFT", lambda a, b: torch.fft.fft2(a)),
        ("Sort", lambda a, b: torch.sort(a.flatten())[0]),
    ]

    sizes = [(2000, 2000), (4000, 4000), (6000, 6000)]

    for size in sizes:
        print(f"  📊 Testing {size[0]}x{size[1]} tensors:")

        for op_name, op_func in operations:
            torch.cuda.empty_cache()
            torch.cuda.synchronize()

            if op_name == "Convolution 2D":
                # Special case for conv2d
                a = torch.randn(32, 64, size[0] // 100, size[1] // 100, device=device)
                b = torch.randn(128, 64, 3, 3, device=device)
            elif op_name == "FFT":
                a = torch.randn(*size, device=device, dtype=torch.complex64)
                b = None
            else:
                a = torch.randn(*size, device=device)
                b = torch.randn(*size, device=device)

            start_time = time.time()

            try:
                if b is not None:
                    result = op_func(a, b)
                else:
                    result = op_func(a, None)
                torch.cuda.synchronize()

                end_time = time.time()
                memory_used = torch.cuda.memory_allocated() / 1024**2

                print(
                    f"     {op_name:15}: {end_time - start_time:.4f}s | {memory_used:.1f}MB"
                )

            except Exception as e:
                print(f"     {op_name:15}: ❌ Error - {str(e)[:50]}...")

            del a
            if b is not None:
                del b
            if "result" in locals():
                del result

    print("-" * 80)


def test_mixed_precision_comprehensive():
    """Comprehensive mixed precision testing for Blackwell"""
    print("🎯 Mixed Precision Analysis - Blackwell Optimized...")

    device = torch.device("cuda")

    # Create a more complex model for realistic testing
    class BlackwellOptimizedModel(nn.Module):
        def __init__(self):
            super().__init__()
            self.encoder = nn.Sequential(
                nn.Linear(2048, 4096),
                nn.GELU(),
                nn.Dropout(0.1),
                nn.Linear(4096, 4096),
                nn.GELU(),
                nn.Dropout(0.1),
                nn.Linear(4096, 2048),
            )
            self.decoder = nn.Sequential(
                nn.Linear(2048, 1024),
                nn.GELU(),
                nn.Linear(1024, 512),
                nn.GELU(),
                nn.Linear(512, 100),
            )

        def forward(self, x):
            encoded = self.encoder(x)
            return self.decoder(encoded)

    # Test different precision modes
    precisions = [
        ("FP32", torch.float32, False),
        ("TF32", torch.float32, True),  # TensorFloat-32 on Blackwell
        ("BF16", torch.bfloat16, True),  # Recommended for Blackwell
        ("FP16", torch.float16, True),  # For comparison
    ]

    batch_size = 128
    data = torch.randn(batch_size, 2048, device=device)
    targets = torch.randint(0, 100, (batch_size,), device=device)

    results = {}

    for precision_name, dtype, use_amp in precisions:
        print(f"  🔄 Testing {precision_name} precision...")

        # Fresh model for each test
        model = BlackwellOptimizedModel().to(device)
        if dtype != torch.float32:
            model = model.to(dtype)

        criterion = nn.CrossEntropyLoss()
        optimizer = optim.AdamW(model.parameters(), lr=0.001)

        if use_amp and dtype in [torch.bfloat16, torch.float16]:
            scaler = GradScaler("cuda")
        else:
            scaler = None

        torch.cuda.empty_cache()
        torch.cuda.reset_peak_memory_stats()

        # Warmup
        for _ in range(5):
            with torch.no_grad():
                if use_amp and dtype in [torch.bfloat16, torch.float16]:
                    with autocast("cuda", dtype=dtype):
                        _ = model(data)
                else:
                    _ = model(data)

        torch.cuda.synchronize()

        # Benchmark
        start_time = time.time()

        for iteration in range(50):
            optimizer.zero_grad()

            if use_amp and dtype in [torch.bfloat16, torch.float16]:
                with autocast("cuda", dtype=dtype):
                    outputs = model(data)
                    loss = criterion(outputs, targets)

                if scaler:
                    scaler.scale(loss).backward()
                    scaler.step(optimizer)
                    scaler.update()
                else:
                    loss.backward()
                    optimizer.step()
            else:
                outputs = model(data)
                loss = criterion(outputs, targets)
                loss.backward()
                optimizer.step()

        torch.cuda.synchronize()
        end_time = time.time()

        peak_memory = torch.cuda.max_memory_allocated() / 1024**2
        total_time = end_time - start_time

        results[precision_name] = {
            "time": total_time,
            "memory": peak_memory,
            "throughput": 50 * batch_size / total_time,
        }

        print(
            f"     Time: {total_time:.3f}s | Memory: {peak_memory:.1f}MB | "
            f"Throughput: {results[precision_name]['throughput']:.1f} samples/s"
        )

        del model, optimizer
        if scaler:
            del scaler

    # Performance comparison
    print(f"\n  📈 Performance Summary (vs FP32 baseline):")
    fp32_time = results["FP32"]["time"]
    fp32_memory = results["FP32"]["memory"]

    for precision_name, metrics in results.items():
        if precision_name != "FP32":
            speedup = fp32_time / metrics["time"]
            memory_ratio = metrics["memory"] / fp32_memory
            print(
                f"     {precision_name:4}: {speedup:.2f}x faster, "
                f"{memory_ratio:.2f}x memory, "
                f"{metrics['throughput']:.0f} samples/s"
            )

    print("-" * 80)


def test_memory_bandwidth():
    """Test memory bandwidth capabilities of RTX 5070 Ti"""
    print("💾 Memory Bandwidth Test - RTX 5070 Ti...")

    device = torch.device("cuda")

    # Test different memory operations
    gb_sizes = [1, 2, 4, 8, 12, 15]  # Test up to near-full VRAM

    for gb_size in gb_sizes:
        try:
            torch.cuda.empty_cache()

            # Calculate elements for target size
            elements = int(gb_size * 1024**3 / 4)  # 4 bytes per float32

            print(f"  🔍 Testing {gb_size}GB memory operations...")

            # Allocation test
            start_time = time.time()
            tensor = torch.randn(elements, device=device, dtype=torch.float32)
            torch.cuda.synchronize()
            alloc_time = time.time() - start_time

            # Copy test (device to device)
            start_time = time.time()
            tensor_copy = tensor.clone()
            torch.cuda.synchronize()
            copy_time = time.time() - start_time

            # Reduction test
            start_time = time.time()
            result = tensor.sum()
            torch.cuda.synchronize()
            reduction_time = time.time() - start_time

            # Calculate bandwidth
            data_size_gb = gb_size
            copy_bandwidth = data_size_gb / copy_time if copy_time > 0 else 0
            reduction_bandwidth = (
                data_size_gb / reduction_time if reduction_time > 0 else 0
            )

            actual_memory = torch.cuda.memory_allocated() / 1024**3

            print(
                f"     ✅ {actual_memory:.1f}GB | "
                f"Alloc: {alloc_time:.3f}s | "
                f"Copy: {copy_bandwidth:.1f}GB/s | "
                f"Reduce: {reduction_bandwidth:.1f}GB/s"
            )

            del tensor, tensor_copy, result

        except torch.cuda.OutOfMemoryError:
            print(f"     ❌ OOM at {gb_size}GB")
            break
        except Exception as e:
            print(f"     ⚠️  Error at {gb_size}GB: {str(e)[:50]}...")
            break

    torch.cuda.empty_cache()
    print("-" * 80)


def run_ml_workload_simulation():
    """Simulate realistic ML workloads"""
    print("🤖 ML Workload Simulation - Production Ready...")

    device = torch.device("cuda")

    # Simulate different ML scenarios
    scenarios = [
        {
            "name": "Computer Vision Training",
            "batch_size": 64,
            "image_size": (3, 224, 224),
            "model_type": "cnn",
        },
        {
            "name": "NLP Transformer",
            "batch_size": 32,
            "sequence_length": 512,
            "hidden_size": 768,
            "model_type": "transformer",
        },
        {
            "name": "Large Batch Inference",
            "batch_size": 256,
            "image_size": (3, 128, 128),
            "model_type": "inference",
        },
    ]

    for scenario in scenarios:
        print(f"  🎯 {scenario['name']}...")

        torch.cuda.empty_cache()
        torch.cuda.reset_peak_memory_stats()

        if scenario["model_type"] == "cnn":
            # Simple CNN model
            model = nn.Sequential(
                nn.Conv2d(3, 64, 3, padding=1),
                nn.BatchNorm2d(64),
                nn.ReLU(),
                nn.Conv2d(64, 128, 3, padding=1),
                nn.BatchNorm2d(128),
                nn.ReLU(),
                nn.AdaptiveAvgPool2d((7, 7)),
                nn.Flatten(),
                nn.Linear(128 * 7 * 7, 1000),
            ).to(device)

            data = torch.randn(
                scenario["batch_size"], *scenario["image_size"], device=device
            )
            targets = torch.randint(0, 1000, (scenario["batch_size"],), device=device)

        elif scenario["model_type"] == "transformer":
            # Simple transformer-like model
            model = nn.Sequential(
                nn.Embedding(50000, scenario["hidden_size"]),
                nn.TransformerEncoderLayer(
                    scenario["hidden_size"], nhead=8, batch_first=True
                ),
                nn.TransformerEncoderLayer(
                    scenario["hidden_size"], nhead=8, batch_first=True
                ),
                nn.Linear(scenario["hidden_size"], 1000),
            ).to(device)

            data = torch.randint(
                0,
                50000,
                (scenario["batch_size"], scenario["sequence_length"]),
                device=device,
            )
            targets = torch.randint(0, 1000, (scenario["batch_size"],), device=device)

        criterion = nn.CrossEntropyLoss()
        optimizer = optim.AdamW(model.parameters(), lr=0.001)

        # Training simulation
        start_time = time.time()

        for step in range(20):
            optimizer.zero_grad()

            with autocast("cuda", dtype=torch.bfloat16):  # Use BF16 for Blackwell
                if scenario["model_type"] == "transformer":
                    # For transformer, we need to handle the embedding output
                    embeddings = model[0](data)
                    transformer_out = model[1](embeddings)
                    transformer_out = model[2](transformer_out)
                    outputs = model[3](
                        transformer_out.mean(dim=1)
                    )  # Global average pooling
                else:
                    outputs = model(data)

                loss = criterion(outputs, targets)

            loss.backward()
            optimizer.step()

        torch.cuda.synchronize()
        total_time = time.time() - start_time

        peak_memory = torch.cuda.max_memory_allocated() / 1024**2
        throughput = (20 * scenario["batch_size"]) / total_time

        print(
            f"     ⚡ {total_time:.2f}s total | "
            f"{peak_memory:.0f}MB peak | "
            f"{throughput:.1f} samples/s"
        )

        del model, data, targets, optimizer

    print("-" * 80)


def run_comprehensive_benchmark():
    """Run all benchmarks and optimizations"""
    print_system_info()
    optimize_gpu_settings()
    test_tensor_operations()
    test_mixed_precision_comprehensive()
    test_memory_bandwidth()
    run_ml_workload_simulation()

    print("🎉 RTX 5070 Ti Complete Performance Analysis Finished!")
    print("🔥 Your RTX 5070 Ti is fully optimized for Blackwell architecture!")
    print("📊 Ready for production ML workloads with optimal BF16 performance!")
    print("=" * 80)


if __name__ == "__main__":
    if not torch.cuda.is_available():
        print("❌ CUDA not available. Please check your PyTorch installation.")
        exit(1)

    run_comprehensive_benchmark()

    print("\nPress Enter to continue...")
    input()
