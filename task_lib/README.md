# Task Library - Employee Break Scheduling System

This library provides a constraint satisfaction-based solution for scheduling employee breaks in work environments. It uses Google OR-Tools' CP-SAT solver to optimize break scheduling while respecting work schedules and break constraints.

## Directory Structure

```
task_lib/
├── __init__.py                    # Package initialization
├── processor.py                   # Main task processing interface
├── model/                         # Core scheduling models
│   ├── __init__.py
│   └── breaks/                    # Break scheduling implementation
│       ├── __init__.py
│       ├── breaks_coverage.py     # Coverage calculation utilities
│       ├── breaks_intervals_scheduling_sat.py  # Main SAT solver implementation
│       ├── breaks_printer.py      # Solution visualization
│       └── tests/                 # Unit tests
├── examples/                      # Usage examples and test cases
│   └── breaks/
│       ├── breaks_9h_same_shifts.py
│       ├── breaks_9h_same_shifts_and_adjustments.py
│       ├── breaks_with_12h_shifts.py
│       └── breaks_with_12h_shifts_and_adjustment.py
└── utils/                         # Utility functions and configurations
    ├── __init__.py
    ├── objective_solution_printer_with_limit.py
    └── solver_params.py           # Solver configuration management
```

## Component Responsibilities

### Core Components

#### `processor.py`
- **Purpose**: Main interface for task processing in the distributed system
- **Responsibilities**: 
  - Process incoming tasks and store results on disk
  - Retrieve task results from disk storage
  - Provides placeholder implementation ready for customization

#### `model/breaks/breaks_intervals_scheduling_sat.py`
- **Purpose**: Main constraint satisfaction solver for break scheduling
- **Key Features**:
  - Uses Google OR-Tools CP-SAT solver
  - Handles employee work schedules and break constraints
  - Supports different adjustment modes for break optimization
  - Calculates expected break coverage based on work schedules
  - Implements overlap penalty system to minimize break conflicts

#### `model/breaks/breaks_coverage.py`
- **Purpose**: Calculate employee coverage across time intervals
- **Functionality**: 
  - Maps employee work schedules to coverage arrays
  - Used for determining optimal break distribution

#### `model/breaks/breaks_printer.py`
- **Purpose**: Visualize scheduling solutions
- **Features**:
  - ASCII-based schedule visualization
  - Shows work periods, break periods, and timing
  - Displays solver statistics and performance metrics

### Utility Components

#### `utils/solver_params.py`
- **Purpose**: Manage CP-SAT solver configuration
- **Features**:
  - Configurable search time limits
  - Resource-based time allocation
  - Solution limits and worker thread management
  - JSON-based parameter loading

#### `utils/objective_solution_printer_with_limit.py`
- **Purpose**: Enhanced solution printing with limits
- **Functionality**: Provides controlled output for large solution sets

### Example Components

#### `examples/breaks/`
- **Purpose**: Demonstrate different scheduling scenarios
- **Scenarios Covered**:
  - 9-hour shifts with same timing
  - 12-hour shifts with different timing
  - Adjustments enabled/disabled variants
  - Various break configurations (lunch, short breaks)

## Key Concepts

### Time Representation
- **Intervals**: 15-minute time slots (4 intervals per hour)
- **Work Schedule**: `(day_num, work_start_interval, work_end_interval)`
- **Break Configuration**: `(break_id, min_start, max_start, duration)`

### Break Constraints
- **Minimum Delay**: Minimum time between breaks
- **Maximum Delay**: Maximum time between breaks
- **Break Windows**: Time ranges when breaks can be scheduled
- **Overlap Penalties**: Penalties for multiple employees taking breaks simultaneously

### Adjustment Modes
- **NoAdjustments**: Basic scheduling without optimization
- **ByExpectedAverage**: Optimize break distribution based on expected coverage

## Getting Started

### Basic Usage

```python
from task_lib.model.breaks.breaks_intervals_scheduling_sat import BreaksIntervalsScheduling, AdjustmentMode

# Define employee schedules
employee_calendar = {
    0: [(0, 36, 72), (1, 108, 144)],  # Employee 0: Day 0 (9-18h), Day 1 (9-18h)
    1: [(0, 36, 72), (1, 108, 144)],  # Employee 1: Same schedule
}

# Define break rules
breaks = [
    ('lunch', 12, 24, 2),      # Lunch: 3-6pm, 30min
    ('break1', 6, 28, 1),      # Break: 1:30-7pm, 15min
]

# Create and solve model
model = BreaksIntervalsScheduling(
    employee_calendar=employee_calendar,
    breaks=breaks,
    break_min_delay=6,         # 1.5 hours minimum
    break_max_delay=14,        # 3.5 hours maximum
    make_adjustments=AdjustmentMode.NoAdjustments,
    num_days=2
)

solution = model.solve()
```

### Running Examples

```bash
# Run a basic example
python task_lib/examples/breaks/breaks_9h_same_shifts.py

# Run with adjustments enabled
python task_lib/examples/breaks/breaks_9h_same_shifts_and_adjustments.py
```

## Developing Similar Models

### 1. Understanding the Problem
- **Identify Constraints**: Work schedules, break requirements, timing windows
- **Define Objectives**: Minimize conflicts, optimize coverage, balance workload
- **Choose Solver**: CP-SAT for discrete optimization, MIP for continuous variables

### 2. Data Structure Design
- **Time Representation**: Choose appropriate granularity (15-min intervals work well)
- **Employee Data**: Map employees to work schedules efficiently
- **Constraint Data**: Define break rules and timing constraints

### 3. Model Implementation
- **Variables**: Define decision variables for break timing
- **Constraints**: Implement work schedule constraints, break timing rules
- **Objective**: Define optimization goals (minimize conflicts, maximize coverage)

### 4. Solver Configuration
- **Time Limits**: Set appropriate search time limits
- **Solution Limits**: Control number of solutions generated
- **Worker Threads**: Configure parallel search capabilities

### 5. Solution Handling
- **Validation**: Verify solution feasibility
- **Visualization**: Create readable output formats
- **Statistics**: Track solver performance metrics

## Dependencies

- **Google OR-Tools**: CP-SAT solver for constraint satisfaction
- **Python Standard Library**: Collections, enum, pathlib, typing
- **JSON**: For data serialization and configuration

## Performance Considerations

- **Problem Size**: Solver performance degrades with more employees/days
- **Constraint Complexity**: More constraints increase solve time
- **Time Granularity**: Finer intervals increase problem size exponentially
- **Solver Parameters**: Adjust time limits and worker threads based on problem size

## Testing

Run the test suite:
```bash
python -m pytest task_lib/model/breaks/tests/
```

## Integration

The library integrates with:
- **Celery**: For distributed task processing
- **FastAPI**: For web API endpoints
- **Redis**: For task queue management
- **Docker**: For containerized deployment

## Contributing

When adding new features:
1. Follow the existing code structure
2. Add appropriate tests
3. Update examples for new functionality
4. Document new parameters and constraints
5. Consider performance implications
