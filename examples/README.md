# Q-Optim Examples

This directory contains comprehensive examples demonstrating the capabilities of the Q-Optim hybrid quantum-classical optimization framework. Each example showcases different problem types, solver combinations, and optimization strategies.

## Available Examples

### 1. Basic Usage Example (`basic_usage.py`)

**Description:** Introductory example covering the fundamentals of the Q-Optim framework.

**Problems Covered:**
- Max-Cut optimization
- Portfolio optimization
- Knapsack problem

**Features Demonstrated:**
- Problem setup and variable definition
- Solving with multiple methods (quantum and classical)
- Result analysis and comparison
- Performance metrics

**Usage:**
```bash
python examples/basic_usage.py
```

### 2. Traveling Salesman Problem (`tsp_example.py`)

**Description:** Comprehensive TSP solving demonstration with visualization and scalability testing.

**Problems Covered:**
- Small TSP instances (5 cities)
- Medium TSP instances (10 cities)
- Scalability testing (4-10 cities)

**Features Demonstrated:**
- Random TSP instance generation
- Distance matrix calculation
- Tour visualization (with matplotlib)
- Quantum vs classical comparison
- Optimization strategy benchmarking

**Usage:**
```bash
python examples/tsp_example.py
```

**Dependencies:** `matplotlib` for visualization (optional)

### 3. Job Scheduling (`scheduling_example.py`)

**Description:** Job scheduling optimization for various scenarios including single-machine, multi-machine, and resource-constrained scheduling.

**Problems Covered:**
- Single-machine scheduling (minimize tardiness)
- Multi-machine scheduling (load balancing)
- Resource-constrained scheduling (CPU, memory, GPU)

**Features Demonstrated:**
- Job and machine modeling
- Scheduling metrics evaluation (makespan, tardiness)
- Resource constraint handling
- Scalability analysis
- Multiple objective functions

**Usage:**
```bash
python examples/scheduling_example.py
```

### 4. Graph Coloring (`graph_coloring_example.py`)

**Description:** Graph vertex coloring optimization with practical applications and graph structure analysis.

**Problems Covered:**
- Basic graph coloring (cycle, random, complete, bipartite graphs)
- Register allocation (conflict graph coloring)
- Map coloring (planar graph coloring)
- Course scheduling (time slot assignment)

**Features Demonstrated:**
- Graph generation and analysis
- Chromatic number estimation
- Graph structure impact on difficulty
- Specialized applications
- Visualization support (with NetworkX/matplotlib)

**Usage:**
```bash
python examples/graph_coloring_example.py
```

**Dependencies:** `networkx`, `matplotlib` for visualization (optional)

## Running Examples

### Prerequisites

Ensure you have the Q-Optim framework installed:

```bash
pip install -e .
```

### Optional Dependencies

For full visualization capabilities, install additional packages:

```bash
pip install matplotlib networkx
```

### Individual Examples

Run any example directly:

```bash
python examples/<example_name>.py
```

### All Examples

To run all examples in sequence:

```bash
python -m examples.basic_usage
python -m examples.tsp_example
python -m examples.scheduling_example  
python -m examples.graph_coloring_example
```

## Example Structure

Each example follows a consistent structure:

1. **Problem Generation**: Create problem instances with configurable parameters
2. **Problem Modeling**: Convert to Q-Optim optimization problems
3. **Solving**: Apply multiple solvers and configurations
4. **Analysis**: Compare results, performance, and solution quality
5. **Visualization**: Display results and insights (when applicable)

## Common Features

All examples demonstrate:

- **Multiple Solver Comparison**: Quantum (QAOA) vs Classical (SA, GA) approaches
- **AI Preprocessing**: Enhanced optimization with neural networks and heuristics
- **Scalability Testing**: Performance across different problem sizes
- **Benchmarking**: Detailed performance metrics and timing
- **Error Handling**: Graceful handling of missing dependencies or failures

## Problem Types Supported

The examples cover the main problem categories supported by Q-Optim:

| Problem Type | Example | Description |
|--------------|---------|-------------|
| MAX_CUT | basic_usage.py | Graph partitioning optimization |
| PORTFOLIO | basic_usage.py | Financial portfolio optimization |
| KNAPSACK | basic_usage.py | Constrained resource allocation |
| TSP | tsp_example.py | Traveling salesman routing |
| SCHEDULING | scheduling_example.py | Job and resource scheduling |
| GRAPH_COLORING | graph_coloring_example.py | Graph vertex coloring |

## Solver Methods Demonstrated

Each example showcases different solver combinations:

### Quantum Solvers
- **QAOA**: Quantum Approximate Optimization Algorithm
- **VQE**: Variational Quantum Eigensolver (portfolio optimization)
- **Grover**: Quantum search (specific applications)

### Classical Solvers
- **Simulated Annealing**: Probabilistic optimization
- **Genetic Algorithm**: Evolutionary optimization
- **Exact Solvers**: OR-Tools, CVXPY (small instances)

### AI-Enhanced Features
- **Heuristic Neural Networks**: Problem-specific learning
- **Graph Neural Networks**: Graph structure optimization
- **Reinforcement Learning**: Initial solution generation

## Performance Metrics

Examples track comprehensive performance metrics:

- **Objective Value**: Solution quality
- **Execution Time**: Solver performance
- **Success Rate**: Solution feasibility
- **Quantum Advantage**: When quantum solvers outperform classical
- **Convergence**: Solution improvement over time

## Customization

Examples can be customized by modifying:

- **Problem Parameters**: Size, complexity, constraints
- **Solver Configuration**: Methods, preprocessing, benchmarking
- **Output Options**: Verbosity, visualization, metrics
- **Random Seeds**: For reproducible results

## Troubleshooting

### Common Issues

1. **Missing Dependencies**: Install optional packages for full functionality
2. **Quantum Backend**: Ensure quantum simulators are available
3. **Memory Limits**: Large problems may require scaling down
4. **Visualization**: Install matplotlib/networkx for graphical output

### Performance Notes

- **Small Problems** (< 10 variables): All methods work well
- **Medium Problems** (10-50 variables): Classical methods recommended
- **Large Problems** (> 50 variables): Heuristic methods only
- **Quantum Advantage**: Most apparent for specific problem structures

## Contributing

To add new examples:

1. Follow the established structure and naming conventions
2. Include comprehensive documentation and comments
3. Add appropriate error handling and dependency checks
4. Update this README with the new example description

## Further Reading

- [Q-Optim Documentation](../README.md)
- [Core Framework Guide](../docs/framework.md)
- [Solver Configuration](../docs/solvers.md)
- [AI Preprocessing](../docs/ai_features.md)
