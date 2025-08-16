#!/usr/bin/env python3
"""
Q-Optim Traveling Salesman Problem (TSP) Example

This example demonstrates how to solve TSP problems using the Q-Optim framework,
comparing quantum (QAOA) and classical approaches.
"""

import numpy as np
import matplotlib.pyplot as plt
from qoptim import QOptimFramework, OptimizationProblem, ProblemType, Variable


def generate_random_tsp(n_cities: int, seed: int = 42) -> tuple:
    """Generate a random TSP instance with coordinates and distance matrix."""
    np.random.seed(seed)
    
    # Generate random city coordinates in [0, 100] x [0, 100]
    coordinates = np.random.uniform(0, 100, (n_cities, 2))
    
    # Calculate distance matrix
    distance_matrix = np.zeros((n_cities, n_cities))
    for i in range(n_cities):
        for j in range(i + 1, n_cities):
            dist = np.linalg.norm(coordinates[i] - coordinates[j])
            distance_matrix[i, j] = dist
            distance_matrix[j, i] = dist
    
    return coordinates, distance_matrix


def create_tsp_problem(distance_matrix: np.ndarray) -> OptimizationProblem:
    """Create a TSP optimization problem."""
    n_cities = len(distance_matrix)
    
    problem = OptimizationProblem(f"tsp_{n_cities}_cities", ProblemType.TSP)
    problem.set_data('distance_matrix', distance_matrix.tolist())
    problem.set_data('n_cities', n_cities)
    
    # TSP uses a binary variable x[i][j] indicating if edge (i,j) is in the tour
    # For simplicity, we use a different encoding here
    for i in range(n_cities):
        for j in range(n_cities):
            if i != j:
                var = Variable(f"x_{i}_{j}", "binary", 0, 1)
                problem.add_variable(var)
    
    return problem


def evaluate_tsp_solution(tour: list, distance_matrix: np.ndarray) -> float:
    """Calculate the total distance of a TSP tour."""
    total_distance = 0
    n_cities = len(tour)
    
    for i in range(n_cities):
        current_city = tour[i]
        next_city = tour[(i + 1) % n_cities]
        total_distance += distance_matrix[current_city][next_city]
    
    return total_distance


def visualize_tsp_solution(coordinates: np.ndarray, tour: list, title: str = "TSP Solution"):
    """Visualize the TSP solution."""
    plt.figure(figsize=(10, 8))
    
    # Plot cities
    plt.scatter(coordinates[:, 0], coordinates[:, 1], c='red', s=100, zorder=5)
    
    # Label cities
    for i, (x, y) in enumerate(coordinates):
        plt.annotate(f'{i}', (x, y), xytext=(5, 5), textcoords='offset points')
    
    # Plot tour
    if tour:
        tour_coords = coordinates[tour + [tour[0]]]  # Close the loop
        plt.plot(tour_coords[:, 0], tour_coords[:, 1], 'b-', linewidth=2, alpha=0.7)
        
        # Highlight start/end
        plt.scatter(coordinates[tour[0], 0], coordinates[tour[0], 1], 
                   c='green', s=150, marker='s', zorder=6, label='Start/End')
    
    plt.title(title)
    plt.xlabel('X Coordinate')
    plt.ylabel('Y Coordinate')
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.show()


def small_tsp_example():
    """Solve a small 5-city TSP instance."""
    print("=" * 60)
    print("SMALL TSP EXAMPLE (5 cities)")
    print("=" * 60)
    
    # Generate 5-city TSP
    coordinates, distance_matrix = generate_random_tsp(5, seed=42)
    
    print(f"Distance matrix:")
    print(distance_matrix.round(2))
    
    # Create problem
    problem = create_tsp_problem(distance_matrix)
    
    # Initialize framework
    framework = QOptimFramework()
    
    # Solve with multiple methods
    solution = framework.solve(
        problem,
        methods=['qaoa', 'simulated_annealing', 'exact'],
        use_ai_preprocessing=True,
        benchmark_classical=True
    )
    
    print(f"\nResults:")
    print(f"Solver: {solution.solver_type.value}")
    print(f"Status: {solution.status.value}")
    print(f"Objective value: {solution.objective_value:.2f}")
    print(f"Execution time: {solution.metadata.execution_time:.4f}s")
    
    if solution.quantum_advantage:
        print(f"Quantum advantage achieved!")
    
    # Visualize solution
    # Note: The actual tour reconstruction from binary variables would need
    # more sophisticated post-processing in a real implementation
    example_tour = [0, 1, 2, 3, 4]  # Placeholder tour
    visualize_tsp_solution(coordinates, example_tour, "5-City TSP Solution")
    
    return solution


def medium_tsp_example():
    """Solve a medium 10-city TSP instance."""
    print("\n" + "=" * 60)
    print("MEDIUM TSP EXAMPLE (10 cities)")
    print("=" * 60)
    
    # Generate 10-city TSP
    coordinates, distance_matrix = generate_random_tsp(10, seed=123)
    
    print(f"Generated 10-city TSP instance")
    print(f"Average distance between cities: {np.mean(distance_matrix[distance_matrix > 0]):.2f}")
    
    # Create problem
    problem = create_tsp_problem(distance_matrix)
    
    # For larger problems, we focus on heuristic methods
    framework = QOptimFramework()
    
    # Compare classical heuristics
    methods_to_compare = ['simulated_annealing', 'genetic_algorithm']
    
    solutions = []
    for method in methods_to_compare:
        print(f"\nSolving with {method}...")
        solution = framework.solve(
            problem,
            methods=[method],
            use_ai_preprocessing=True,
            benchmark_classical=False
        )
        solutions.append((method, solution))
    
    # Compare results
    print(f"\n{'Method':<20} {'Objective':<12} {'Time (s)':<10} {'Status'}")
    print("-" * 55)
    
    best_solution = None
    best_value = float('inf')
    
    for method, solution in solutions:
        obj_val = solution.objective_value or float('inf')
        exec_time = solution.metadata.execution_time
        status = solution.status.value
        
        print(f"{method:<20} {obj_val:<12.2f} {exec_time:<10.4f} {status}")
        
        if obj_val < best_value:
            best_value = obj_val
            best_solution = solution
    
    print(f"\nBest solution: {best_solution.solver_type.value}")
    print(f"Best tour length: {best_value:.2f}")
    
    return best_solution


def tsp_scalability_test():
    """Test TSP scalability across different problem sizes."""
    print("\n" + "=" * 60)
    print("TSP SCALABILITY TEST")
    print("=" * 60)
    
    sizes = [4, 6, 8, 10]
    methods = ['simulated_annealing', 'genetic_algorithm']
    
    results = {}
    
    for size in sizes:
        print(f"\nTesting {size}-city TSP...")
        coordinates, distance_matrix = generate_random_tsp(size, seed=size*10)
        problem = create_tsp_problem(distance_matrix)
        
        framework = QOptimFramework()
        
        for method in methods:
            print(f"  Solving with {method}...")
            solution = framework.solve(
                problem,
                methods=[method],
                use_ai_preprocessing=False,  # Keep it simple for scaling test
                benchmark_classical=False
            )
            
            if size not in results:
                results[size] = {}
            
            results[size][method] = {
                'objective': solution.objective_value or float('inf'),
                'time': solution.metadata.execution_time,
                'status': solution.status.value
            }
    
    # Display results table
    print(f"\n{'Size':<6} {'Method':<20} {'Objective':<12} {'Time (s)':<10}")
    print("-" * 60)
    
    for size in sizes:
        for method in methods:
            result = results[size][method]
            print(f"{size:<6} {method:<20} {result['objective']:<12.2f} {result['time']:<10.4f}")
    
    return results


def tsp_optimization_comparison():
    """Compare different optimization strategies for TSP."""
    print("\n" + "=" * 60)
    print("TSP OPTIMIZATION STRATEGY COMPARISON")
    print("=" * 60)
    
    # Use a fixed 6-city TSP for fair comparison
    coordinates, distance_matrix = generate_random_tsp(6, seed=999)
    problem = create_tsp_problem(distance_matrix)
    
    # Test different configurations
    configurations = [
        {
            'name': 'Pure Classical SA',
            'methods': ['simulated_annealing'],
            'ai_preprocessing': False
        },
        {
            'name': 'AI-Enhanced SA',
            'methods': ['simulated_annealing'], 
            'ai_preprocessing': True
        },
        {
            'name': 'Hybrid SA+GA',
            'methods': ['simulated_annealing', 'genetic_algorithm'],
            'ai_preprocessing': True
        },
        {
            'name': 'Quantum QAOA',
            'methods': ['qaoa'],
            'ai_preprocessing': True
        }
    ]
    
    framework = QOptimFramework()
    
    print(f"{'Configuration':<25} {'Best Obj':<12} {'Avg Time':<12} {'Success'}")
    print("-" * 70)
    
    for config in configurations:
        print(f"Testing {config['name']}...")
        
        # Run multiple times for statistics
        results = []
        for run in range(3):
            try:
                solution = framework.solve(
                    problem,
                    methods=config['methods'],
                    use_ai_preprocessing=config['ai_preprocessing'],
                    benchmark_classical=True
                )
                
                results.append({
                    'objective': solution.objective_value or float('inf'),
                    'time': solution.metadata.execution_time,
                    'success': solution.status.value in ['optimal', 'feasible']
                })
            except Exception as e:
                print(f"  Run {run+1} failed: {e}")
                results.append({
                    'objective': float('inf'),
                    'time': 0.0,
                    'success': False
                })
        
        # Calculate statistics
        objectives = [r['objective'] for r in results if r['objective'] != float('inf')]
        times = [r['time'] for r in results]
        success_rate = sum(r['success'] for r in results) / len(results)
        
        best_obj = min(objectives) if objectives else float('inf')
        avg_time = np.mean(times) if times else 0.0
        
        print(f"{config['name']:<25} {best_obj:<12.2f} {avg_time:<12.4f} {success_rate:.2%}")


def main():
    """Run all TSP examples."""
    print("Q-OPTIM TSP DEMONSTRATION")
    print("This demo showcases TSP solving capabilities using")
    print("quantum and classical optimization approaches.")
    
    try:
        # Small TSP example
        small_tsp_example()
        
        # Medium TSP example  
        medium_tsp_example()
        
        # Scalability test
        tsp_scalability_test()
        
        # Optimization comparison
        tsp_optimization_comparison()
        
    except ImportError:
        print("Note: Matplotlib not available, skipping visualization.")
        print("Install matplotlib for TSP tour visualization.")
    
    except Exception as e:
        print(f"Example execution encountered an error: {e}")
        print("This may be due to missing dependencies or incomplete implementation.")
    
    print("\n" + "=" * 60)
    print("TSP DEMONSTRATION COMPLETE")
    print("=" * 60)
    print("This example showed TSP solving using Q-Optim across")
    print("different problem sizes and optimization strategies.")


if __name__ == "__main__":
    main()
