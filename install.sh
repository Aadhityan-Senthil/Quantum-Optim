#!/bin/bash

# Q-Optim Installation Script
# This script installs Q-Optim and its dependencies

set -e  # Exit on error

echo "============================================="
echo "Q-Optim Hybrid Optimization Framework Setup"
echo "============================================="

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Check Python version
echo -e "${BLUE}Checking Python installation...${NC}"
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}Error: Python 3 is required but not installed.${NC}"
    exit 1
fi

PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
MIN_VERSION="3.8"

if [ "$(printf '%s\n' "$MIN_VERSION" "$PYTHON_VERSION" | sort -V | head -n1)" != "$MIN_VERSION" ]; then
    echo -e "${RED}Error: Python $MIN_VERSION or higher is required. Found: $PYTHON_VERSION${NC}"
    exit 1
fi

echo -e "${GREEN}✓ Python $PYTHON_VERSION found${NC}"

# Check if we're in a virtual environment
if [[ "$VIRTUAL_ENV" == "" ]]; then
    echo -e "${YELLOW}Warning: Not in a virtual environment. It's recommended to use one.${NC}"
    echo -e "${BLUE}Create a virtual environment with: python3 -m venv venv && source venv/bin/activate${NC}"
    read -p "Continue anyway? (y/N): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
else
    echo -e "${GREEN}✓ Virtual environment detected: $VIRTUAL_ENV${NC}"
fi

# Install Q-Optim
echo -e "${BLUE}Installing Q-Optim framework...${NC}"

# First install core dependencies
echo -e "${BLUE}Installing core dependencies...${NC}"
pip install --upgrade pip setuptools wheel

# Install Q-Optim with basic dependencies
pip install -e .

# Ask user what additional components to install
echo -e "${BLUE}Which additional components would you like to install?${NC}"
echo "1) Quantum computing libraries (Qiskit, PennyLane, Cirq)"
echo "2) AI/ML libraries (PyTorch, scikit-learn)" 
echo "3) Classical solvers (OR-Tools, CVXPY)"
echo "4) Visualization tools (Matplotlib, Plotly)"
echo "5) Production APIs (FastAPI, Redis)"
echo "6) All components (recommended for full functionality)"
echo "7) None (core only)"

read -p "Enter your choice (1-7): " choice

case $choice in
    1)
        echo -e "${BLUE}Installing quantum computing libraries...${NC}"
        pip install -e .[quantum]
        ;;
    2)
        echo -e "${BLUE}Installing AI/ML libraries...${NC}"
        pip install -e .[ai]
        ;;
    3)
        echo -e "${BLUE}Installing classical solvers...${NC}"
        pip install -e .[classical]
        ;;
    4)
        echo -e "${BLUE}Installing visualization tools...${NC}"
        pip install -e .[visualization]
        ;;
    5)
        echo -e "${BLUE}Installing production APIs...${NC}"
        pip install -e .[api]
        ;;
    6)
        echo -e "${BLUE}Installing all components...${NC}"
        pip install -e .[all]
        ;;
    7)
        echo -e "${YELLOW}Skipping additional components.${NC}"
        ;;
    *)
        echo -e "${YELLOW}Invalid choice. Installing core only.${NC}"
        ;;
esac

echo -e "${GREEN}✓ Installation completed!${NC}"

# Verify installation
echo -e "${BLUE}Verifying installation...${NC}"
python3 -c "import qoptim; print(f'Q-Optim version: {qoptim.__version__}')" 2>/dev/null

if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓ Q-Optim successfully installed and verified!${NC}"
else
    echo -e "${RED}✗ Installation verification failed.${NC}"
    exit 1
fi

# Create configuration template
echo -e "${BLUE}Creating configuration template...${NC}"
python3 -c "from qoptim.utils.config import create_config_template; create_config_template('qoptim_config_template.yaml')" 2>/dev/null

if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓ Configuration template created: qoptim_config_template.yaml${NC}"
fi

# Run basic test
echo -e "${BLUE}Running basic functionality test...${NC}"
python3 -c "
import numpy as np
import networkx as nx
from qoptim import QOptimFramework, OptimizationProblem, ProblemType, Variable

# Create simple Max-Cut problem
G = nx.Graph()
G.add_edges_from([(0, 1), (1, 2), (2, 0)])

problem = OptimizationProblem('test_maxcut', ProblemType.MAX_CUT)
problem.set_graph(G)

for i in range(3):
    var = Variable(f'x_{i}', 'binary', 0, 1)
    problem.add_variable(var)

framework = QOptimFramework()
solution = framework.solve(problem, methods=['simulated_annealing'])

print(f'Test passed! Objective: {solution.objective_value:.2f}')
" 2>/dev/null

if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓ Basic functionality test passed!${NC}"
else
    echo -e "${YELLOW}⚠ Basic test encountered issues, but installation should work.${NC}"
fi

echo ""
echo "============================================="
echo -e "${GREEN}Q-Optim Installation Complete!${NC}"
echo "============================================="
echo ""
echo "Quick Start Guide:"
echo "1. Run the example: python3 examples/basic_usage.py"
echo "2. Check the configuration template: qoptim_config_template.yaml"
echo "3. Read the documentation: https://qoptim.readthedocs.io"
echo ""
echo "Next steps:"
echo "- Configure your quantum backends (IBM Quantum, etc.)"
echo "- Set up your optimization problems"
echo "- Explore the examples/ directory"
echo ""
echo -e "${BLUE}Happy optimizing with Q-Optim! 🚀${NC}"
