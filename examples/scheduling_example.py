#!/usr/bin/env python3
"""
Q-Optim Job Scheduling Example

This example demonstrates how to solve job scheduling problems using the Q-Optim framework,
including single-machine scheduling, multi-machine scheduling, and resource-constrained scheduling.
"""

import numpy as np
import random
from datetime import datetime, timedelta
from typing import List, Dict, Tuple
from qoptim import QOptimFramework, OptimizationProblem, ProblemType, Variable


class Job:
    """Represents a job with processing time, deadline, and resource requirements."""
    
    def __init__(self, job_id: int, processing_time: int, deadline: int = None, 
                 priority: int = 1, resources: Dict[str, int] = None):
        self.id = job_id
        self.processing_time = processing_time
        self.deadline = deadline or processing_time * 2
        self.priority = priority
        self.resources = resources or {}
    
    def __repr__(self):
        return f"Job({self.id}, t={self.processing_time}, d={self.deadline}, p={self.priority})"


class Machine:
    """Represents a machine with capacity and capabilities."""
    
    def __init__(self, machine_id: int, capacity: int = 1, capabilities: List[str] = None):
        self.id = machine_id
        self.capacity = capacity
        self.capabilities = capabilities or []
    
    def __repr__(self):
        return f"Machine({self.id}, cap={self.capacity})"


def generate_random_jobs(n_jobs: int, seed: int = 42) -> List[Job]:
    """Generate a list of random jobs."""
    random.seed(seed)
    np.random.seed(seed)
    
    jobs = []
    for i in range(n_jobs):
        processing_time = random.randint(1, 20)
        deadline = random.randint(processing_time, processing_time + 30)
        priority = random.randint(1, 5)
        
        # Resource requirements (CPU, memory)
        resources = {
            'cpu': random.randint(1, 4),
            'memory': random.randint(1, 8)
        }
        
        job = Job(i, processing_time, deadline, priority, resources)
        jobs.append(job)
    
    return jobs


def generate_machines(n_machines: int) -> List[Machine]:
    """Generate a list of machines."""
    machines = []
    for i in range(n_machines):
        capacity = random.randint(2, 5)
        machine = Machine(i, capacity)
        machines.append(machine)
    
    return machines


def create_scheduling_problem(jobs: List[Job], machines: List[Machine] = None) -> OptimizationProblem:
    """Create a job scheduling optimization problem."""
    n_jobs = len(jobs)
    n_machines = len(machines) if machines else 1
    
    problem_name = f"scheduling_{n_jobs}jobs_{n_machines}machines"
    problem = OptimizationProblem(problem_name, ProblemType.SCHEDULING)
    
    # Store job and machine data
    problem.set_data('jobs', [
        {
            'id': job.id,
            'processing_time': job.processing_time,
            'deadline': job.deadline,
            'priority': job.priority,
            'resources': job.resources
        } for job in jobs
    ])
    
    if machines:
        problem.set_data('machines', [
            {
                'id': machine.id,
                'capacity': machine.capacity,
                'capabilities': machine.capabilities
            } for machine in machines
        ])
    
    # Add scheduling variables
    # For single machine: start_time variables
    # For multi-machine: assignment and start_time variables
    
    if n_machines == 1:
        # Single machine scheduling - just start times
        for job in jobs:
            var = Variable(f"start_{job.id}", "integer", 0, sum(j.processing_time for j in jobs))
            problem.add_variable(var)
    else:
        # Multi-machine scheduling - assignment and start times
        for job in jobs:
            # Assignment variables: which machine processes this job
            for machine in machines:
                var = Variable(f"assign_{job.id}_machine_{machine.id}", "binary", 0, 1)
                problem.add_variable(var)
            
            # Start time variables
            var = Variable(f"start_{job.id}", "integer", 0, sum(j.processing_time for j in jobs))
            problem.add_variable(var)
    
    return problem


def evaluate_schedule(jobs: List[Job], schedule: Dict) -> Dict:
    """Evaluate a scheduling solution."""
    metrics = {
        'makespan': 0,
        'total_tardiness': 0,
        'weighted_tardiness': 0,
        'n_tardy_jobs': 0,
        'average_completion_time': 0
    }
    
    completion_times = []
    
    for job in jobs:
        start_time = schedule.get(f'start_{job.id}', 0)
        completion_time = start_time + job.processing_time
        completion_times.append(completion_time)
        
        # Calculate tardiness
        tardiness = max(0, completion_time - job.deadline)
        metrics['total_tardiness'] += tardiness
        metrics['weighted_tardiness'] += tardiness * job.priority
        
        if tardiness > 0:
            metrics['n_tardy_jobs'] += 1
    
    metrics['makespan'] = max(completion_times) if completion_times else 0
    metrics['average_completion_time'] = np.mean(completion_times) if completion_times else 0
    
    return metrics


def single_machine_scheduling_example():
    """Demonstrate single machine scheduling."""
    print("=" * 60)
    print("SINGLE MACHINE SCHEDULING EXAMPLE")
    print("=" * 60)
    
    # Generate 8 jobs
    jobs = generate_random_jobs(8, seed=42)
    
    print("Generated jobs:")
    print(f"{'Job':<5} {'Time':<6} {'Deadline':<10} {'Priority'}")
    print("-" * 35)
    for job in jobs:
        print(f"{job.id:<5} {job.processing_time:<6} {job.deadline:<10} {job.priority}")
    
    # Create scheduling problem
    problem = create_scheduling_problem(jobs)
    
    # Solve with different methods
    framework = QOptimFramework()
    
    methods_to_test = ['simulated_annealing', 'genetic_algorithm']
    
    print(f"\nSolving single machine scheduling...")
    
    results = {}
    for method in methods_to_test:
        print(f"\nTesting {method}...")
        solution = framework.solve(
            problem,
            methods=[method],
            use_ai_preprocessing=True,
            benchmark_classical=False
        )
        
        results[method] = solution
        
        print(f"  Status: {solution.status.value}")
        print(f"  Objective: {solution.objective_value:.2f}")
        print(f"  Time: {solution.metadata.execution_time:.4f}s")
    
    # Compare results
    print(f"\n{'Method':<20} {'Objective':<12} {'Time (s)':<10} {'Status'}")
    print("-" * 55)
    
    for method, solution in results.items():
        obj_val = solution.objective_value or float('inf')
        exec_time = solution.metadata.execution_time
        status = solution.status.value
        print(f"{method:<20} {obj_val:<12.2f} {exec_time:<10.4f} {status}")
    
    return results


def multi_machine_scheduling_example():
    """Demonstrate multi-machine scheduling."""
    print("\n" + "=" * 60)
    print("MULTI-MACHINE SCHEDULING EXAMPLE")
    print("=" * 60)
    
    # Generate 10 jobs and 3 machines
    jobs = generate_random_jobs(10, seed=123)
    machines = generate_machines(3)
    
    print(f"Generated {len(jobs)} jobs and {len(machines)} machines")
    
    print("\nJobs:")
    print(f"{'Job':<5} {'Time':<6} {'Deadline':<10} {'Priority':<8} {'CPU':<5} {'Memory'}")
    print("-" * 50)
    for job in jobs:
        print(f"{job.id:<5} {job.processing_time:<6} {job.deadline:<10} {job.priority:<8} "
              f"{job.resources.get('cpu', 0):<5} {job.resources.get('memory', 0)}")
    
    print(f"\nMachines:")
    print(f"{'Machine':<8} {'Capacity'}")
    print("-" * 18)
    for machine in machines:
        print(f"{machine.id:<8} {machine.capacity}")
    
    # Create scheduling problem
    problem = create_scheduling_problem(jobs, machines)
    
    # Solve with multiple methods
    framework = QOptimFramework()
    
    solution = framework.solve(
        problem,
        methods=['simulated_annealing', 'genetic_algorithm'],
        use_ai_preprocessing=True,
        benchmark_classical=True
    )
    
    print(f"\nMulti-machine scheduling results:")
    print(f"Solver: {solution.solver_type.value}")
    print(f"Status: {solution.status.value}")
    print(f"Objective: {solution.objective_value:.2f}")
    print(f"Execution time: {solution.metadata.execution_time:.4f}s")
    
    if hasattr(solution, 'quantum_advantage') and solution.quantum_advantage:
        print("Quantum advantage achieved!")
    
    return solution


def resource_constrained_scheduling():
    """Demonstrate resource-constrained scheduling."""
    print("\n" + "=" * 60)
    print("RESOURCE-CONSTRAINED SCHEDULING")
    print("=" * 60)
    
    # Generate jobs with varying resource requirements
    jobs = []
    for i in range(12):
        processing_time = random.randint(2, 15)
        deadline = random.randint(processing_time + 5, processing_time + 25)
        priority = random.randint(1, 3)
        
        # Varied resource requirements
        resources = {
            'cpu': random.randint(1, 6),
            'memory': random.randint(2, 10),
            'gpu': random.randint(0, 2)
        }
        
        job = Job(i, processing_time, deadline, priority, resources)
        jobs.append(job)
    
    print("Resource-intensive jobs:")
    print(f"{'Job':<5} {'Time':<6} {'CPU':<5} {'Mem':<5} {'GPU':<5} {'Priority'}")
    print("-" * 40)
    for job in jobs:
        print(f"{job.id:<5} {job.processing_time:<6} {job.resources['cpu']:<5} "
              f"{job.resources['memory']:<5} {job.resources['gpu']:<5} {job.priority}")
    
    # Create problem with resource constraints
    problem = create_scheduling_problem(jobs)
    problem.set_data('resource_limits', {
        'cpu': 20,      # Total CPU capacity
        'memory': 40,   # Total memory capacity  
        'gpu': 4        # Total GPU capacity
    })
    
    # Solve the resource-constrained problem
    framework = QOptimFramework()
    
    solution = framework.solve(
        problem,
        methods=['genetic_algorithm', 'simulated_annealing'],
        use_ai_preprocessing=True,
        benchmark_classical=True
    )
    
    print(f"\nResource-constrained scheduling results:")
    print(f"Best solver: {solution.solver_type.value}")
    print(f"Status: {solution.status.value}")
    print(f"Objective value: {solution.objective_value:.2f}")
    print(f"Execution time: {solution.metadata.execution_time:.4f}s")
    
    return solution


def scheduling_optimization_comparison():
    """Compare different scheduling optimization approaches."""
    print("\n" + "=" * 60)
    print("SCHEDULING OPTIMIZATION COMPARISON")
    print("=" * 60)
    
    # Fixed problem for fair comparison
    jobs = generate_random_jobs(6, seed=999)
    
    # Test different scheduling objectives and methods
    configurations = [
        {
            'name': 'Minimize Makespan (SA)',
            'methods': ['simulated_annealing'],
            'objective': 'makespan',
            'ai_preprocessing': False
        },
        {
            'name': 'Minimize Tardiness (GA)',
            'methods': ['genetic_algorithm'],
            'objective': 'tardiness',
            'ai_preprocessing': False
        },
        {
            'name': 'Hybrid AI-Enhanced',
            'methods': ['simulated_annealing', 'genetic_algorithm'],
            'objective': 'weighted_tardiness',
            'ai_preprocessing': True
        }
    ]
    
    framework = QOptimFramework()
    
    print(f"{'Configuration':<25} {'Best Obj':<12} {'Time':<10} {'Status'}")
    print("-" * 60)
    
    for config in configurations:
        # Create problem with specific objective
        problem = create_scheduling_problem(jobs)
        problem.set_data('objective', config['objective'])
        
        try:
            solution = framework.solve(
                problem,
                methods=config['methods'],
                use_ai_preprocessing=config['ai_preprocessing'],
                benchmark_classical=True
            )
            
            obj_val = solution.objective_value or float('inf')
            exec_time = solution.metadata.execution_time
            status = solution.status.value
            
            print(f"{config['name']:<25} {obj_val:<12.2f} {exec_time:<10.4f} {status}")
        
        except Exception as e:
            print(f"{config['name']:<25} {'ERROR':<12} {'N/A':<10} Failed")
            print(f"  Error: {e}")
    
    return configurations


def scheduling_scalability_test():
    """Test scheduling scalability with increasing problem sizes."""
    print("\n" + "=" * 60)
    print("SCHEDULING SCALABILITY TEST")
    print("=" * 60)
    
    job_counts = [5, 10, 15, 20]
    methods = ['simulated_annealing', 'genetic_algorithm']
    
    results = {}
    
    for n_jobs in job_counts:
        print(f"\nTesting {n_jobs}-job scheduling...")
        jobs = generate_random_jobs(n_jobs, seed=n_jobs*10)
        problem = create_scheduling_problem(jobs)
        
        framework = QOptimFramework()
        
        for method in methods:
            print(f"  Solving with {method}...")
            try:
                solution = framework.solve(
                    problem,
                    methods=[method],
                    use_ai_preprocessing=False,  # Keep simple for scaling
                    benchmark_classical=False
                )
                
                if n_jobs not in results:
                    results[n_jobs] = {}
                
                results[n_jobs][method] = {
                    'objective': solution.objective_value or float('inf'),
                    'time': solution.metadata.execution_time,
                    'status': solution.status.value
                }
            
            except Exception as e:
                print(f"    Failed: {e}")
                if n_jobs not in results:
                    results[n_jobs] = {}
                results[n_jobs][method] = {
                    'objective': float('inf'),
                    'time': 0.0,
                    'status': 'failed'
                }
    
    # Display results
    print(f"\n{'Jobs':<6} {'Method':<20} {'Objective':<12} {'Time (s)':<10}")
    print("-" * 60)
    
    for n_jobs in job_counts:
        for method in methods:
            if n_jobs in results and method in results[n_jobs]:
                result = results[n_jobs][method]
                print(f"{n_jobs:<6} {method:<20} {result['objective']:<12.2f} {result['time']:<10.4f}")
    
    return results


def main():
    """Run all scheduling examples."""
    print("Q-OPTIM SCHEDULING DEMONSTRATION")
    print("This demo showcases job scheduling optimization using")
    print("quantum and classical approaches.")
    
    try:
        # Single machine scheduling
        single_machine_scheduling_example()
        
        # Multi-machine scheduling
        multi_machine_scheduling_example()
        
        # Resource-constrained scheduling
        resource_constrained_scheduling()
        
        # Optimization comparison
        scheduling_optimization_comparison()
        
        # Scalability test
        scheduling_scalability_test()
        
    except Exception as e:
        print(f"Example execution encountered an error: {e}")
        print("This may be due to missing dependencies or incomplete implementation.")
    
    print("\n" + "=" * 60)
    print("SCHEDULING DEMONSTRATION COMPLETE")
    print("=" * 60)
    print("This example showcased various scheduling problems:")
    print("- Single machine scheduling (minimize tardiness)")
    print("- Multi-machine scheduling (load balancing)")
    print("- Resource-constrained scheduling")
    print("- Scalability across different problem sizes")
    print("- Comparison of quantum vs classical approaches")


if __name__ == "__main__":
    main()
