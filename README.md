# UGRID Dimension Mapper

A lightweight Python library for mapping grid dimensions to UGRID conventions. This utility helps standardize dimension names across different unstructured grid formats (MPAS, Exodus, ICON, etc.) to the UGRID specification.

## Features

- Automatic dimension mapping from source formats to UGRID conventions
- Support for multiple grid element types (faces, nodes, edges)
- Handles grids with unpopulated dimension mappings
- Simple API for grid and dataset operations

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```python
from ugrid_mapper import Grid, UxDataset, open_dataset

# Create a grid with specific dimensions
grid = Grid(n_face=100, n_node=150, n_edge=200, source_dims_dict={})

# Open a dataset and automatically map dimensions
uxds = open_dataset(grid, {"temperature": ([100], [1.0, 2.0, 3.0])})

# Access data with standardized dimension names
print(uxds.data_vars["temperature"].dims)  # ('n_face',)
```

## Testing

Run the test suite:

```bash
pytest tests/
```

## API Reference

### Grid

Represents an unstructured grid with UGRID-compliant dimensions.

- `n_face`: Number of faces in the grid
- `n_node`: Number of nodes in the grid  
- `n_edge`: Number of edges in the grid
- `source_dims_dict`: Mapping from source dimension names to UGRID names

### open_dataset

Opens a dataset and maps its dimensions to UGRID conventions based on the provided grid.

Parameters:
- `grid`: Grid object defining the mesh topology
- `data_vars`: Dictionary of data variables with their dimensions and values

Returns:
- `UxDataset`: Dataset with dimensions mapped to UGRID conventions
