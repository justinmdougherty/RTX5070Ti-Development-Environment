# Bend Development Workflow - RTX 5070 Ti

## Quick Start Commands

### Build and Run
```bash
# Sequential execution
bend run examples/parallel_sum.bend

# Parallel C compilation  
bend gen-c examples/parallel_sum.bend
gcc -O3 -fopenmp parallel_sum.c -o parallel_sum
./parallel_sum

# CUDA execution (RTX 5070 Ti optimized)
bend run-cu examples/parallel_sum.bend
```

### VS Code Tasks (Ctrl+Shift+P → "Tasks: Run Task")
- **Bend: Run CUDA (RTX 5070 Ti)** - Default build task (Ctrl+Shift+B)
- **Bend: Run Sequential** - Single-threaded execution
- **Bend: Compile to C** - Generate C code with OpenMP
- **Bend: Version Check** - Verify installation

## Development Tips

### Performance Optimization
1. Use recursive functions for automatic parallelization
2. Avoid sequential patterns (loops, explicit iteration)  
3. Leverage tree structures and divide-and-conquer algorithms
4. Profile with: `time bend run-cu your_program.bend`

### CUDA Best Practices
- Functions with recursive calls parallelize across GPU cores
- Memory operations benefit from Bend's automatic memory management
- Complex data structures (trees, nested lists) optimize well on RTX 5070 Ti

### Code Snippets (Type prefix + Tab)
- `def` → Function definition
- `main` → Main function template
- `parallelsum` → Parallel sum example
- `tree` → Tree operations template
- `matrix` → Matrix operations template
- `cuda` → CUDA optimization comment

## Example Programs Location
- `examples/parallel_sum.bend` - Parallel summation
- `examples/fibonacci.bend` - Parallel Fibonacci
- `examples/matrix_ops.bend` - Matrix operations
- `examples/tree_operations.bend` - Tree algorithms

## Troubleshooting
- **CUDA errors**: Ensure WSL2 has CUDA access: `nvidia-smi` in WSL
- **Compilation errors**: Check Rust installation: `rustc --version`  
- **Performance issues**: Use CUDA backend for large computations

## RTX 5070 Ti Specifications
- **CUDA Cores**: 8960 (70 multiprocessors × 128 cores)
- **Compute Capability**: sm_120 (Blackwell architecture)
- **Memory**: 16GB GDDR7 with 896 GB/s bandwidth
- **Expected Performance**: 37-48 TFLOPS for parallel workloads
