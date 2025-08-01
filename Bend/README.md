# Bend Examples - Massively Parallel Programming

This directory contains Bend programming language examples that can run on your RTX 5070 Ti with CUDA acceleration.

## About Bend

Bend is a high-level, massively parallel programming language that:
- Offers the feel of Python/Haskell with functional programming features
- Automatically parallelizes code for GPU execution
- Runs on CUDA-capable hardware like your RTX 5070 Ti
- Requires no explicit threading, locks, or atomics

## Installation

Bend is installed in WSL2 Ubuntu with:
- HVM2 runtime: v2.0.22
- Bend language: v0.2.38

## Running Examples

From WSL2, use these commands:
```bash
bend run <file.bend>      # C interpreter (parallel)
bend run-cu <file.bend>   # CUDA interpreter (GPU accelerated)
bend run-rs <file.bend>   # Rust interpreter (sequential)
```

## RTX 5070 Ti CUDA Support

Your RTX 5070 Ti with 16GB VRAM and sm_120 compute capability can run Bend's CUDA backend for massive parallelization.

## Examples

- `parallel_sum.bend` - Parallel summation example
- `fibonacci.bend` - Parallel Fibonacci computation
- `matrix_ops.bend` - Matrix operations for GPU
- `tree_operations.bend` - Tree traversal and operations
