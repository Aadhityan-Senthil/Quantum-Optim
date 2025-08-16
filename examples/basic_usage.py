#!/usr/bin/env python3
"""
Q-Optim Basic Usage Example

This example demonstrates the key capabilities of the Q-Optim framework
including Max-Cut, Portfolio Optimization, and TSP problems.
"""

import numpy as np
import networkx as nx
from qoptim import QOptimFramework, OptimizationProblem, ProblemType, Variable


def example_max_cut():
    """Demonstrate Max-Cut problem solving."""
    print("=" * 60)
    print("MAX-CUT PROBLEM EXAMPLE")
    print("=" * 60)
    
    # Create a graph with 6 nodes
    G = nx.Graph()
    edges = [(0, 1, {'weight': 1.0}), (1, 2, {'weight': 1.5}), (2, 3, {'weight': 2.0}), 
             (3, 0, {'weight': 1.2}), (0, 2, {'weight': 0.8}), (1, 3, {'weight': 1.1})]
    G.add_edges_from(edges)
    
    print(f"Graph: {G.number_of_nodes()} nodes, {G.number_of_edges()} edges")
    
    # Create optimization problem
    problem = OptimizationProblem("max_cut_6_nodes", ProblemType.MAX_CUT)
    problem.set_graph(G)
    
    # Add binary variables for each node
    for i in range(G.number_of_nodes()):
        var = Variable(f"x_{i}", "binary", 0, 1)
        problem.add_variable(var)
    
    # Set objective function for Max-Cut
    def max_cut_objective(vars_dict):
        """Max-Cut objective: maximize edges between different partitions"""
        total_cut = 0
        for i, j in G.edges():
            if f"x_{i}" in vars_dict and f"x_{j}" in vars_dict:
                total_cut += (vars_dict[f"x_{i}"] - vars_dict[f"x_{j}"]) ** 2
        return -total_cut  # Negative because we want to maximize
    
    problem.set_objective(max_cut_objective)
    
    # Initialize framework
    framework = QOptimFramework()
    
    # Solve with multiple methods
    solution = framework.solve(
        problem,
        methods=['qaoa', 'simulated_annealing', 'genetic_algorithm'],
        use_ai_preprocessing=True,
        benchmark_classical=True,
        max_parallel_workers=4
    )
    
    print(f"\nResults:")
    print(f"Best cut value: {-solution.objective_value:.2f}")  # Convert back from minimization
    print(f"Node assignments: {solution.variables}")
    print(f"Solver: {solution.solver_type.value}")
    print(f"Status: {solution.status.value}")
    print(f"Execution time: {solution.metadata.execution_time:.4f}s")
    print(f"Quantum advantage: {solution.quantum_advantage}")
    
    if solution.improvement_over_classical:
        print(f"Improvement over classical: {solution.improvement_over_classical:.2f}%")
    
    return solution


def example_portfolio_optimization():
    """Demonstrate Portfolio Optimization."""
    print("\n" + "=" * 60)
    print("PORTFOLIO OPTIMIZATION EXAMPLE")
    print("=" * 60)
    
    # Portfolio data for 4 assets
    expected_returns = np.array([0.10, 0.12, 0.15, 0.08])
    covariance_matrix = np.array([
        [0.02, 0.005, 0.01, 0.002],
        [0.005, 0.03, 0.008, 0.004],
        [0.01, 0.008, 0.04, 0.006],
        [0.002, 0.004, 0.006, 0.015]
    ])
    risk_aversion = 2.0
    
    print(f"Assets: {len(expected_returns)}")
    print(f"Expected returns: {expected_returns}")
    print(f"Risk aversion: {risk_aversion}")
    
    # Create portfolio problem
    problem = OptimizationProblem("portfolio_4_assets", ProblemType.PORTFOLIO)
    problem.set_data('expected_returns', expected_returns)
    problem.set_data('covariance_matrix', covariance_matrix)
    problem.set_data('risk_aversion', risk_aversion)
    
    # Add weight variables
    for i in range(len(expected_returns)):
        var = Variable(f"w_{i}", "continuous", 0.0, 1.0)
        problem.add_variable(var)
    
    # Set objective function for Portfolio Optimization
    def portfolio_objective(vars_dict):
        """Portfolio objective: minimize risk - expected return"""
        weights = np.array([vars_dict.get(f"w_{i}", 0) for i in range(len(expected_returns))])
        expected_return = np.dot(expected_returns, weights)
        portfolio_risk = np.dot(weights, np.dot(covariance_matrix, weights))
        return risk_aversion * portfolio_risk - expected_return
    
    problem.set_objective(portfolio_objective)
    
    # Initialize framework
    framework = QOptimFramework()
    
    # Solve using VQE
    solution = framework.solve(
        problem,
        methods=['vqe', 'exact'],
        use_ai_preprocessing=True,
        benchmark_classical=True
    )
    
    print(f"\nResults:")
    if solution.variables:
        weights = np.array(list(solution.variables.values()))
        expected_return = np.dot(expected_returns, weights)
        portfolio_risk = np.sqrt(np.dot(weights, np.dot(covariance_matrix, weights)))
        
        print(f"Optimal weights: {weights}")
        print(f"Expected return: {expected_return:.4f}")
        print(f"Portfolio risk: {portfolio_risk:.4f}")
        print(f"Sharpe ratio: {expected_return/portfolio_risk:.4f}")
    
    print(f"Solver: {solution.solver_type.value}")
    print(f"Status: {solution.status.value}")
    print(f"Execution time: {solution.metadata.execution_time:.4f}s")
    
    return solution


def example_knapsack():
    """Demonstrate Knapsack problem."""
    print("\n" + "=" * 60)
    print("KNAPSACK PROBLEM EXAMPLE")
    print("=" * 60)
    
    # Knapsack data
    weights = [2, 3, 4, 5, 6]
    values = [3, 4, 5, 6, 7]
    capacity = 10
    
    print(f"Items: {len(weights)}")
    print(f"Weights: {weights}")
    print(f"Values: {values}")
    print(f"Capacity: {capacity}")
    
    # Create knapsack problem
    problem = OptimizationProblem("knapsack_5_items", ProblemType.KNAPSACK)
    problem.set_data('weights', weights)
    problem.set_data('values', values)
    problem.set_data('capacity', capacity)
    
    # Add binary variables for each item
    for i in range(len(weights)):
        var = Variable(f"x_{i}", "binary", 0, 1)
        problem.add_variable(var)
    
    # Initialize framework
    framework = QOptimFramework()
    
    # Solve with multiple methods
    solution = framework.solve(
        problem,
        methods=['qaoa', 'exact', 'genetic_algorithm'],
        use_ai_preprocessing=False,  # Small problem doesn't need preprocessing
        benchmark_classical=True
    )
    
    print(f"\nResults:")
    if solution.variables:
        selected_items = [i for i, var in enumerate(solution.variables.values()) if var > 0.5]
        total_weight = sum(weights[i] for i in selected_items)
        total_value = sum(values[i] for i in selected_items)
        
        print(f"Selected items: {selected_items}")
        print(f"Total weight: {total_weight}/{capacity}")
        print(f"Total value: {total_value}")
        print(f"Efficiency: {total_value/total_weight:.2f} value/weight")
    
    print(f"Solver: {solution.solver_type.value}")
    print(f"Status: {solution.status.value}")
    print(f"Execution time: {solution.metadata.execution_time:.4f}s")
    
    return solution


def framework_performance_demo():
    """Demonstrate framework performance monitoring."""
    print("\n" + "=" * 60)
    print("FRAMEWORK PERFORMANCE MONITORING")
    print("=" * 60)
    
    framework = QOptimFramework()
    
    # Solve multiple small problems to generate metrics
    for i in range(3):
        # Create a small random Max-Cut problem
        G = nx.erdos_renyi_graph(n=6, p=0.5, seed=42+i)
        problem = OptimizationProblem(f"random_maxcut_{i}", ProblemType.MAX_CUT)
        problem.set_graph(G)
        
        for node in G.nodes():
            var = Variable(f"x_{node}", "binary", 0, 1)
            problem.add_variable(var)
        
        # Set objective function for Max-Cut
        def max_cut_objective(vars_dict):
            total_cut = 0
            for i, j in G.edges():
                if f"x_{i}" in vars_dict and f"x_{j}" in vars_dict:
                    total_cut += (vars_dict[f"x_{i}"] - vars_dict[f"x_{j}"]) ** 2
            return -total_cut
        
        problem.set_objective(max_cut_objective)
        
        # Solve quickly
        solution = framework.solve(problem, methods=['simulated_annealing'])
        print(f"Problem {i+1}: Objective = {solution.objective_value:.2f}, Time = {solution.metadata.execution_time:.4f}s")
    
    # Get performance metrics
    metrics = framework.get_performance_metrics()
    
    print(f"\nFramework Performance Summary:")
    print(f"Total problems solved: {metrics['total_problems_solved']}")
    print(f"Cached solutions: {metrics['cached_solutions']}")
    print(f"Average solve time: {metrics['average_solve_time']:.4f}s")
    print(f"Success rate: {metrics['success_rate']:.2%}")
    print(f"Quantum advantage rate: {metrics['quantum_advantage_rate']:.2%}")


def main():
    """Run all examples."""
    print("Q-OPTIM FRAMEWORK DEMONSTRATION")
    print("This demo showcases the key capabilities of Q-Optim")
    print("for hybrid quantum-classical optimization.")
    
    # Example 1: Max-Cut Problem
    example_max_cut()
    
    # Example 2: Portfolio Optimization
    example_portfolio_optimization()
    
    # Example 3: Knapsack Problem
    example_knapsack()
    
    # Framework Performance Demo
    framework_performance_demo()
    
    print("\n" + "=" * 60)
    print("DEMONSTRATION COMPLETE")
    print("=" * 60)
    print("Q-Optim successfully demonstrated hybrid quantum-classical")
    print("optimization capabilities across multiple problem domains.")
    print("\nFor more examples, see the examples/ directory.")
    print("For full documentation, visit: https://qoptim.readthedocs.io")


if __name__ == "__main__":
    main()
