"""
Setup script for Q-Optim framework.
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="q-optim",
    version="1.0.0",
    author="Q-Optim Team",
    author_email="info@qoptim.ai",
    description="Hybrid Quantum-Classical Optimization Framework",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/qoptim/q-optim",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Scientific/Engineering :: Mathematics",
        "License :: OSI Approved :: Apache Software License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=[
        # Core dependencies (always required)
        "numpy>=1.24.0",
        "scipy>=1.10.0",
        "pandas>=2.0.0",
        "networkx>=3.1",
        "pyyaml>=6.0.0",
        "python-dotenv>=1.0.0",
        "structlog>=23.1.0",
        "tqdm>=4.66.0",
        "joblib>=1.3.0",
        "psutil>=5.9.0",
    ],
    extras_require={
        "quantum": [
            "qiskit==0.45.1",
            "qiskit-aer==0.13.0",
            "qiskit-ibm-runtime==0.17.0",
            "qiskit-optimization==0.6.0",
            "pennylane==0.32.0",
            "pennylane-qiskit==0.32.0",
            "cirq==1.2.0",
            "dwave-ocean-sdk==6.5.0",
            "amazon-braket-sdk==1.66.0",
        ],
        "ai": [
            "torch>=2.2.0",
            "torchvision>=0.17.0",
            "torch-geometric>=2.4.0",
            "scikit-learn>=1.3.0",
        ],
        "classical": [
            "cvxpy==1.4.1",
            "pulp==2.7.0",
            "ortools==9.7.2996",
            "gekko==1.0.6",
        ],
        "visualization": [
            "matplotlib==3.7.2",
            "plotly==5.15.0",
            "seaborn==0.12.2",
        ],
        "monitoring": [
            "tensorboard==2.14.0",
            "wandb==0.15.8",
            "prometheus-client==0.17.1",
        ],
        "api": [
            "fastapi==0.103.1",
            "uvicorn==0.23.2",
            "pydantic==2.3.0",
            "redis==4.6.0",
            "celery==5.3.1",
        ],
        "deployment": [
            "docker==6.1.3",
            "kubernetes==27.2.0",
        ],
        "dev": [
            "pytest==7.4.0",
            "pytest-asyncio==0.21.1",
            "black==23.7.0",
            "flake8==6.0.0",
            "mypy==1.5.1",
            "jupyter==1.0.0",
            "notebook==7.0.0",
        ],
        "all": [
            # Quantum
            "qiskit==0.45.1",
            "qiskit-aer==0.13.0",
            "qiskit-ibm-runtime==0.17.0", 
            "qiskit-optimization==0.6.0",
            "pennylane==0.32.0",
            "pennylane-qiskit==0.32.0",
            "cirq==1.2.0",
            "dwave-ocean-sdk==6.5.0",
            "amazon-braket-sdk==1.66.0",
            # AI
            "torch>=2.2.0",
            "torchvision>=0.17.0", 
            "torch-geometric>=2.4.0",
            "scikit-learn>=1.3.0",
            # Classical
            "cvxpy==1.4.1",
            "pulp==2.7.0",
            "ortools==9.7.2996",
            "gekko==1.0.6",
            # Visualization
            "matplotlib==3.7.2",
            "plotly==5.15.0",
            "seaborn==0.12.2",
            # Monitoring
            "tensorboard==2.14.0",
            "wandb==0.15.8", 
            "prometheus-client==0.17.1",
            # API
            "fastapi==0.103.1",
            "uvicorn==0.23.2",
            "pydantic==2.3.0",
            "redis==4.6.0",
            "celery==5.3.1",
            # Deployment
            "docker==6.1.3",
            "kubernetes==27.2.0",
        ]
    },
    entry_points={
        "console_scripts": [
            "qoptim=qoptim.cli:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
)
