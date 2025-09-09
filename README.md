# Package Sorter - Thoughtful Robotics Challenge

A Python implementation for sorting packages in a robotic automation factory based on their dimensions and mass.

## Overview

This solution implements a package sorting system that categorizes packages into three stacks based on their physical properties:

- **STANDARD**: Packages that are neither heavy nor bulky
- **SPECIAL**: Packages that are either heavy OR bulky (but not both)
- **REJECTED**: Packages that are both heavy AND bulky

## Classification Rules

### Bulky Package
A package is considered **bulky** if:
- Its volume (Width × Height × Length) ≥ 1,000,000 cm³, OR
- Any single dimension ≥ 150 cm

### Heavy Package
A package is considered **heavy** if:
- Its mass ≥ 20 kg

## Usage

### Running the Code

```python
from package_sorter import sort

# Example usage
result = sort(width=100, height=50, length=30, mass=15)
print(result)  # Output: "STANDARD"
```

### Function Signature

```python
def sort(width: float, height: float, length: float, mass: float) -> str:
    """
    Sort packages based on their dimensions and mass.
    
    Args:
        width (float): Package width in centimeters
        height (float): Package height in centimeters  
        length (float): Package length in centimeters
        mass (float): Package mass in kilograms
    
    Returns:
        str: Stack destination - "STANDARD", "SPECIAL", or "REJECTED"
    
    Raises:
        ValueError: If any dimension or mass is <= 0
    """
```

## Testing

Run the comprehensive test suite:

```bash
python test_package_sorter.py
```

or simply 

```bash
pytest
```

### Test Coverage

Run tests with coverage analysis:

```bash
# Basic coverage report
pytest --cov=package_sorter test_package_sorter.py

# Detailed coverage report showing missing lines
pytest --cov=package_sorter --cov-report=term-missing test_package_sorter.py

# Generate HTML coverage report
pytest --cov=package_sorter --cov-report=html test_package_sorter.py
```

**Current Coverage: 100%** ✅
- 8 statements, 0 missed lines
- All code paths tested

The test suite includes:
- **Standard packages**: Various combinations of small/light packages
- **Heavy packages**: Heavy but not bulky packages
- **Bulky by volume**: Packages exceeding volume threshold
- **Bulky by dimension**: Packages with one dimension ≥ 150cm
- **Rejected packages**: Both heavy and bulky packages
- **Edge cases**: Boundary conditions, validation, and special cases
- **Input validation**: Tests for zero/negative values that raise ValueError

## Examples

```python
# Standard package (small and light)
sort(10, 10, 10, 5)  # Returns "STANDARD"

# Special package (heavy but not bulky)
sort(10, 10, 10, 25)  # Returns "SPECIAL"

# Special package (bulky by volume but not heavy)
sort(100, 100, 100, 15)  # Returns "SPECIAL"

# Special package (bulky by dimension but not heavy)
sort(160, 10, 10, 10)  # Returns "SPECIAL"

# Rejected package (both heavy and bulky)
sort(100, 100, 100, 25)  # Returns "REJECTED"
```

## Implementation Details

- Uses dictionary-based classification for clean, readable logic
- Input validation with ValueError for invalid dimensions/mass
- Type hints for better code documentation and IDE support
- Efficient O(1) time complexity
- Comprehensive edge case handling
- No external dependencies required

## Files

- `package_sorter.py`: Main implementation
- `test_package_sorter.py`: Comprehensive test suite
- `README.md`: This documentation

## Requirements

- Python 3.6+
- No external dependencies for core functionality
- (Optional) For testing with coverage: `pytest` and `pytest-cov`

## Installation

```bash
# Clone or download the repository
# No additional dependencies needed for the core package sorter

# For running tests with coverage (optional):
pip install pytest pytest-cov
```