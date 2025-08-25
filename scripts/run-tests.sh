#!/bin/bash

# Run all tests with coverage
echo "Running tests with coverage..."
python -m pytest tests/ -v --cov=src --cov-report=html --cov-report=term-missing

echo "Coverage report generated in htmlcov/index.html"
