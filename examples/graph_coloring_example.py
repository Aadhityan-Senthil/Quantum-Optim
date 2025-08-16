#!/usr/bin/env python3
"""
Q-Optim Graph Coloring Example

This example demonstrates how to solve graph coloring problems using the Q-Optim framework,
including vertex coloring, edge coloring, and applications like register allocation and scheduling.
"""

import numpy as np
import random
from typing import List, Dict, Tuple, Set
from qoptim import QOptimFramework, OptimizationProblem, ProblemType, Variable


class Graph:
    """Represents an undirected graph for coloring problems."""
    
    def __init__(self, n_vertices: int):
        self.n_vertices = n_vertices
        self.edges = set()
        self.adjacency_list = {i: set() for i in range(n_vertices)}
    
    def add_edge(self, u: int, v: int):
        """Add an edge between vertices u and v."""
        if u != v:  # No self-loops
            self.edges.add((min(u, v), max(u, v)))
            self.adjacency_list[u].add(v)
            self.adjacency_list[v].add(u)
    
    def get_degree(self, vertex: int) -> int:
        """Get the degree of a vertex."""
        return len(self.adjacency_list[vertex])
    
    def get_neighbors(self, vertex: int) -> Set[int]:
        """Get neighbors of a vertex."""
        return self.adjacency_list[vertex].copy()
    
    def chromatic_number_upper_bound(self) -> int:
        """Get an upper bound for the chromatic number (max degree + 1)."""
        return max(self.get_degree(v) for v in range(self.n_vertices)) + 1 if self.n_vertices > 0 else 0
    
    def __repr__(self):
        return f"Graph({self.n_vertices} vertices, {len(self.edges)} edges)"


def generate_random_graph(n_vertices: int, edge_probability: float = 0.3, seed: int = 42) -> Graph:
    """Generate a random graph using Erdős–Rényi model."""
    random.seed(seed)
    graph = Graph(n_vertices)
    
    for i in range(n_vertices):
        for j in range(i + 1, n_vertices):
            if random.random() < edge_probability:
                graph.add_edge(i, j)
    
    return graph


def generate_cycle_graph(n_vertices: int) -> Graph:
    """Generate a cycle graph."""
    graph = Graph(n_vertices)
    for i in range(n_vertices):
        graph.add_edge(i, (i + 1) % n_vertices)
    return graph


def generate_complete_graph(n_vertices: int) -> Graph:
    """Generate a complete graph."""
    graph = Graph(n_vertices)
    for i in range(n_vertices):
        for j in range(i + 1, n_vertices):
            graph.add_edge(i, j)
    return graph


def generate_bipartite_graph(n1: int, n2: int, edge_probability: float = 0.5, seed: int = 42) -> Graph:
    """Generate a random bipartite graph."""
    random.seed(seed)
    graph = Graph(n1 + n2)
    
    # Add edges between the two partitions
    for i in range(n1):
        for j in range(n1, n1 + n2):
            if random.random() < edge_probability:
                graph.add_edge(i, j)
    
    return graph


def create_graph_coloring_problem(graph: Graph, max_colors: int = None) -> OptimizationProblem:
    """Create a graph coloring optimization problem."""
    if max_colors is None:
        max_colors = graph.chromatic_number_upper_bound()
    
    problem_name = f"graph_coloring_{graph.n_vertices}v_{len(graph.edges)}e"
    problem = OptimizationProblem(problem_name, ProblemType.GRAPH_COLORING)
    
    # Store graph data
    problem.set_data('n_vertices', graph.n_vertices)
    problem.set_data('edges', list(graph.edges))
    problem.set_data('max_colors', max_colors)
    problem.set_data('adjacency_list', {k: list(v) for k, v in graph.adjacency_list.items()})
    
    # Add coloring variables: x[v][c] = 1 if vertex v gets color c
    for v in range(graph.n_vertices):
        for c in range(max_colors):
            var = Variable(f"x_{v}_{c}", "binary", 0, 1)
            problem.add_variable(var)
    
    return problem


def evaluate_coloring(graph: Graph, coloring: Dict[int, int]) -> Dict:
    """Evaluate a graph coloring solution."""
    metrics = {
        'is_valid': True,
        'colors_used': 0,
        'conflicts': 0,
        'chromatic_number': 0
    }
    
    # Check if coloring is valid (no adjacent vertices have the same color)
    for u, v in graph.edges:
        if coloring.get(u) == coloring.get(v):
            metrics['conflicts'] += 1
            metrics['is_valid'] = False
    
    # Count colors used
    colors_used = set(coloring.values())
    metrics['colors_used'] = len(colors_used)
    metrics['chromatic_number'] = len(colors_used) if metrics['is_valid'] else float('inf')
    
    return metrics


def visualize_coloring(graph: Graph, coloring: Dict[int, int]):
    """Visualize graph coloring (requires matplotlib)."""
    try:
        import matplotlib.pyplot as plt
        import matplotlib.colors as mcolors
        import networkx as nx
        
        # Create NetworkX graph
        G = nx.Graph()
        G.add_nodes_from(range(graph.n_vertices))
        G.add_edges_from(graph.edges)
        
        # Set up colors
        color_names = list(mcolors.TABLEAU_COLORS.keys())
        node_colors = [color_names[coloring.get(node, 0) % len(color_names)] 
                      for node in G.nodes()]
        
        # Draw graph
        plt.figure(figsize=(12, 8))
        pos = nx.spring_layout(G, seed=42)
        nx.draw(G, pos, node_color=node_colors, with_labels=True, 
                node_size=500, font_size=12, font_weight='bold')
        
        plt.title(f"Graph Coloring ({len(set(coloring.values()))} colors)")
        plt.axis('off')
        plt.tight_layout()
        plt.show()
        
    except ImportError:
        print("Matplotlib and NetworkX not available for visualization")


def small_graph_coloring_example():
    """Solve small graph coloring problems."""
    print("=" * 60)
    print("SMALL GRAPH COLORING EXAMPLES")
    print("=" * 60)
    
    # Test different graph types
    test_graphs = [
        ("Cycle Graph (6 vertices)", generate_cycle_graph(6)),
        ("Random Graph (8 vertices)", generate_random_graph(8, 0.4, 42)),
        ("Complete Graph (5 vertices)", generate_complete_graph(5)),
        ("Bipartite Graph (4+4 vertices)", generate_bipartite_graph(4, 4, 0.6, 42))
    ]
    
    framework = QOptimFramework()
    
    for graph_name, graph in test_graphs:
        print(f"\n{graph_name}")
        print(f"Graph: {graph}")
        print(f"Upper bound for chromatic number: {graph.chromatic_number_upper_bound()}")
        
        # Create problem
        problem = create_graph_coloring_problem(graph, max_colors=graph.chromatic_number_upper_bound())
        
        # Solve with quantum and classical methods
        try:
            solution = framework.solve(
                problem,
                methods=['qaoa', 'simulated_annealing'],
                use_ai_preprocessing=True,
                benchmark_classical=True
            )
            
            print(f"  Best solver: {solution.solver_type.value}")
            print(f"  Status: {solution.status.value}")
            print(f"  Objective: {solution.objective_value:.2f}")
            print(f"  Time: {solution.metadata.execution_time:.4f}s")
            
            if hasattr(solution, 'quantum_advantage') and solution.quantum_advantage:
                print(f"  Quantum advantage achieved!")
        
        except Exception as e:
            print(f"  Solving failed: {e}")


def graph_coloring_scalability_test():
    """Test graph coloring scalability."""
    print("\n" + "=" * 60)
    print("GRAPH COLORING SCALABILITY TEST")
    print("=" * 60)
    
    vertex_counts = [6, 8, 10, 12]
    methods = ['simulated_annealing', 'genetic_algorithm', 'qaoa']
    
    results = {}
    
    for n_vertices in vertex_counts:
        print(f"\nTesting {n_vertices}-vertex random graph...")
        graph = generate_random_graph(n_vertices, 0.3, seed=n_vertices*10)
        
        print(f"  Graph has {len(graph.edges)} edges")
        print(f"  Chromatic number upper bound: {graph.chromatic_number_upper_bound()}")
        
        problem = create_graph_coloring_problem(graph)
        framework = QOptimFramework()
        
        for method in methods:
            print(f"  Solving with {method}...")
            try:
                solution = framework.solve(
                    problem,
                    methods=[method],
                    use_ai_preprocessing=False,
                    benchmark_classical=False
                )
                
                if n_vertices not in results:
                    results[n_vertices] = {}
                
                results[n_vertices][method] = {
                    'objective': solution.objective_value or float('inf'),
                    'time': solution.metadata.execution_time,
                    'status': solution.status.value
                }
            
            except Exception as e:
                print(f"    Failed: {e}")
                if n_vertices not in results:
                    results[n_vertices] = {}
                results[n_vertices][method] = {
                    'objective': float('inf'),
                    'time': 0.0,
                    'status': 'failed'
                }
    
    # Display results
    print(f"\n{'Vertices':<10} {'Method':<20} {'Colors':<8} {'Time (s)':<10}")
    print("-" * 60)
    
    for n_vertices in vertex_counts:
        for method in methods:
            if n_vertices in results and method in results[n_vertices]:
                result = results[n_vertices][method]
                obj_val = result['objective']
                colors = int(obj_val) if obj_val != float('inf') else 'inf'
                print(f"{n_vertices:<10} {method:<20} {colors:<8} {result['time']:<10.4f}")
    
    return results


def specialized_graph_problems():
    """Demonstrate specialized graph coloring problems."""
    print("\n" + "=" * 60)
    print("SPECIALIZED GRAPH COLORING PROBLEMS")
    print("=" * 60)
    
    framework = QOptimFramework()
    
    # Register allocation simulation (conflict graph)
    print("\nRegister Allocation Example:")
    print("Simulating register allocation with variable conflicts")
    
    # Create a conflict graph for variables
    conflict_graph = Graph(8)  # 8 variables
    # Add conflicts (variables that can't share the same register)
    conflicts = [(0,1), (0,2), (1,3), (2,3), (2,4), (3,5), (4,5), (4,6), (5,7), (6,7)]
    for u, v in conflicts:
        conflict_graph.add_edge(u, v)
    
    print(f"  Variables (vertices): {conflict_graph.n_vertices}")
    print(f"  Conflicts (edges): {len(conflict_graph.edges)}")
    
    problem = create_graph_coloring_problem(conflict_graph, max_colors=4)
    problem.set_data('application', 'register_allocation')
    
    solution = framework.solve(
        problem,
        methods=['simulated_annealing'],
        use_ai_preprocessing=True
    )
    
    print(f"  Registers needed: {int(solution.objective_value or float('inf'))}")
    print(f"  Solution time: {solution.metadata.execution_time:.4f}s")
    
    # Map coloring example (planar graph)
    print("\nMap Coloring Example:")
    print("Creating a planar graph representing map regions")
    
    # Create a simple planar graph (like a map)
    map_graph = Graph(7)
    # Add edges representing adjacent regions
    map_edges = [(0,1), (0,2), (0,3), (1,2), (1,4), (2,3), (2,4), (2,5), (3,5), (4,5), (5,6)]
    for u, v in map_edges:
        map_graph.add_edge(u, v)
    
    print(f"  Regions: {map_graph.n_vertices}")
    print(f"  Borders: {len(map_graph.edges)}")
    
    problem = create_graph_coloring_problem(map_graph, max_colors=4)
    problem.set_data('application', 'map_coloring')
    
    solution = framework.solve(
        problem,
        methods=['genetic_algorithm'],
        use_ai_preprocessing=True
    )
    
    print(f"  Colors needed: {int(solution.objective_value or float('inf'))}")
    print(f"  Solution time: {solution.metadata.execution_time:.4f}s")
    
    # Course scheduling (time slot coloring)
    print("\nCourse Scheduling Example:")
    print("Scheduling courses with conflict constraints")
    
    # Create conflict graph for courses
    course_graph = Graph(10)  # 10 courses
    # Add conflicts (courses that can't be scheduled at the same time)
    course_conflicts = [(0,1), (0,3), (1,2), (1,4), (2,5), (3,4), (3,6), 
                       (4,5), (4,7), (5,8), (6,7), (7,8), (7,9), (8,9)]
    for u, v in course_conflicts:
        course_graph.add_edge(u, v)
    
    print(f"  Courses: {course_graph.n_vertices}")
    print(f"  Conflicts: {len(course_graph.edges)}")
    
    problem = create_graph_coloring_problem(course_graph, max_colors=6)
    problem.set_data('application', 'course_scheduling')
    
    solution = framework.solve(
        problem,
        methods=['qaoa', 'simulated_annealing'],
        use_ai_preprocessing=True,
        benchmark_classical=True
    )
    
    print(f"  Time slots needed: {int(solution.objective_value or float('inf'))}")
    print(f"  Best solver: {solution.solver_type.value}")
    print(f"  Solution time: {solution.metadata.execution_time:.4f}s")


def graph_coloring_optimization_comparison():
    """Compare different optimization approaches for graph coloring."""
    print("\n" + "=" * 60)
    print("GRAPH COLORING OPTIMIZATION COMPARISON")
    print("=" * 60)
    
    # Create a moderately complex graph for comparison
    graph = generate_random_graph(10, 0.35, seed=123)
    
    print(f"Test graph: {graph}")
    print(f"Chromatic number upper bound: {graph.chromatic_number_upper_bound()}")
    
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
            'name': 'Genetic Algorithm',
            'methods': ['genetic_algorithm'],
            'ai_preprocessing': True
        },
        {
            'name': 'Quantum QAOA',
            'methods': ['qaoa'],
            'ai_preprocessing': True
        },
        {
            'name': 'Hybrid Approach',
            'methods': ['qaoa', 'simulated_annealing'],
            'ai_preprocessing': True
        }
    ]
    
    framework = QOptimFramework()
    problem = create_graph_coloring_problem(graph)
    
    print(f"\n{'Configuration':<20} {'Colors':<8} {'Time (s)':<10} {'Status'}")
    print("-" * 55)
    
    for config in configurations:
        try:
            solution = framework.solve(
                problem,
                methods=config['methods'],
                use_ai_preprocessing=config['ai_preprocessing'],
                benchmark_classical=True
            )
            
            colors = int(solution.objective_value or float('inf'))
            exec_time = solution.metadata.execution_time
            status = solution.status.value
            
            print(f"{config['name']:<20} {colors:<8} {exec_time:<10.4f} {status}")
        
        except Exception as e:
            print(f"{config['name']:<20} {'ERROR':<8} {'N/A':<10} Failed")
            print(f"  Error: {e}")


def graph_structure_analysis():
    """Analyze how graph structure affects coloring difficulty."""
    print("\n" + "=" * 60)
    print("GRAPH STRUCTURE ANALYSIS")
    print("=" * 60)
    
    # Test different graph structures
    test_cases = [
        ("Path Graph", Graph(8)),  # Very sparse
        ("Cycle Graph", generate_cycle_graph(8)),  # Regular, sparse
        ("Random Sparse", generate_random_graph(8, 0.2, 42)),  # Low density
        ("Random Dense", generate_random_graph(8, 0.6, 42)),   # High density
        ("Bipartite", generate_bipartite_graph(4, 4, 0.8, 42)), # Special structure
        ("Complete Graph", generate_complete_graph(6))  # Densest
    ]
    
    # Add path edges for path graph
    path_graph = test_cases[0][1]
    for i in range(path_graph.n_vertices - 1):
        path_graph.add_edge(i, i + 1)
    
    framework = QOptimFramework()
    
    print(f"{'Graph Type':<15} {'V':<3} {'E':<3} {'Density':<8} {'Colors':<7} {'Time (s)'}")
    print("-" * 65)
    
    for graph_name, graph in test_cases:
        n_vertices = graph.n_vertices
        n_edges = len(graph.edges)
        density = (2 * n_edges) / (n_vertices * (n_vertices - 1)) if n_vertices > 1 else 0
        
        try:
            problem = create_graph_coloring_problem(graph)
            solution = framework.solve(
                problem,
                methods=['simulated_annealing'],
                use_ai_preprocessing=False
            )
            
            colors = int(solution.objective_value or float('inf'))
            exec_time = solution.metadata.execution_time
            
            print(f"{graph_name:<15} {n_vertices:<3} {n_edges:<3} {density:<8.2f} {colors:<7} {exec_time:.4f}")
        
        except Exception as e:
            print(f"{graph_name:<15} {n_vertices:<3} {n_edges:<3} {density:<8.2f} {'ERROR':<7} N/A")


def main():
    """Run all graph coloring examples."""
    print("Q-OPTIM GRAPH COLORING DEMONSTRATION")
    print("This demo showcases graph coloring optimization using")
    print("quantum and classical approaches.")
    
    try:
        # Small graph examples
        small_graph_coloring_example()
        
        # Scalability test
        graph_coloring_scalability_test()
        
        # Specialized applications
        specialized_graph_problems()
        
        # Optimization comparison
        graph_coloring_optimization_comparison()
        
        # Graph structure analysis
        graph_structure_analysis()
        
    except Exception as e:
        print(f"Example execution encountered an error: {e}")
        print("This may be due to missing dependencies or incomplete implementation.")
    
    print("\n" + "=" * 60)
    print("GRAPH COLORING DEMONSTRATION COMPLETE")
    print("=" * 60)
    print("This example showcased various graph coloring applications:")
    print("- Basic vertex coloring for different graph types")
    print("- Register allocation (conflict graph coloring)")
    print("- Map coloring (planar graph coloring)")
    print("- Course scheduling (time slot assignment)")
    print("- Impact of graph structure on coloring difficulty")
    print("- Comparison of quantum vs classical approaches")


if __name__ == "__main__":
    main()
